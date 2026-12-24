# Practice Coach: build plan

Read `Claude.md` first and follow its rules. Build one chunk at a time, and
stop after each so it can be tested on the iPad.

## Goal
Help people learning a new instrument (viola first) stay motivated to work on the specific thing that
is off. A practice session goes: tune, warm up on scales, play songs.

## Feedback rules
- One thing to fix at a time, said kindly. Not a report card.
- Phrases are written ahead of time, a few per issue, with blanks
  (for example the note name). No AI model in the app.

## Already in v0.7
- Metronome with quiet bars, count-in and an optional tempo ladder
- After Stop: timing feedback (rushing, slowing, ahead or behind), spoken aloud
- For scales: a count of notes in tune (not which notes were off)
- Weekly practice days and minutes, plus a log in parent settings

## Chunks, in order

### 1. Tuner
A simple tuner for the start of practice: play an open string (C, G, D, A),
see whether it is flat, sharp or good.
- Reuse the pitch detection inside `analyze()`, but run it live.
- Test: tune all four strings and compare with a tuner you trust.

### 2. Streak
A small "Day 5 of practice" line, using the log the app already keeps.
- Test: practise on two days in a row and check the count.

### 3. Long pauses
Notice long silences and mention them, without scolding.
- Count silence during a take and the gap between takes.
- Test: stop for a while mid-practice, in a normal noisy room.

### 4. Name the note that was off
"Your F sharp was a bit flat." Needs to know which scale is being played.
- Today a note is compared with the nearest semitone, so a very flat note can
  be mistaken for its neighbour. Knowing the scale fixes this.
- Test: play a scale with one note deliberately flat.

### 5. "You fixed it"
Remember the weak note and say so when it improves next time.
- Test: miss a note on purpose, then play it in tune.

### 6. Steady tempo for songs
A fixed steady beat, not a tempo per song, with a slower "learning" setting
and a way back to the standard tempo.
- The tempo ladder already covers part of this.
- Test: play a song slow, then at standard tempo.

## Decide before building
- `Claude.md` keeps the practice screen to one button, the result and the weekly
  line. The tuner and the slow-down setting each need a new control: where?
- The tuner gives feedback while playing, unlike the rest of the app. OK?
- Tune to the app's current equal-tempered pitches (A = 440), or in pure
  fifths as many string teachers do?
- What counts as a "long" pause?
- Does the streak reset after one missed day?
- Which other instruments should it support, if any?

## Parked
- Other visual rewards: try as an A/B experiment later
- Record and play back; end-of-practice summary (ideas, not agreed)
- Recorded voice clips (the app now uses the browser's voice)
- A standalone device, possibly with a small language model if the written
  phrases feel flat
