# Build log

- Repository initialized after the November 13 deadline; original peer-review draft preserved at `spec-v1` (late tag, not backdated). No A7 runs existed at initialization.
- Adopted approved specification unchanged. Seed 20261113; rebalanced four MC keys by swapping options: G-M03 A→B, G-I01 A→C, V-M03 A→B, V-I01 A→C. No question wording changed. All four troubleshooting keys are blank. Original diagram bytes retained; reversed-arrow filename intentional; dashed volcano terminology elements intentional per investigator.
- Used Assignment 5 as a structural reference; implemented independent PsychoPy Coder task.
- Implemented Coder source, using callback timestamps on one clock and frame intervals calculated only over fixation-to-question transitions. Initial instrumentation is included in the initial build. Python syntax checks passed; PsychoPy is not installed in the build container, so actual visual execution is pending.
- Manifest checker passed D1–D8 automated checks. Synthetic checker fixture passed all automated output checks; fault suite exercised all 46 property IDs with an automated PASS. Synthetic files are not real timing evidence. Actual first Run-mode check, naive run, timing audit and fixes remain pending.

## AI-use note

ChatGPT helped draft the specification and incorporate peer review, extract the supplied science materials, balance option positions, generate the seeded assignments, and implement the experiment, checker, synthetic fault tests and report scripts. The investigator approved scope and diagram mappings, requested removal of practice and reduction of troubleshooting questions, and required manual troubleshooting scoring. AI-generated code was syntax-checked and the checker tested on manifests and synthetic data; actual PsychoPy behavior and timing must be tested locally. Update this paragraph with any corrections, rejected suggestions or subsequent AI edits made during the actual runs.
