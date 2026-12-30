# Practice Coach

A simple web app (index.html) that helps people learning a new
instrument (viola first) practice. It plays a metronome with quiet
"drop-out" bars, records the player through the microphone, and after
Stop gives one spoken sentence of feedback on timing (and tuning for
scales). It runs on an iPad from GitHub Pages, locked with Guided Access.

## How to work with me
- I'm learning to code. Explain your plan in plain English before editing,
  and say which part of index.html each change touches.
- Keep each change small and focused on one feature.
- After editing, summarize what changed and why, in a few sentences.

## Testing
- Every new or changed feature updates TESTING.md and tests/check.py.
- Run `python3 tests/check.py` before merging into main.

## Rules for the app
- Everything stays in one file, index.html, as much as possible. No external libraries without my permission and prior explanation of why its needed.
- Keep the practice screen minimal: one Start/Stop button, a small Tune
  button, the Scales / Song switch, the three speed buttons with progress dots, the result, and the
  weekly goal line (see PLAN.md). Settings stay behind the grown-ups question.
- Audio never leaves the device.
- Bump the version label in the bottom-left corner (e.g. v0.6 -> v0.7)
  with every change.
