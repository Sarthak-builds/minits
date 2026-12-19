# 04 Memory and facts (M4)

Depends on: 03. Status: draft.

## Goal
Persist reviewed items in one encrypted SQLite store with provenance, fact history, and corrections that survive reprocessing.

## Requirements
- Tables for observations, entities, meetings, facts, commitments, decisions, profile/rules, provenance, corrections (PRD 8.6).
- Facts: valid_from / valid_to. A contradicting statement for a single-valued predicate closes the old fact and links to the new one. Predicate list is config.
- Commitments: status open / done / dropped with change history. Overdue is derived at query time (open and due date past), not stored.
- Every row links to source segments and process run + version.
- Corrections append-only, replayed after reprocessing; dependent items update.
- Text index and vector index over transcript segments.
- Encrypted at rest.
- No feedback loops: facts built only from transcript, calendar, user edits (test: summary text never appears as a fact source).

## Out of scope
Query intents (05), deletion cascade (06).

## Acceptance
- Deadline moved twice across three meetings: current value correct, "as of" earlier date returns the earlier value, history shows all three.
- Edit a commitment owner, reprocess the meeting: edit still applied.
- Every row has non-empty provenance (test over whole DB).
- DB file unreadable without key (test).

## Open
SQLite encryption approach and vector extension (ADR).
