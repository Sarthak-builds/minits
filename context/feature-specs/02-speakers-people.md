# 02 Speakers and people (M2)

Depends on: 01. Status: draft.

## Goal
Label who said what, and keep a people list that is confirmed once and reused.

## Requirements
- `mic` channel is always "You".
- `system` channel: cluster speakers; unknown stay "Speaker N".
- Suggest names from calendar attendees and meeting display names; user confirms once per new person.
- People entity: name, aliases. Merge and split update every item that referenced them.
- Voice profile: opt-in only, default off, deletable.
- Name corrections are stored as corrections and replayed.

## Out of scope
Calendar write-back, team directories, voice profiles on by default.

## Acceptance
- Two-person test call: You vs other is 100% correct by channel; other speaker clustered consistently.
- Confirming "Speaker 2 = Priya" once relabels all segments in that meeting and is reused next meeting when matched.
- Merge "Priya S." into "Priya": all references update; undo possible via corrections log.
- Speaker labelling metric (share of words correctly attributed) computed on the test set.

## Open
Diarization tool and licence (ADR).
