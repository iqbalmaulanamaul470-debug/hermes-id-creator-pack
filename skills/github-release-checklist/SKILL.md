---
name: github-release-checklist
description: Run a practical pre-release checklist for GitHub tags, changelogs, artifacts, screenshots, secrets, and rollback.
version: 1.0.0
metadata:
  hermes:
    tags: [github, release, checklist, operations]
    category: developer-workflow
---

# GitHub Release Checklist

Use this before publishing a GitHub release/tag. Adapt the checklist to the project; do not treat every item as mandatory for a docs-only release.

## Before editing notes

- Confirm the target version and whether this is a pre-release.
- Check the working tree is clean and the commit you are tagging is the intended one.
- Run the project's tests/lint/build in a clean environment if feasible.
- Verify dependencies/lockfiles are intentional.
- Scan for secrets, local paths, and personal data in diffs/artifacts.

## Version and changelog

- Decide versioning: semver, calendar, or project convention.
- Update version metadata/package manifests if the project uses them.
- Write changelog entries from actual changes, not just "various fixes".
- Include: what changed, who/where relevant, migration/upgrade steps, known issues.
- Keep a "Breaking changes" section if applicable.
- Date and author/contributor notes where appropriate.

## Artifacts and assets

- Build artifacts are reproducible enough to verify; note how they were built.
- Check file sizes, formats, and platform targets.
- Attach checksums if appropriate.
- Screenshots/demo GIFs are current and not accidentally exposing private data.
- For apps: verify store/version metadata if relevant (this skill does not replace store review).

## Git and release

- Tag annotation message is clear and matches the release title.
- Tag points to the intended commit/branch.
- Push tag and release notes deliberately; confirm remote state.
- Draft release first if you need a last review.
- Pre-release flag: set correctly for test builds.
- Release title is specific, not just "v1.0.0".

## Security/privacy

- No API keys, tokens, or credentials in notes, artifacts, or commit history.
- No customer data, internal URLs, or personal information in screenshots/logs.
- Dependencies/lockfile review for unexpected changes.
- If this is a security release, follow the project's private disclosure process instead of publishing details early.

## After publishing

- Verify the release page shows the correct notes/assets/tag.
- Check download/install instructions from a clean environment.
- Announce through the project's normal channels.
- Track issues/questions and pin a known-good version if needed.
- Record rollback plan: previous tag/artifact, how to revert, who decides.

## Rollback/communication

- Know how to remove or hide a release if it is broken (follow repo policy; deleting a published release may not be reversible for consumers).
- Communicate a fix or workaround quickly.
- Do not delete evidence; preserve logs and the problematic artifact for postmortem if needed.

## Quick template

```text
Version:
Commit/tag:
Type: major/minor/patch/pre-release
Tests:
Build:
Changelog:
Breaking changes:
Migration:
Assets/checksums:
Screenshots:
Known issues:
Rollback:
```

## Guardrails

- This is an operational checklist, not a substitute for project-specific release policy, legal review, or security review.
- Do not publish secrets or private data.
- For regulated/safety-critical releases, use the required human review.
