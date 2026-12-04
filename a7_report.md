# Assignment 7 report

## Part C — verification

Current complete test files: 0; unique conditions: 0/6. Synthetic fixtures excluded.

| Property | Manifests |
|---|---|
| D1 | PASS: exact condition combinations |
| D2 | PASS: 210 sequential IDs, blocks, balance and reproducible RNG |
| D3 | PASS: topic sequence |
| D4 | PASS: six distinct existing diagram paths; PILOT: inspect six images: equivalent labels/base and supplemental cues |
| D5 | PASS: experimental-only manifest scope |
| D6 | PASS: item counts, uniqueness and order |
| D7 | PASS: prompt/options/key validity and balanced keys; UNDETERMINED: scientific correctness requires investigator review; option display order requires pilot |
| D8 | PASS: 225–300 words for each passage; UNDETERMINED: readability estimate and investigator review separate from word counts |
| Q1 | UNDETERMINED: no actual event/frame file yet |
| Q2 | UNDETERMINED: no actual event/frame file yet |
| Q3 | UNDETERMINED: no actual event/frame file yet |
| Q4 | UNDETERMINED: no actual event/frame file yet |
| Q5 | UNDETERMINED: no actual event/frame file yet |
| Q6 | UNDETERMINED: no actual event/frame file yet |
| Q7 | UNDETERMINED: no actual event/frame file yet |
| Q8 | UNDETERMINED: no actual event/frame file yet |
| Q9 | UNDETERMINED: no actual event/frame file yet |
| Q10 | UNDETERMINED: no actual event/frame file yet |
| Q11 | UNDETERMINED: no actual event/frame file yet |
| O1 | UNDETERMINED: no actual event/frame file yet |
| O2 | UNDETERMINED: no actual event/frame file yet |
| O3 | UNDETERMINED: no actual event/frame file yet |
| O4 | UNDETERMINED: no actual event/frame file yet |
| O5 | UNDETERMINED: no actual event/frame file yet |
| O6 | UNDETERMINED: no actual event/frame file yet |
| O7 | UNDETERMINED: no actual event/frame file yet |
| O8 | UNDETERMINED: no actual event/frame file yet |
| O9 | UNDETERMINED: no actual event/frame file yet |
| O10 | UNDETERMINED: no actual event/frame file yet |
| O11 | UNDETERMINED: no actual event/frame file yet |
| O12 | UNDETERMINED: no actual event/frame file yet |
| O13 | UNDETERMINED: no actual event/frame file yet |
| O14 | UNDETERMINED: no actual event/frame file yet |
| O15 | UNDETERMINED: no actual event/frame file yet |
| O16 | UNDETERMINED: no actual event/frame file yet |
| O17 | UNDETERMINED: no actual event/frame file yet |
| O18 | UNDETERMINED: no actual event/frame file yet |
| O19 | UNDETERMINED: no actual event/frame file yet |
| O20 | UNDETERMINED: no actual event/frame file yet |
| O21 | UNDETERMINED: no actual event/frame file yet |
| O22 | UNDETERMINED: no actual event/frame file yet |
| O23 | UNDETERMINED: no actual event/frame file yet |
| O24 | UNDETERMINED: no actual event/frame file yet |
| O25 | UNDETERMINED: no actual event/frame file yet |
| O26 | UNDETERMINED: no actual event/frame file yet |
| O27 | UNDETERMINED: no actual event/frame file yet |
| I1 | UNDETERMINED: no actual event/frame file yet |
| I2 | UNDETERMINED: no actual event/frame file yet |
| I3 | UNDETERMINED: no actual event/frame file yet |

PILOT means the stated screen behavior must be observed. A mismatch to the listed expected behavior is a failure; see `pilot_notes.md` for actual observations (not yet supplied). UNDETERMINED means no sufficient evidence; physical timing requires hardware and scientific validity requires investigator review.

Fault suite: see `faults/README.md` for changes, expected and observed failures.

### Material readability

- groundwater: 254 whitespace-delimited words; approximate Flesch–Kincaid grade 10.6 (heuristic syllable count; not proof of suitability).
- magma: 275 whitespace-delimited words; approximate Flesch–Kincaid grade 10.4 (heuristic syllable count; not proof of suitability).

### Runs

No actual runs yet.

Naive run and computer details: see `pilot_notes.md`.

### Fixes

No fix commits recorded yet. Do not invent a failure. Document the check or pilot observation for each actual fix in `build_log.md`.

## Part D — timing audit

Fixed-duration event: fixation, expected `round(0.5 × refresh_rate_hz)` executed flip intervals; question onset is the final flip. Intervals over 1.5 nominal frames are counted once as late.

| Run | Label | Hz | Expected counts (frequency) | Observed counts (frequency) | Windows | Duration ms min/median/max | Late intervals | Count deviations | Duration >1 frame from 500 ms | Max interval ms | Measured Hz |
|---|---|---:|---|---|---:|---|---:|---:|---:|---:|---|
| Pending actual runs | — | — | — | — | — | — | — | — | — | — | — |

### Deviations by window

No deviations listed from available actual files; no timing conclusion if no runs.

### Three bins

| Bin | Timing claims | Evidence / limit |
|---|---|---|
| Verified from software timestamps | Q7, Q10; O14–O21, O23–O27; I1–I2 | Executed flip counts, callback timestamps, study/response durations and detected late intervals can be compared to the CSV logs. Pending until real files exist. |
| Bounded but not verified | Q4, Q5, Q8–Q11; O14–O16, O22 | Self-paced screen transitions and detected mouse press are software events; polling/refresh and selected or measured refresh rate limit precision. Pilot can observe controls, not prove physical timing. |
| Out of reach without hardware | Physical onset of passage, diagram, fixation and question; actual mouse actuation (Q7/Q10, O14–O16, I3) | Photodiode and response hardware required. No sound/video stimuli in task. |

Idle vs video condition and computer differences: document in `pilot_notes.md`; run labels are not independent proof of browser state.

No real research-participant data are included.
