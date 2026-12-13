## Agent skills

### Issue tracker

Issues and specs are tracked as GitHub Issues on `domesticmouse/Bravo` via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default five canonical roles (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context repo (`GLOSSARY.md` and `docs/adr/` at the repo root). See `docs/agents/domain.md`.

## Upstream & PR guardrails

- Never open pull requests, file issues, or push commits to the upstream repository (`config101/Bravo`). Always target the fork (`domesticmouse/Bravo`).
- Always pass `--repo domesticmouse/Bravo` explicitly to `gh pr create` (e.g., `gh pr create --repo domesticmouse/Bravo ...`).
- A `PreToolUse` hook in `.agents/hooks.json` (`.agents/hooks/block-upstream-pr-push.py`) blocks `gh pr create` without `--repo domesticmouse/Bravo`, mutating `gh` commands against `config101/Bravo`, and `git push` to `upstream`.
- On a fresh clone, run:
  - `gh repo set-default domesticmouse/Bravo`
  - `git remote set-url --push upstream DISABLED`
- For the GitHub Web UI, install `scripts/github-block-upstream-pr.user.js` in Tampermonkey/Violentmonkey to rewrite fork compare links and disable PR submission on `config101/Bravo`.

## Python linting & formatting

- Run `ruff check` and `ruff format --check` on any Python file you create or modify (and `ruff check . && ruff format --check .` before finishing) using the repo-root `ruff.toml`.
- Fix all reported lint and formatting issues before proceeding; do not edit excluded paths (`Bravo-V1.0/`, `.agents/skills/`, `**/*_sklib.py`).
- A `PostToolUse` hook in `.agents/hooks.json` (`.agents/hooks/ruff-on-change.py`) automatically runs `ruff` after `edit_file`/`write_file` on `.py`/`.pyi` files.
