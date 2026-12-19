# Minits: PRD and specs (MVP)

**Name:** Minits (project name; product name may change later).
**Status:** draft v0.1, 10 Dec 2026.
**Basis:** this is my own design. It reuses the memory design from the gallery MVP spec and the market check done in the planning conversation (Otter, Fireflies, Fathom, Granola, Circleback, Read.ai, Zoom AI Companion, Gemini in Meet). Tool names and numbers for the speech parts come from my own knowledge and are marked **[verify]**. "Start value" means a number to tune, not a fact.

---

## 1. Summary

A private, local-first app that listens to your online meetings (Zoom, Google Meet, anything that plays through your computer), writes a transcript and summary, and, most importantly, **remembers**. It tracks people, decisions, commitments and facts across meetings, shows where every item came from, and lets you ask things like "what did I agree with Priya about pricing?" or "what is still open from last week?".

Summaries are a crowded, cheap market. The gap is **long-term memory that is correct, sourced and correctable**: facts that change over time, commitments with owners and deadlines, and a record of where each item came from.

## 2. Problem

| Pain | Today |
|---|---|
| Decisions and promises are forgotten or buried in transcripts | Tools give one summary per meeting, with weak search across meetings |
| Facts change ("deadline moved") | Old and new statements sit side by side with no "current" answer |
| Summaries contain mistakes | You can't trace a line to the moment it was said, and fixes don't stick |
| Tools don't know which commitments are *yours* | Action items are listed for everyone |
| Privacy | Many tools upload audio to their servers, and bots in the call make people uncomfortable |

## 3. Users

- **Primary:** an individual professional with many calls a week (founder, manager, consultant, freelancer, student with group projects).
- **Secondary:** small teams later. Out of scope for the MVP.

## 4. Goals and non-goals

**Goals**
1. Capture a meeting with **no bot** joining.
2. Produce a transcript, summary, decisions and commitments, each linked to a moment in the audio.
3. Keep a **memory** across meetings that answers questions with sources.
4. Let the user review, correct and delete, with corrections that always win and spread to everything built on them.
5. Run **fully local by default**.

**Non-goals (MVP)**
- Beating Otter, Gemini or Zoom at general summaries.
- Real-time suggestions during the meeting.
- Team sharing, calendar write-back, CRM sync.
- Mobile app (laptop first, as with the gallery project).
- Video recording. Audio only.

## 5. Principles (carried over from the gallery spec)

1. **Every memory item has a source:** the meeting, the time range, who said it, and which process produced it.
2. **No feedback loops:** facts are built only from transcript text, calendar data and your own edits. Model-written summaries and answers are never used as evidence for new facts.
3. **Your correction beats the model** and is replayed after any reprocessing.
4. **Facts keep history:** a changed fact gets an end date; the old one stays for "as of" questions.
5. **Ask before saving uncertain items:** low-confidence commitments go to a review list, not straight into memory.
6. **Consent first:** nothing records without the user starting it, and participants are told.

## 6. User stories

| ID | As a user I want to | So that |
|---|---|---|
| U1 | Start and stop capture with one hotkey, or auto-start from a calendar event | I never forget to record |
| U2 | See a live "recording" indicator and a consent reminder | Everyone knows |
| U3 | Get a transcript with speakers, and a summary, decisions and action items right after the meeting | I don't write notes |
| U4 | Click any summary line and hear the moment it came from | I can check it |
| U5 | See "my commitments" and "what others owe me", with due dates | I follow up |
| U6 | Ask "what did we decide about X?" and "what's still open?" | I don't reread transcripts |
| U7 | Ask "what is the current deadline for X?" and see the history | I trust the answer |
| U8 | Fix a name, a speaker, or a wrong commitment once | The fix applies everywhere |
| U9 | Delete a meeting, a person, or everything about a topic, and verify it is gone | I stay in control |
| U10 | Mark a meeting or a section private so it is never stored | Sensitive talks stay out |

## 7. System overview

Flow: **Capture → Transcribe → Identify speakers → Process meeting → Review → Memory store → Ask.**

| Layer | Job | Model or tool needed? |
|---|---|---|
| Capture | Record system audio and microphone as two channels | Recorder only |
| Transcription | Speech to text with timestamps | Local speech model |
| Speaker identity | Label who spoke | Channel split plus speaker clustering |
| Meeting processing | Summary, decisions, commitments, facts | Local or optional LLM, with checks |
| Memory builder | Meetings, people, facts, commitments, history | Your code (deterministic) |
| Query | Answer questions with sources | Rules, embeddings, fixed queries; optional LLM |
| Interface | Desktop window or local web page; optional MCP server | UI code |

Unlike the gallery app, this one **does need a language model** for the step that turns messy talk into decisions and commitments. Keep it replaceable (local model by default, optional cloud model the user turns on), and keep all of its output behind a review gate and the no-feedback rule.

## 8. Functional requirements

### 8.1 Capture
- Records the **system audio** (what the other people say) and the **microphone** (what you say) as separate channels. Separate channels give a cheap, accurate "you vs others" split.
- Works for any app that plays audio on the computer, with no bot and no plugin in the meeting.
- Start and stop by hotkey, button, or calendar trigger. A visible indicator shows while recording.
- Writes audio in short chunks to disk so a crash loses at most a few seconds.
- The audio file is encrypted at rest. The user chooses whether to keep audio after transcription (default: keep for 30 days, start value, so moments can be replayed; transcript kept longer).
- **Platform note [verify]:** capturing system audio differs by operating system. Windows and macOS each have their own methods, and macOS typically needs extra permissions. Spike this first.

### 8.2 Transcription
- Local speech-to-text with word timestamps. A Whisper-family model run through an optimised runtime is the likely choice **[verify current best option, licence, and Hindi/Hinglish accuracy]**.
- Streaming draft during the meeting (optional), final pass after it ends.
- Custom vocabulary from your contacts, project names and calendar titles, to reduce name errors.
- Output: segments with start time, end time, channel, text, per-segment confidence.

### 8.3 Speaker identity
- **You** = the microphone channel. This is the main-user rule and is reliable.
- **Others** = the system channel. Separate them with speaker clustering **[verify tooling and licence; the commonly used open toolkit has gated model downloads]**.
- Name matching: map clusters to names from the calendar attendee list and meeting-app display names when available, then ask the user to confirm once per new person. After confirmation, remember a voice profile **only if the user opts in** (voice is biometric data; default off).
- Unknown speakers stay "Speaker 2" until labelled. Corrections replay.

### 8.4 Meeting processing
Produces, from the transcript only:
1. **Summary** (short, tagged as model-written, never used as evidence).
2. **Topics** with time ranges.
3. **Decisions:** what, who decided, when, source lines.
4. **Commitments:** who, to whom, what, due date (if said), source lines, confidence.
5. **Facts and updates:** statements about the world that matter later, for example "launch date is 15 Dec", "budget is 5 lakh", each with source lines.
6. **Open questions.**

Rules:
- Every item cites its source: transcript segments or a calendar event. An item without a citation is dropped. User edits are Corrections, not citations.
- Dates like "next Friday" are resolved by code against the meeting date, not by the model.
- Names are matched to the people list by code, with fuzzy matching.
- Items below the confidence gate go to the review list. High-confidence items are saved but still editable.
- Chunk long meetings and merge results by code. Re-running processing must not duplicate items (same-source items are updated, not added again).

### 8.5 Review and corrections
- After each meeting, a **review screen** lists new decisions, commitments and facts as cards: accept, edit, reject.
- Edits are stored as correction records with source "user", and are replayed after any reprocessing, so a re-run never undoes them.
- Merging or splitting people ("Priya S." and "Priya") updates every item that used them.
- "Not a commitment" teaches the extractor a per-user hint (stored as a labelled example, not as a memory fact).

### 8.6 Memory store
One encrypted SQLite file with search indexes for text and vectors (same stack as the gallery spec). Layers:

| Layer | Contents |
|---|---|
| Observations | Audio chunks, transcript segments (with timestamps, channel, confidence) |
| Entities | People, organisations, projects, topics |
| Meetings | Sessions (time, participants, calendar link, topic list) |
| Facts | Statements with subject, predicate, value, valid-from, valid-to, source segments |
| Commitments | Owner, counterparty, task, due date, status (open, done, dropped; overdue is derived: open and past due), history of changes |
| Decisions | Decision text, date, participants, status (active, superseded) |
| Profile and rules | Your preferences (for example "never store meetings with title containing 'HR'"), contact notes |
| Provenance | For every item above: which segments and which process version made it |
| Corrections | Append-only user edits, replayed after reprocessing |

Fact behaviour (the same idea as the gallery app): a new statement that contradicts an active fact closes the old one with an end date and links the two. Which predicates allow only one value (deadline, owner, budget) and which allow many (attendees, topics) is set in a small predicate list, so no model has to judge contradictions.

### 8.7 Query
Same approach as the gallery app: rules and embeddings for understanding, fixed queries for lookup, templates for the answer.

| Intent | Example | Source |
|---|---|---|
| Open commitments | "What do I owe people?", "What is Rahul supposed to send me?" | Commitments by owner and status |
| Decision lookup | "What did we decide about pricing?" | Decisions by topic, newest active first |
| Current value | "What's the current launch date?" | Facts, as of today, with history on request |
| History | "How did the deadline change?" | Facts and their closed versions |
| Meeting recall | "What did Priya and I talk about last Tuesday?" | Meetings by person and date |
| Quote | "When did someone mention the vendor?" | Text and vector search over transcript, with timestamps |
| Summary of a period | "What happened this week?" | Meeting summaries (marked model-written) |

Answers always include the source meeting, time, speaker and a play button. Questions that need open-ended synthesis can go to the optional LLM, using only retrieved, cited items as input.

### 8.8 Privacy, consent and deletion
- **Consent:** a one-click message the user can send or read aloud ("I'm recording this for my notes"), a visible indicator, and an option to pause. Recording laws differ by country and region, and some require everyone's consent. The app should make consent easy, but legal responsibility stays with the user. **[Get proper legal advice before any public release; this PRD is not legal advice.]**
- **Private mode:** one hotkey pauses recording and drops what was captured in that window.
- **Excluded meetings:** rules by title, attendee or calendar to never record.
- **Local by default:** no audio or text leaves the device unless the user turns on an optional cloud model, and then only the minimum text, shown to the user first.
- **Deletion:** delete a meeting, person or topic. The app removes the item, everything derived from it (summaries, facts, commitments, vectors, text-index entries), wipes freed space, and then runs a check that nothing remains. Same cascade-and-verify design as the gallery spec.
- **Sensitive content:** detect and mask card numbers, passwords, ID numbers in stored text, optionally.
- Voice profiles off by default and deletable.

### 8.9 Interfaces
- **Desktop app or local web page:** meeting list, transcript with click-to-play, review screen, commitments board, search box.
- **Command-line tool** for testing and automation.
- **Optional MCP server** so another assistant can ask the memory (read-only by default, no raw audio, no sensitive items).
- No cloud account and no sign-in.

## 9. Workflow (post-meeting pipeline)

Steps run in order, each recorded as a process run so it can be explained, rolled back or skipped if its input hasn't changed:

1. Finalise audio and transcript.
2. Label speakers, ask the user for unknown names.
3. Extract topics, decisions, commitments, facts (model step).
4. **Check step** (code): every item has citations, dates are resolved, names are matched, duplicates are merged, contradictions are handled by the predicate list.
5. **Pause for review** (human in the loop) when anything is below the gate.
6. Write to memory with provenance.
7. Nightly job: merge duplicates, close facts that were superseded, queue doubtful items for review.

**Where LangGraph fits:** this pipeline is a good use. It is a multi-step flow with state, a retry loop for the model step, a **pause for human approval**, and resumable runs after a crash. Build steps 3 to 6 as a graph with a saved checkpoint at each step. Queries stay plain code, as in the gallery app. LangChain's retrievers are not needed.

## 10. Non-functional requirements (start values, tune on a laptop)

| Area | Target |
|---|---|
| Recording overhead | Under 5% CPU while recording, no dropped audio on a mid-range laptop |
| Transcription speed | Faster than real time after the meeting ends |
| Post-meeting wait | Summary, decisions and commitments ready within 10 minutes of a one-hour meeting |
| Query latency | Under 1 s for structured questions, under 3 s with text search |
| Crash safety | At most 10 s of audio lost; processing resumes where it stopped |
| Storage | Audio about tens of MB per hour (depends on format); text and memory are small |
| Privacy | No network calls by default; verify with a network check test |
| Security | Encrypted audio and database; sensitive items need a PIN to reveal |

## 11. Evaluation plan

No public benchmark covers long-term meeting memory with changing facts. Borrow ideas from the memory benchmarks in the earlier research (LongMemEval-style questions, temporal questions, abstention) and build a small one.

**Test data**
- A set of **synthetic meeting series** with known truth: scripted conversations (text first, then text-to-speech for audio) where decisions, owners, dates and updates are known. Include changes ("deadline moves twice"), reversals, and distractor talk.
- A private set from your own real meetings (with consent), scored locally; publish only the numbers.
- Public meeting corpora exist for transcription and diarization research **[verify licences]**.

**Metrics**

| Layer | Metric |
|---|---|
| Transcription | Word error rate on a sample, including names and Hinglish |
| Speaker labelling | Share of words attributed to the right person |
| Commitment extraction | Precision, recall, and correct owner and due date |
| Decision extraction | Precision and recall |
| Fact updates | Share of "current value" questions answered correctly after a change |
| Provenance | Share of items whose citation really supports them |
| Memory quality | Junk rate, duplicate rate, loop test: do re-runs add anything new? |
| Corrections | Do edits survive reprocessing and spread to dependent items? |
| Deletion | Canary text must be absent from all stores after deletion |
| Query | Accuracy per intent, abstention when the answer isn't there |

**Baselines (comparison arms)**
- A: transcript search only.
- B: transcript plus one summary per meeting (what most tools give).
- C: the full memory (commitments, facts with history, corrections).
- D: one long prompt containing all transcripts (shows where it breaks as meetings pile up).

The headline claim to test: on "current value", "open commitments" and "history" questions, memory beats search and long-prompt baselines, and costs less per question.

## 12. Milestones (about 15–20 hours a week)

| # | Milestone | Done when |
|---|---|---|
| M0 | Spikes | System-audio plus mic capture works on your laptop; a local transcription run measured for speed and accuracy; a speaker-clustering run on a two-person test; a model step that extracts commitments from sample text |
| M1 | Capture and transcript | Record, stop, transcript with timestamps and channels saved; crash test passes |
| M2 | Speakers and people | You vs others correct; names confirmed once and reused; calendar names matched |
| M3 | Processing and review | Decisions and commitments extracted with citations; review screen works; re-running adds nothing new |
| M4 | Memory and facts | Facts with start and end dates; "current deadline" test passes; corrections survive reprocessing |
| M5 | Query | The seven intents answer with sources; chips for fixing the parse |
| M6 | Privacy and deletion | Consent flow, private mode, excluded meetings, verified deletion |
| M7 | Evaluation | Synthetic meeting set, all four arms run, results report with per-category numbers and failures |
| M8 | LangGraph pipeline | Post-meeting steps run as a graph with approval pause and resume; compare with plain code |
| M9 | Optional | MCP server, cloud model switch, mobile or browser extension capture |

## 13. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Legal and consent rules for recording | Could block use or public release | Consent tooling, private mode, local only, legal advice before sharing the app |
| System-audio capture is awkward per operating system | Delays M1 | Spike first; start on one OS |
| Speaker labelling is weak for several remote speakers | Wrong owners on commitments | Mic-channel rule for "you", calendar names, review gate, show confidence |
| Transcription errors on names, accents, Hinglish | Wrong people and facts | Custom vocabulary, confidence, review, audio replay |
| Model invents commitments | Junk memory (the Mem0 audit problem) | Citations required, review gate, no feedback loops, junk-rate metric |
| Employers ban recorders | Limited use | Local only, excluded-meeting rules, test on your own calls first |
| Competing with funded products | Weak differentiation | Focus on memory correctness, history and privacy, not on summaries |
| Voice data is biometric | Privacy harm | Off by default, deletable |

## 14. Open questions

1. Which operating system first (Windows, macOS)? *Working assumption: Windows (dev machine is Windows 11).*
2. Local-only extraction model vs optional cloud model: how good is the local one on commitments? (Decide after M0.)
3. Is Hinglish or Hindi support required for your own meetings?
4. Keep audio or discard after transcription (default)?
5. Do you want a browser-extension route later to get speaker names from Meet and Zoom pages? **[verify terms of service]**

## 15. What to verify before building

- System-audio capture method on your OS.
- A suitable local speech model: accuracy on your accent and speed on your laptop.
- Speaker clustering tool: accuracy, licence, whether downloads are gated.
- A local model good enough to extract commitments, or the decision to use a cloud model.
- Recording and consent rules for the places you work in.

## 16. How it connects to your other projects

| Piece | Reused from |
|---|---|
| Encrypted SQLite file with text and vector search | Gallery memory spec |
| Meetings, entities, facts with start and end dates, provenance, corrections, cascade deletion | Gallery memory spec |
| Query pipeline with rules, embeddings and fixed queries | Gallery memory spec |
| Memory linter idea (checks before saving) | Earlier project list (#2) |
| LangGraph approval-pause pipeline | Customer-support memory project idea |
| Evaluation harness and ablation arms | Earlier project list (#1) |
