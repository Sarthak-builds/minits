# Glossary

Domain terms only. Use these words in code, specs and UI.

- **Meeting:** one recorded session with time, participants, topics.
- **Observation:** raw captured data: audio chunk or transcript segment.
- **Segment:** transcript span with start, end, channel, text, confidence.
- **Channel:** `mic` (you) or `system` (everyone else).
- **Entity:** person, organisation, project or topic.
- **Fact:** statement with subject, predicate, value, valid-from, valid-to, sources.
- **Predicate list:** config naming which predicates are single-valued vs multi-valued.
- **Supersede / close:** end-date an old fact or decision when a new one contradicts it; keep history.
- **Commitment:** owner promises counterparty a task, optional due date; status open / done / dropped. Overdue is not a status: it means open with a due date in the past, worked out when asked.
- **Decision:** what was decided, by whom, when; status active / superseded.
- **Provenance:** segments + process run + process version behind any memory item.
- **Citation:** reference from an item to its source: transcript segments or a calendar event. No citation, item dropped. A user edit is a Correction, not a Citation.
- **Confidence gate:** threshold below which an item goes to the review list instead of memory.
- **Review list:** items awaiting accept / edit / reject.
- **Correction:** append-only user edit; replayed after reprocessing; always wins over the model.
- **Process run:** one recorded execution of a pipeline step.
- **Feedback loop:** using model-written output as evidence for new memory. Forbidden.
- **Private mode:** hotkey that pauses recording and drops the captured window.
- **Arm (A-D):** evaluation baseline configuration.
