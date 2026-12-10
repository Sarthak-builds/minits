# 01 Capture and transcript (M1)

Depends on: M0 spikes (capture method, speech model). Status: draft.

## Goal
Record system audio + mic as separate channels, stop, and get a timestamped, channel-tagged transcript saved to disk.

## Requirements
- Start/stop by CLI command (hotkey and calendar trigger later). Visible recording indicator.
- Two channels: `mic`, `system`. No bot, no meeting plugin.
- Audio written in short chunks; crash loses at most 10 s.
- Audio encrypted at rest. Retention setting (default keep 30 days).
- Local transcription with word timestamps; custom vocabulary input (names, projects).
- Segment = start, end, channel, text, confidence.
- Nothing records unless the user starts it.

## Out of scope
Speaker naming (02), extraction (03), streaming draft, UI.

## Acceptance
- Record 2 min with a known two-voice playback: transcript saved, channels correct.
- Kill the process mid-recording: at most 10 s lost, partial recording recoverable and transcribable.
- Transcription faster than real time after stop (measure; record in `docs/eval-reports/`).
- Test asserts no network calls during capture + transcription.
- Logs contain no transcript or audio content.

## Open
Capture library, speech runtime, encryption approach (ADRs).
