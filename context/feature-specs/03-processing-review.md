# 03 Processing and review (M3)

Depends on: 02. Status: draft.

## Goal
Turn a labelled transcript into summary, topics, decisions, commitments, facts and open questions, each cited, behind a review gate.

## Requirements
- Model step output is a typed schema; every item cites its source (segment ids or a calendar event). No citation, item dropped.
- Replaceable model adapter (local default, cloud opt-in showing exact text to be sent).
- Check step in plain code: citations valid, dates like "next Friday" resolved against meeting date, names fuzzy-matched to people, duplicates merged.
- Long meetings chunked; results merged by code.
- Confidence gate: below threshold goes to review list. Threshold is a config value (start value, tune).
- Review: accept / edit / reject per item. Edits stored as corrections (source `user`).
- "Not a commitment" stored as labelled hint, not a fact.
- Summary tagged model-written and never used as evidence.
- Re-running adds nothing new (same-source items updated, not duplicated).

## Out of scope
Writing to long-term memory with fact history (04), query (05), review UI beyond CLI.

## Acceptance
- On scripted sample meetings with known truth, report precision/recall for commitments and decisions, plus owner and due-date correctness.
- Dropping a citation from an item causes the check step to reject it (test).
- Re-run on same transcript yields zero new items (test).
- User edit survives a re-run (test).

## Open
Extraction model choice after M0; prompt/schema design.
