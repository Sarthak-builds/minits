# Minits

A private, local-first meeting memory: record a meeting without a bot, transcribe it on your own machine, and ask questions that are answered with the meeting, time and speaker.

> **Status: design stage.** The product spec, architecture and first feature specs are written. The code is only a small command-line stub. **Nothing records or transcribes yet.**

## Why

Meeting summaries are common and cheap. What is missing is a memory that stays correct over time, points back to the spoken moment, and only needs to be fixed once.

## Planned pipeline

```mermaid
flowchart LR
  A[Capture<br/>system audio + mic] --> B[Transcribe locally]
  B --> C[Identify speakers]
  C --> D[Extract decisions,<br/>commitments, facts]
  D --> E[Checks in code]
  E --> F[Human review]
  F --> G[(Encrypted SQLite)]
  G --> H[Answers with sources]
```

## Rules the design follows

- Every stored item keeps its source: meeting, time range and speaker.
- Text written by a model is never used as evidence.
- A user's correction beats the model and survives reprocessing.
- Facts keep their history instead of being overwritten.
- Nothing records unless the user starts it, and nothing leaves the machine by default.

## Roadmap

| Milestone | State |
|---|---|
| M0 Technical spikes | Next |
| M1 Capture and transcript | Not started |
| M2 Speakers and people | Not started |
| M3 Processing and review | Not started |
| M4 Memory and facts | Not started |
| M5 Questions with sources | Not started |
| M6 to M9 Privacy, evaluation, pipeline, optional features | Not started |

## Run the stub

Needs Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run minits --help
uv run pytest
```

## Read more

[Overview](context/project-overview.md) · [Product requirements](context/prd.md) · [Architecture](context/architecture.md) · [Progress](context/progress-tracker.md)

`FastAPI_projects/` holds separate practice code and is not part of the app.
