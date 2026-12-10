# Minits: project overview

Source of truth for detail: `prd.md`. This file is the short version.

## What

A private, local-first app that records online meetings (system audio + mic, no bot), transcribes them locally, and builds a **sourced, correctable long-term memory**: people, decisions, commitments, facts with history. Ask "what did I agree with Priya about pricing?" and get an answer with the meeting, time, speaker, and a play button.

## Why

Summaries are crowded and cheap (Otter, Fireflies, Fathom, Granola, Circleback, Read.ai, Zoom/Gemini built-ins). The gap is memory that is correct over time, traceable to the spoken moment, and fixable once.

## Users

Primary: an individual professional with many calls per week. Teams are out of scope for the MVP.

## MVP goals

1. Capture with no bot.
2. Transcript, summary, decisions, commitments, each linked to an audio moment.
3. Cross-meeting memory that answers with sources.
4. Review, correct, delete; corrections always win and propagate.
5. Fully local by default.

## Non-goals (MVP)

Beating general summarizers, live suggestions, team sharing, calendar write-back, CRM sync, mobile, video.

## Pipeline

Capture -> Transcribe -> Identify speakers -> Process meeting (LLM step) -> Check (code) -> Review (human) -> Memory store -> Query.

## Principles

Provenance on everything; no feedback loops; user correction wins; facts keep history; ask before saving uncertain items; consent first.

## Milestones

M0 spikes, M1 capture+transcript, M2 speakers+people, M3 processing+review, M4 memory+facts, M5 query, M6 privacy+deletion, M7 evaluation, M8 LangGraph pipeline, M9 optional (MCP, cloud switch). Details: `prd.md` section 12. Current position: `progress-tracker.md`.

## Open questions

OS order (assumed Windows first), local vs cloud extraction model, Hinglish support, audio retention default, browser-extension route. See `prd.md` section 14.
