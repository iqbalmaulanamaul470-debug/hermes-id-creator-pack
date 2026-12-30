# hermes-id-creator-pack

Modular skills for Indonesian creator and developer workflows in Hermes. Built for people who make content, scripts, agent workflows, and GitHub releases — not for legal, tax, or stock advice.

Install as a tap:

```bash
hermes skills tap add iqbalmaulanamaul470-debug/hermes-id-creator-pack
hermes skills search creator
hermes skills install iqbalmaulanamaul470-debug/hermes-id-creator-pack/anti-template-prompt
```

Or install individual skills without adding the whole tap:

```bash
hermes skills install iqbalmaulanamaul470-debug/hermes-id-creator-pack/script-to-voiceover-json
```

## Skills

| Skill | Use it for |
| --- | --- |
| `anti-template-prompt` | Prompts that sound like a specific human/brand, not generic AI slop. Includes a before/after checklist and negative constraints. |
| `script-to-voiceover-json` | Turn a script into timestamped voiceover JSON segments for TTS/editing. Includes a small converter script. |
| `agent-token-audit` | Review agent prompts/tool configs for context and token cost, with a heuristic scanner. |
| `github-release-checklist` | Pre-release checks for tags, changelog, artifacts, screenshots, secrets, and rollback. |

## Scope

These skills are for creative and software workflow support. They are **not** legal, tax, accounting, or investment advice. If a task touches those areas, use a qualified human professional.

## Repo layout

```
skills/
  anti-template-prompt/SKILL.md
  script-to-voiceover-json/SKILL.md
  script-to-voiceover-json/scripts/script_to_voiceover.py
  agent-token-audit/SKILL.md
  agent-token-audit/scripts/audit_agent.py
  github-release-checklist/SKILL.md
README.md
LICENSE
```

The default tap path is `skills/`, which is what `hermes skills tap add` expects.

## Example: install one skill

```bash
hermes skills tap add iqbalmaulanamaul470-debug/hermes-id-creator-pack
hermes skills install iqbalmaulanamaul470-debug/hermes-id-creator-pack/anti-template-prompt
```

Then use the skill in a Hermes prompt/session according to your Hermes version.

## Python scripts

The scripts use only the Python standard library. They are helpers, not replacements for judgment.

```bash
python3 skills/script-to-voiceover-json/scripts/script_to_voiceover.py script.txt --wpm 140 --out voiceover.json
python3 skills/agent-token-audit/scripts/audit_agent.py agent.py --max-prompt-chars 8000
```

## License

MIT. See `LICENSE`.
