# Architecture

Status: initial sketch from PRD sections 7-9. Items marked [verify] are unconfirmed choices; settle them in M0 spikes and record each as an ADR.

## 1. Layers

| Layer | Responsibility | Tech (planned) |
|---|---|---|
| Capture | System audio + mic as two channels, chunked to disk | Windows loopback capture [verify library] |
| Transcription | Segments with word timestamps, channel, confidence | Whisper-family via optimised runtime [verify] |
| Speakers | Mic channel = "you"; system channel clustered | Diarization toolkit [verify licence, gated downloads] |
| Processing | Summary, topics, decisions, commitments, facts, open questions | Replaceable LLM (local default, cloud opt-in) |
| Check | Citations, date resolution, name match, dedupe, contradictions | Plain Python, deterministic |
| Memory | Episodes, entities, facts, commitments, decisions, provenance, corrections | Encrypted SQLite + text index + vector index [verify extension] |
| Query | Intent routing, fixed queries, templated answers | Rules + embeddings; optional LLM over cited items only |
| Interface | CLI first; UI later; optional MCP server | UI stack decided in UI phase |

## 2. Package layout (`src/minits/`)

Created as empty modules as each milestone starts; do not pre-create.

```
capture/      recorder, chunk writer
transcribe/   speech-to-text adapters
speakers/     channel rule, clustering, name matching
process/      LLM step + prompts + schemas
check/        deterministic validators
memory/       schema, repositories, corrections replay, deletion cascade
query/        intents, fixed queries, answer templates
pipeline/     post-meeting flow (plain code first, LangGraph in M8)
cli.py        entry point
```

Dependency direction: interface -> query/pipeline -> memory/check/process -> adapters. `memory` imports nothing from `process`.

## 3. Data model (memory store)

Layers: observations, entities, episodes, facts, commitments, decisions, profile/rules, provenance, corrections. Full table in `prd.md` 8.6.

- Facts: subject, predicate, value, valid_from, valid_to, source segments. A contradicting statement closes the old fact and links the new one.
- Predicate list (config): single-valued (deadline, owner, budget) vs multi-valued (attendees, topics).
- Corrections are append-only and replayed after every reprocessing run.
- Every row has provenance: segment ids + process run id + process version.

## 4. Pipeline

1. Finalise audio and transcript.
2. Label speakers; ask user for unknown names.
3. Extract (model step).
4. Check (code).
5. Pause for review if anything is below the confidence gate.
6. Write to memory with provenance.
7. Nightly: dedupe, mark overdue, close superseded facts, queue doubtful items.

Each step is a recorded process run; steps are idempotent and skipped when input hash is unchanged. Steps 3-6 become a LangGraph graph with checkpoints in M8; queries stay plain code.

## 5. Privacy and security

- No network calls by default (a test asserts this).
- Audio and DB encrypted at rest; key handling [verify, ADR needed].
- Deletion cascades to derived rows, vectors, text index, then wipes free space and verifies with canary text.
- Voice profiles off by default.
- Never log transcript or audio content.

## 6. Evaluation

Synthetic meeting series with known truth; four arms (A transcript search, B +per-meeting summary, C full memory, D long prompt). Metrics in `prd.md` 11. Results land in `docs/eval-reports/`.

## 7. Open technical decisions (to become ADRs)

1. System-audio capture method on Windows.
2. Speech model + runtime.
3. Diarization tool.
4. Extraction model (local vs cloud).
5. SQLite encryption + vector extension.
6. UI shell (desktop vs local web).
