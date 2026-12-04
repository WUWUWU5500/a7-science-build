# Build log

- Repository initialized after the November 13 deadline; original peer-review draft preserved at `spec-v1` (late tag, not backdated). No A7 runs existed at initialization.
- Adopted approved specification unchanged. Seed 20261113; rebalanced four MC keys by swapping options: G-M03 A→B, G-I01 A→C, V-M03 A→B, V-I01 A→C. No question wording changed. All four troubleshooting keys are blank. 
- Used Assignment 5 as a structural reference; implemented independent PsychoPy Coder task.
- Implemented Coder source, using callback timestamps on one clock and frame intervals calculated only over fixation-to-question transitions. Initial instrumentation is included in the initial build. Python syntax checks passed.
- Manifest checker passed D1–D8 automated checks. Synthetic checker fixture passed all automated output checks; fault suite exercised all 46 property IDs with an automated PASS. Synthetic files are not real timing evidence. 

- Six actual Run-mode files collected locally, P001-P006. First-run evidence committed locally as `b35d586`. All six conditions covered; all 266 automated verdicts passed on independent rechecking.
- Windows checker output stopped on a Unicode minus sign (Q10). Fixed output encoding handling and replaced non-ASCII check labels; CP1252 regression test passed. No experiment code or data changed.
- Regenerated faults from actual P001; all 46 automated property IDs demonstrated a FAIL. Timing audit found six late intervals, with no executed-count deviations. Local fix commit `dc14920`; original six runs and failed checker output preserved in `ee381d8`. Corrected local checker reported no FAIL lines. P001–P006 were completed by the investigator on a personal computer; P001 normal and P002 muted YouTube playback confirmed. Display, answer changes and open-ended entry worked; no other problems reported. P007 was completed by an independent tester unfamiliar with the specification. The tester found lava confusing; the checker did not assess conceptual clarity. Retained the tested passage unchanged and recorded a proposed clarification for future research. Final checker output: 309 PASS, 0 FAIL; seven runs and all six conditions covered. Six late intervals out of 3,360 (0.18%). See `pilot_notes.md` for checks.

## AI-use note

ChatGPT helped revise the specification and balance option positions, generate the seeded assignments, and implement the experiment, checker.I approved scope and diagram mappings, requested removal of practice and reduction of troubleshooting questions, and required manual troubleshooting scoring. ChatGPT also corrected the Windows checker encoding issue, regenerated faults from actual P001, and summarized the seven local test runs. I completed six local runs and arranged one independent test by another person; the model checked the resulting files and drafted concise pilot notes from my observations. 
