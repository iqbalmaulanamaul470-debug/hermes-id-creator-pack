#!/usr/bin/env python3
"""Heuristic agent cost/context audit for JSON/YAML configs and Python source."""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path
from typing import Any


LARGE_STRING = 1200
PROMPT_KEYS = {"prompt", "system", "instructions", "context", "messages", "input", "text"}
COST_KEYS = {"max_tokens", "max_output_tokens", "temperature", "top_p", "model", "tools", "history"}


def audit_text(text: str, source: str, *, max_prompt_chars: int) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        for key in PROMPT_KEYS:
            if re.search(rf"\b{re.escape(key)}\b", line, flags=re.IGNORECASE):
                # Estimate a rough inline string length on the line.
                strings = re.findall(r"""(['"])(.*?)\1""", line)
                for _, value in strings:
                    if len(value) >= max_prompt_chars:
                        findings.append(
                            {
                                "path": source,
                                "line": lineno,
                                "severity": "high",
                                "issue": f"large inline {key} value ({len(value)} chars)",
                                "suggestion": "Move long prompts/context to external files or trim to the minimum needed.",
                            }
                        )
                break
        if re.search(r"\b(max_tokens|max_output_tokens|max_completion_tokens)\b", line, flags=re.IGNORECASE):
            if not re.search(r"\b\d+\b", line):
                findings.append(
                    {
                        "path": source,
                        "line": lineno,
                        "severity": "medium",
                        "issue": "output/token limit key without an obvious numeric value",
                        "suggestion": "Set an explicit output/token budget.",
                    }
                )
    return findings


def audit_python(path: Path, *, max_prompt_chars: int) -> list[dict[str, Any]]:
    try:
        source = path.read_text(encoding="utf-8", errors="replace")
        tree = ast.parse(source)
    except Exception as exc:
        return [{"path": str(path), "line": 0, "severity": "medium", "issue": f"could not parse Python: {exc}", "suggestion": "Check syntax."}]

    findings: list[dict[str, Any]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if len(node.value) >= max_prompt_chars:
                findings.append(
                    {
                        "path": str(path),
                        "line": getattr(node, "lineno", 0),
                        "severity": "high",
                        "issue": f"large string constant ({len(node.value)} chars)",
                        "suggestion": "Consider external prompt/context files or trimming.",
                    }
                )
        if isinstance(node, ast.Call):
            func_name = ""
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                func_name = node.func.attr
            if func_name.lower() in {"chatcompletion", "completionscreate", "create", "run"}:
                # Look for max_tokens-like keywords.
                for kw in node.keywords:
                    if kw.arg and "max" in kw.arg.lower() and isinstance(kw.value, ast.Constant):
                        if not isinstance(kw.value.value, (int, float)):
                            findings.append(
                                {
                                    "path": str(path),
                                    "line": getattr(node, "lineno", 0),
                                    "severity": "medium",
                                    "issue": f"output limit keyword {kw.arg} is not a literal number",
                                    "suggestion": "Set an explicit numeric budget.",
                                }
                            )
    return findings


def audit_config(path: Path, *, max_prompt_chars: int) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".py":
        return audit_python(path, max_prompt_chars=max_prompt_chars)
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        # Best-effort YAML via PyYAML if available.
        try:
            import yaml  # type: ignore

            data = yaml.safe_load(text)
        except Exception:
            return audit_text(text, str(path), max_prompt_chars=max_prompt_chars)
    findings: list[dict[str, Any]] = []

    def walk(node: Any, path_parts: list[str]) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if str(key).lower() in PROMPT_KEYS and isinstance(value, str) and len(value) >= max_prompt_chars:
                    findings.append(
                        {
                            "path": str(path),
                            "line": 0,
                            "severity": "high",
                            "issue": f"large string in '{'.'.join(path_parts + [str(key)])}' ({len(value)} chars)",
                            "suggestion": "Move/trim prompt or context; consider external files.",
                        }
                    )
                if str(key).lower() in COST_KEYS:
                    if isinstance(value, (str, int, float, bool, list, dict)) and str(key).lower() in {"model", "tools", "history"}:
                        # Only flag suspiciously large tool/history payloads.
                        if isinstance(value, (list, dict)) and len(value) > 200:
                            findings.append(
                                {
                                    "path": str(path),
                                    "line": 0,
                                    "severity": "medium",
                                    "issue": f"large '{key}' payload ({len(value)} items)",
                                    "suggestion": "Trim tool list/history or summarize.",
                                }
                            )
                walk(value, path_parts + [str(key)])
        elif isinstance(node, list):
            for i, value in enumerate(node):
                walk(value, path_parts + [f"[{i}]"])

    walk(data, [])
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristically audit agent prompts/context for token cost.")
    parser.add_argument("path", type=Path)
    parser.add_argument("--max-prompt-chars", type=int, default=8000)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not args.path.exists():
        print(f"error: not found: {args.path}", file=sys.stderr)
        return 2
    if args.path.suffix.lower() == ".py":
        findings = audit_python(args.path, max_prompt_chars=args.max_prompt_chars)
    else:
        findings = audit_config(args.path, max_prompt_chars=args.max_prompt_chars)

    if args.json:
        print(json.dumps({"path": str(args.path), "findings": findings, "count": len(findings)}, indent=2, ensure_ascii=False))
    else:
        if not findings:
            print("No obvious token/context red flags found.")
        for f in findings:
            print(f"{f['path']}:{f['line']}: [{f['severity']}] {f['issue']} — {f['suggestion']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
