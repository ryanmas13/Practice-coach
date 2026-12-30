# Practice Coach: build plan

Read `Claude.md` first and follow its rules. Build one chunk at a time, and
stop after each so it can be tested on the iPad.

## Where things stand (30 December 2026, v0.14)
Start here when picking this up again.

**Built and in the live app**
- Metronome, count-in, quiet bars and spoken timing feedback
- Tuner for viola and violin (v0.8, v0.11); tried on the iPad with viola
- Weekly goal of 4 practice days (v0.10)
- Learn, Practice, Perform speeds (v0.12)
- Scales / Song switch (v0.13)
- Testing checklist (TESTING.md) and computer checks

**To test next**
- Scales / Song with a real song
- Violin tuner with a real violin
- Do 3 green runs in a row feel reachable?

**To build, in this order**
1. Name the note that was off (scales). First decide how the app learns which scale is being played.
2. Long pauses (all practice)
3. "You fixed it" (depends on 1)
4. Parent view of progress, scales first, on its own screen, with a "Songs: coming soon" placeholder (design first). Today the parent usually nudges or celebrates progress, so design it to help with that.
5. Better timing feedback for songs (quicker notes, longer notes, rests), then fill in songs in the parent view
6. Parent PIN
7. Cello

Each saved take records its speed level from v0.14. Later features should save their own details (missed notes, pauses) so the parent view has history.

Parked ideas are at the bottom.

## Goal
Help people learning a new instrument (viola first) stay motivated to work on the specific thing that
is off. A practice session goes: tune, warm up on scales, play songs.

## Feedback rules
- One thing to fix at a time, said kindly. Not a report card.
- Phrases are written ahead of time, a few per issue, with blanks
  (for example the note name). No AI model in the app.

## Already in the app
- Metronome with quiet bars, count-in and an optional tempo ladder
- After Stop: timing feedback (rushing, slowing, ahead or behind), spoken aloud
- For scales: a count of notes in tune (not which notes were off)
- A log of the last 500 takes, on the device only

## Details of each feature

### 1. Tuner (done, v0.8, tested on the iPad)
A Tune button under Start. Viola open strings (C, G, D, A), A = 440.
- To change: `STRINGS` and `IN_TUNE` (8 cents) in index.html.

### 2. Weekly goal (v0.10; replaces the streak idea)
Nothing resets. The screen shows the days practiced in the last 7 days
(today and the 6 before) against a goal of 4, with one message:

| Share of goal | Days, at goal 4 | Message |
|---|---|---|
| 75% or more | 3 or more | You inspire me! |
| 50% or more | 2 | Great work this week. |
| Above 0 | 1 | Just one more day! |
| 0 | 0 | Try for 2 days this week. |
| Never practiced | | Welcome! |

A day counts if it has at least one take of 15 seconds or more. Tuning alone
does not count.

**If it doesn't work**
- Goal too easy or hard: change "Practice days per week" in parent settings.
- Wording or bands: edit `weekMessage()` in index.html.
- What counts as a day, or the 7-day window: edit `renderWeek()`.
- Back to the old line (days and minutes): revert the v0.10 commit.
- Watch for: does it motivate, or does the player ignore it?

### Instruments (violin done, cello to build)
An "Instrument" choice in parent settings, saved on each device. Viola is the
default.
- Violin (v0.11): the tuner listens for G, D, A, E. Scale feedback already
  covers first position (up to about 1050 Hz); higher notes are not heard.
- Cello (later): C, G, D, A an octave below viola. Both the tuner and scale
  feedback need a lower pitch range (down to about 60 Hz). Test on a real
  cello, since an iPad microphone may pick up low notes weakly.
- To change: `INSTRUMENTS` in index.html.

### Parent PIN (planned: build before cello)
Replace the math question with a 4-digit PIN, so players stay out of settings.
- Saved on the device only, never in the code. Each device has its own.
- The first tap on the gear asks to create it. It can be changed in settings.
- No recovery option. Clearing the app's website data resets it, and also
  erases the practice history and settings.

### Three speeds: Learn, Practice, Perform (v0.12)
The parent sets one tempo, the Perform tempo. No sliders on the practice screen.
- Learn 60%, Practice 80%, Perform 100%. Starts at Practice the first time,
  then remembers the level between days.
- Up one level after 3 green runs in a row.
- Down one level after 3 red runs in a row, said kindly. Yellow stays put and
  restarts both counts.
- Takes with too few notes heard do not count.
- Three small dots show progress toward the next level.
- The player can tap a slower level, but has to earn a faster one.
- Locked while the beat is playing.
- Green and red are about timing only for now.
- To change: `LEVELS`, `RUNS_UP` and `RUNS_DOWN` in index.html.
- The old automatic speed-up stays off; if kept, only Perform runs count.
  Folding it into the levels comes later.

### Scales / Song switch (v0.13)
Two buttons above the speeds. The app opens on Scales; locked while playing.
- Each has its own Perform tempo (parent settings) and its own speed level.
- Song feedback is timing only, and can mark quicker notes as off the beat.
  Improving that is the next step for songs.
- A new song starts at the last song's level; the player can tap slower.

### Parent view of progress (after three speeds; design first)
Let the parent see that the player is steady at Perform, so they can decide
whether to raise the tempo. Design this separately; do not build it together
with the three speeds.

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

### 6. Steady tempo for songs (done: see speeds and Scales / Song above)
Test: play a song at Learn, then at Perform.

## Decide before building
- Tune to the app's current equal-tempered pitches (A = 440), or in pure
  fifths as many string teachers do?
- What counts as a "long" pause?

## Parked
- Other visual rewards: try as an A/B experiment later
- Record and play back; end-of-practice summary (ideas, not agreed)
- Recorded voice clips (the app now uses the browser's voice)
- A standalone device, possibly with a small language model if the written
  phrases feel flat
