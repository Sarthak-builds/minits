# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Minits

Private, local-first meeting memory app. Captures system audio + mic (no bot), transcribes locally, extracts decisions/commitments/facts with citations, and answers questions across meetings with sources. Full product spec: `context/prd.md`.

## Read before working (load only what the task needs)

| Need | File |
|---|---|
| What / why / scope | `context/project-overview.md` |
| Product requirements (full) | `context/prd.md` |
| How it is built | `context/architecture.md` |
| Current state, next task | `context/progress-tracker.md` |
| UI tokens (UI phase only) | `context/design.md` |
| Domain words | `context/glossary.md` |
| Past decisions | `context/adr/` |
| Feature to build | `context/feature-specs/NN-name.md` |
| Where issues / domain docs live | `docs/agents/` |

`docs/learning/` is the user's private notes. Never load or edit it.

## Stack

- Python 3.12, managed by `uv`. Package: `src/minits/`. Tests: `tests/` (pytest). Lint/format: ruff. Types: pyright.
- Storage: one encrypted SQLite file (text + vector indexes). No cloud, no account.
- UI: not started. Decide in the UI phase (see `context/design.md`).
- Current state: scaffold only. `src/minits/` holds just a CLI stub (`cli.py`). The module layout in `context/architecture.md` section 2 is planned, not built; create modules only when their milestone starts. Project is at M0 (spikes).
- Dev OS: Windows 11 (first target). Shell: PowerShell/Git Bash.

## Commands

```
uv sync                      install deps
uv run pytest                tests
uv run pytest tests/test_cli.py::test_version_command_prints_version   single test
uv run ruff check . --fix    lint
uv run ruff format .         format
uv run pyright               type check
uv run minits --help         CLI
```

## Non-negotiable product rules (from PRD section 5)

1. Every memory item carries provenance: meeting, time range, speaker, producing process + version.
2. No feedback loops: facts come only from transcript text, calendar data, and user edits. Model-written summaries/answers are never evidence.
3. User corrections beat the model and are replayed after any reprocessing.
4. Facts keep history (valid-from / valid-to). Never overwrite; close and link.
5. Low-confidence items go to the review list, not memory.
6. Consent first: nothing records unless the user starts it.
7. Local by default: no network calls unless the user enables a cloud model. Never log transcript or audio content.
8. Code, not the model, resolves dates, matches names, and decides contradictions (predicate list).
9. Re-running a pipeline step must be idempotent (no duplicates).

## Working rules

- Smallest change that satisfies the spec. No speculative abstractions, no unrequested features.
- Write the failing test first for logic (`tdd` skill). Never delete, skip, or xfail tests (hook enforces).
- Mark unverified external facts (library names, licences, accuracy) with `[verify]` and check before depending on them.
- Never commit audio, transcripts, databases, or `.env` (gitignored).
- Record a non-obvious decision as an ADR in `context/adr/`. Update `context/progress-tracker.md` when a milestone step finishes.
- Commits: Conventional Commits, small and focused. Do not push or rewrite history unless asked.
- Read the file before editing. Prefer dedicated tools over shell for file work.

## Skills (vendored in `.claude/skills/`, no plugins)

- Process: `grill-with-docs`, `domain-modeling`, `to-spec`, `to-tickets`, `triage`, `implement`, `implement-spec`, `tdd`, `diagnosing-bugs`, `improve-codebase-architecture`, `codebase-design`, `code-review`, `prototype`, `research`, `handoff`, `wayfinder`, `grill-me`, `setup-matt-pocock-skills`.
- UI phase only: `impeccable`, `frontend-design`, `web-design-guidelines`, `vercel-react-best-practices`, `vercel-composition-patterns`. Do not use them for backend work.

## Agent skills

### Issue tracker

Local markdown under `.scratch/<feature>/` (no remote). See `docs/agents/issue-tracker.md`.

### Triage labels

Default five-role vocabulary. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context; glossary at `context/glossary.md`, ADRs at `context/adr/`. See `docs/agents/domain.md`.

## Hooks (`.claude/hooks/`)

`guard_bash.py` blocks dangerous shell/git commands. `protect_tests.py` blocks removing tests or adding skip/xfail/only. `format_on_edit.py` formats + lints edited Python files. If a hook blocks you, fix the cause; do not work around it.
