---
name: agent-token-audit
description: Audit agent prompts, context payloads, and tool configs for token/context cost and suggest cheaper, clearer designs.
version: 1.0.0
metadata:
  hermes:
    tags: [agents, tokens, context, cost, workflow]
    category: developer-workflow
---

# Agent Token Audit

Use this skill when an agent workflow feels expensive, slow, or context-hungry. The goal is to reduce unnecessary tokens and confusion without losing required context.

## Audit dimensions

1. **Input size** — prompt, system message, retrieved context, attachments, tool outputs.
2. **Redundancy** — same text repeated in system/user/tool results; duplicated summaries; long file dumps.
3. **Tool surface** — too many tools, verbose schemas, unused tools, large descriptions.
4. **Output limits** — missing max tokens, over-long answers, retries.
5. **Loops/retries** — repeated calls, failed attempts, no stopping condition.
6. **Memory** — full history replay when a summary would do.
7. **Model fit** — using a large model for simple classification/extraction.

## Practical checklist

- Can the task be split into a cheaper call plus a small synthesis call?
- Is the prompt under ~8k characters before context? If not, why?
- Are retrieved snippets capped (e.g. top-k, max chars per snippet)?
- Are tool outputs truncated and summarized before being returned to the model?
- Are tool schemas minimal? Are unused tools hidden?
- Is conversation history summarized or windowed?
- Does the call set a max output/tokens budget?
- Are there retries/backoff that could be avoided with better validation?
- Would a small/fast model handle the classification step?

## Prompt/context budget

Example target budgets:

- Simple extraction/classification: 2k–8k input tokens, 200–600 output.
- RAG answer: 8k–20k input, 300–800 output.
- Coding agent with file context: often larger; use file snippets and diffs, not whole repos.
Use the model provider's real tokenizer for exact counts; these are planning ranges.

## Workflow

1. Capture one representative request and its actual token/context usage if available.
2. Mark the largest 3 contributors.
3. Apply one or two changes: trim context, compress a prompt, add output cap, replace model, or add a cache/step.
4. Re-run the same task and compare success rate plus token/latency.
5. Keep the change if success does not drop and cost/latency improves.

## Script helper

The repo includes `scripts/audit_agent.py`, a heuristic scanner for JSON/YAML configs and Python source. It reports large string literals, context-like keys, and output/token settings. It is not a full cost calculator.

```bash
python3 scripts/audit_agent.py agent.py --max-prompt-chars 8000
python3 scripts/audit_agent.py config.json --json
```

## Guardrails

- Do not delete safety, tool permissions, or required context just to save tokens.
- Do not assume token estimates are exact; measure where possible.
- For production, use provider usage logs/tokens, not only heuristics.
