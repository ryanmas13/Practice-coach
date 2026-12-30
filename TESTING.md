# Practice Coach: testing

Do this so a new feature does not break one that worked.

## 1. Computer checks (before every merge)
`python3 tests/check.py`

Covers the tuner (viola and violin), weekly goal, speed levels, Scales / Song and basic timing
feedback with made-up sound. It does not test a real instrument, the iPad
microphone, the spoken voice or the parent settings screen.

## 2. Basic checks on the iPad (about 5 minutes, after each update)
| Do | You should see |
|---|---|
| Reload and look bottom-left | The new version number |
| Tap Tune, play each open string | The right string name, and flat, sharp or in tune |
| Tap Done tuning | Back to the main screen |
| Tap Start | Four counted beats, then the lamp pulses |
| Play a scale with the beat, tap Stop | One result, spoken aloud |
| Tap Song, then Scales | The beat number and lit speed change to match each |
| Look at Learn, Practice, Perform | One is lit; faster ones cannot be tapped |
| Look at the bottom line | Days practiced this week and a message |
| Tap the gear, answer the question | Parent settings open |
| Check Instrument and both Perform tempos | What you set before |

## 3. User testing (watch, do not help)
Note what happens; fix later.
- Do they find Tune on their own, and get all four strings in tune?
- Do they switch to Song when they start a song?
- Is it clear what Learn, Practice and Perform mean?
- Do 3 green runs in a row feel reachable? Does moving down upset them?
- Do they tap around instead of playing?
- Does the result tell them what to do differently next time?
- Does the weekly message motivate them, or is it ignored?

| Date | Version | What happened | Keep, change or remove |
|---|---|---|---|
|  |  |  |  |
