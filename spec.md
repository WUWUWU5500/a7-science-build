# Assignment 7 — Specification (`spec.md`)

**Project:** Science Text–Diagram Comprehension: Directional Cues and Mental Tracing  
**Status:** Investigator-approved revision after peer review; original `spec-v1` tag status must be checked in the local repository  
**Software:** PsychoPy Coder, using a plain-text Python experiment script (`experiment.py`)  
**Basis:** *Method_Revised.docx*, particularly Present Study, Experimental Design, Materials, Measures, and Procedure

> **Scope of this course build.** This is the **science-learning and comprehension task** from the master's proposal. It includes two science text–diagram learning cycles, a judgment of understanding (JOU), three multiple-choice memory items, three multiple-choice inference items, and two open-ended troubleshooting items per experimental topic. It **excludes** hail practice, the blood circulation and compound pulley experimental topics, informed consent/SONA administration, prior-knowledge tests, paper drawing tests, spatial-ability tests, attention-control tasks, and the final demographic/strategy questionnaire. Those components remain part of the larger proposed study, but not this Assignment 7 build. No collected research-participant data will be placed in the repository.
>
> **Course-build decisions.** The revised course build uses **3 memory, 3 inference, and 2 troubleshooting** items per experimental topic. Balanced seeded assignment, fixed item and option order, one 500-ms fixation before each question, button-based response submission, and mandatory responses are implementation decisions for this build, not commitments for the full thesis study. There is no practice phase. The peer-review decisions in Section 4 are accepted for this course build.

## 1. Methods section

### Design and participants (M1)

The proposed study uses a **3 (Diagram Condition: arrows, connecting lines without arrowheads, or neither) × 2 (Instruction Condition: general study or general study plus mental tracing)** between-subjects design. Participants are assigned to one of the six combinations and remain in that combination for the two experimental topics. The larger study plans **210 participants**, approximately **35 in each condition**. For a reproducible course implementation, an assignment manifest for participant numbers **1–210** will be generated with the fixed seed **20261113** and a shuffled set of all six conditions within each successive block of six participant numbers. The task will be piloted with synthetic participant numbers; the assignment manifest is not participant data.

### Materials and experimental topics (M2)

Participants will study **two** short expository science passages paired with **one static diagram per passage**. The topic order in this build is fixed: **(1) groundwater infiltration and flow, (2) magma movement toward the surface (volcano)**. The draft proposal anticipates approximately **225–300 words per passage**, near a ninth-grade reading level; these are material-preparation targets, not automatically verified properties of the experimental program. Each topic has three diagram files with identical scientific components, essential labels, and layout. Only the supplemental motion annotation differs: arrowheads and lines, those same lines without arrowheads, or neither. Every participant sees the version dictated by their assigned diagram condition for both topics.

### Instructions (M3)

All participants receive the common instruction: **“Read the following science passage and study its diagram carefully. Try to understand the important components of the system, the information in the passage, and how the parts are related. You will answer questions about the topic after studying.”** Participants in the mental-tracing condition additionally receive: **“As you read the passage and examine the diagram, mentally follow the process through the system. Identify where the process begins, think about the direction in which materials, components, or effects move, follow what happens next, and continue through the sequence of connected events. Try to follow the process in your mind from beginning to end.”** The common paragraph and, for the tracing group only, the additional paragraph appear on one screen, once before the groundwater topic, in that order. The assigned instruction applies to both experimental topics; the instructions are not repeated. No overt explanation is required during study. Selecting Continue on the instruction screen leads directly to the groundwater study screen; there is no practice phase.

### One experimental learning cycle (M4)

For each topic, the assigned passage and diagram appear simultaneously. Study is **self-paced**: the display stays visible until the participant selects **Continue**, and actual study duration is recorded. Continue is active from the first displayed frame, with no minimum or maximum study time. Immediately afterward, with the materials no longer visible, the participant provides one JOU in response to **“Based on what you just learned, how well do you understand [topic]?”**, using **1 = Not at all, 2 = Slightly, 3 = Moderately, 4 = Well, 5 = Very well**. Participants then answer, in separate screens, **three multiple-choice memory questions, three multiple-choice inference questions, and two open-ended troubleshooting questions**. Memory and inference each have four labeled options (A–D) and one keyed answer. Across the 12 experimental multiple-choice items, each correct-option letter occurs exactly three times; the option order is fixed for all participants. Troubleshooting responses are typed and later scored with a separate rubric rather than automatically marked correct or incorrect. After a topic's questions, the task proceeds to the next topic; the study materials cannot be revisited. *(Implementation decisions: item order within each type is fixed by a committed item manifest; every question requires a submitted answer to continue; no accuracy feedback appears.)*

### Question presentation and response timing (M5)

A fixation cross appears before **each** experimental comprehension question. Its planned duration is **0.500 seconds**, implemented as `round(0.500 × refresh_rate_hz)` whole screen frames (**30 frames at 60 Hz**), followed immediately by the question on the next scheduled display refresh. JOU screens and study screens have **no fixation** and no fixed-duration limit. Multiple-choice answers are selected on screen and submitted using **Submit**; open-ended troubleshooting responses are typed and submitted using **Submit**. A blank or unselected answer cannot be submitted. For JOU and multiple-choice items, participants may change their selected option any number of times before Submit; the final selected option is recorded. Submit is accepted on a new left mouse-button press over the enabled button, not on release or Enter. The timestamp is sampled when the software detects that press. Reaction time for JOU and comprehension questions is measured in **seconds** from the screen flip displaying that screen to the participant's valid Submit action. This is *submission time*, not time to first selection or first character. No response deadline is imposed. *(The fixation and response-control details are implementation decisions for the course build.)*

### Recorded measures and timing (M6)

The program saves **one event row** for each passage study screen, JOU screen, and experimental question. Each experimental topic produces **10 rows** (one study, one JOU, three memory, three inference, two troubleshooting); a complete course run therefore produces **20 event rows**. Instructions and the end screen are not logged as task events. Each row identifies the participant's condition, phase, topic, event type, stimulus or item identity, and screen-flip onset time. Study rows also record passage/diagram file names, the screen-flip offset time, and study duration. JOU and question rows record submitted responses and response timestamps; memory/inference rows also record the answer key and accuracy (1 correct, 0 incorrect). Troubleshooting scores and paper drawing scores are **not** generated by this program. Timing uses one PsychoPy monotonic clock for screen-flip timestamps and responses. For each comprehension question, a frame-interval log covers the **fixation-to-question-onset transition** and counts intervals exceeding **1.5 × the nominal frame period**. These timestamps index software-observed display flips and do **not** independently verify physical pixel onset.

## 2. Numbered, checkable properties

A property's **verification route** is either **CHECKER** (script acting on the committed manifest/output), **PILOT** (watch and test the running experiment), or **BUILD** (read the plain-text experiment script). A check that cannot distinguish correct from incorrect files must be reported as **PILOT** or **UNDETERMINED**, not PASS.

### D — Design properties

**D1 — Factorial conditions.** The allowed diagram conditions are exactly `arrows`, `lines`, and `none`; the allowed instruction conditions are exactly `general` and `tracing`. Their Cartesian product contains exactly **six** valid combinations. **Verification:** CHECKER on `trial_lists/assignments.csv`.

**D2 — Participant assignment.** `trial_lists/assignments.csv` contains exactly one entry for each integer participant ID **1–210**, assigning **35 IDs to each of the six combinations**. In each successive block of six IDs, each combination occurs exactly once, with order generated by the committed script `generate_assignments.py` using Python `random.Random(20261113)` and the starting list in this exact order: (`arrows`, `general`), (`arrows`, `tracing`), (`lines`, `general`), (`lines`, `tracing`), (`none`, `general`), (`none`, `tracing`). Initialize one random generator before the first block; for each of the 35 blocks in ascending order, shuffle a fresh copy of the starting list with that same generator, without reseeding. The blocks must not all have identical order. Each participant's conditions remain unchanged throughout that participant's event file. **Verification:** CHECKER on the assignment manifest, reproducibility check against the generator, and CHECKER on event files. **Implementation decision:** blocked, seeded randomization with seed `20261113`; record that seed in `build_log.md`.

**D3 — Two topics and their order.** The experimental sequence is exactly `groundwater`, `magma`, each appearing once in that order. **Verification:** CHECKER on `trial_lists/topics.csv` and output event order.

**D4 — Diagram version matching.** For each of the two topics, `arrows`, `lines`, and `none` versions use the same base diagram and essential labels. `lines` has exactly the same supplemental line segments as `arrows` without arrowheads; `none` has neither supplemental segments nor arrowheads. All study screens use the file matching the assigned condition. **Verification:** BUILD review and PILOT visual inspection of all six experimental images; CHECKER can verify file identities, but not visual equivalence by filenames alone.

**D5 — Experimental-only scope.** Topic and item manifests contain only `groundwater` and `magma`; no practice materials or items are scheduled. Every logged task event has phase `experimental`. **Verification:** CHECKER on manifests/output and PILOT.

**D6 — Items per experimental topic.** For each experimental topic the item manifest contains exactly **3 distinct memory items, 3 distinct inference items, and 2 distinct troubleshooting items**, with no item repeated within the session. The order is study → JOU → three memory → three inference → two troubleshooting; item order within each type is by ascending `item_order`. **Verification:** CHECKER on `trial_lists/items.csv` and the event log. **Implementation decision:** exact counts and fixed within-type order.

**D7 — Item validity.** Each memory/inference item has exactly four labeled choices `A`–`D` and one correct option from that set; each troubleshooting item has an open-text prompt and no multiple-choice answer key. IDs are unique across both topics. The 12 experimental multiple-choice keys contain exactly three of each letter A–D. Options are displayed in the manifest order for every participant; they are never shuffled. **Verification:** CHECKER on `trial_lists/items.csv`; scientific validity additionally requires investigator review (PILOT/BUILD cannot establish scientific correctness).

**D8 — Passage-development targets.** Each of the two experimental passages contains **225–300 words** (counted by a committed word-count script over the finalized plain-text passage) and targets approximately **ninth-grade readability**. The checker can PASS/FAIL the word-count range; an independent readability calculation plus investigator review will be documented separately, since grade-level suitability cannot be established from event logs. **Verification:** CHECKER on passage text for word counts; material review and PILOT for reading-level suitability. **Implementation decision:** treating the proposal’s approximate length target as a course-build material constraint; revise if the final passages are intentionally longer or shorter.

### Q — Presentation properties

**Q1 — Overall order.** The session presents the appropriate instructions and then the two experimental learning cycles in D3 order, followed by an end screen. The larger study's prior-knowledge, drawing, and individual-difference tasks are absent. **Verification:** PILOT and CHECKER for the logged task-event order.

**Q2 — Condition-specific instructions.** Both groups see the common wording quoted in M3. The `tracing` group also sees the full additional wording in M3; the `general` group never sees it. The prompts do not mention whether arrows are present. The instructions appear once on one screen before the groundwater topic, with the common paragraph first and the additional tracing paragraph below it only for tracing participants. The assigned instruction applies to both experimental topics; no repeated instructions. The participant advances by selecting Continue. **Verification:** BUILD review and PILOT once in each instruction condition; instructions text is not inferable from event data alone.

**Q3 — Start of experimental task.** Selecting Continue on the instruction screen leads directly to the groundwater study screen, with no intervening practice or feedback screen. **Verification:** PILOT and BUILD; CHECKER for first logged event and absence of practice events.

**Q4 — Study screen and advancement.** Each experimental study screen displays exactly one passage and its condition-matched diagram at the same time. They remain visible until Continue is selected; Continue is active from the first displayed frame; there is no minimum or maximum study time and no timer automatically removes them, and neither can be revisited after Continue. **Verification:** BUILD and PILOT; CHECKER can compare nonfixed durations and linked file names but cannot prove the pixels remained visible.

**Q5 — JOU.** Each topic's JOU follows that topic's study screen immediately, before any test item, using the exact wording and 1–5 anchors in M4. One integer response is required; the selected response may be changed before Submit. **Verification:** CHECKER for order and allowed responses; PILOT for exact wording and anchors.

**Q6 — Item type sequence.** For each topic, memory questions precede inference questions, which precede troubleshooting questions; each item appears on its own screen, with no return to study materials and no display of answer feedback. **Verification:** CHECKER on event order; PILOT for navigation and feedback absence.

**Q7 — Fixation and whole-frame duration.** Before each of the **16 experimental comprehension questions**, display a fixation cross for `round(0.500 × refresh_rate_hz)` whole frames (30 at 60 Hz). Record requested and observed frame counts separately. Study and JOU screens have no fixation. **Verification:** CHECKER on fixation onset/question onset/frame count, PILOT for the displayed cross, and timing audit. **Implementation decision:** fixation screen.

**Q8 — Multiple-choice responses.** Each memory and inference question shows A–D choices. The participant selects one option at a time, may change it without limit before Submit, and submits the final selection; Submit is disabled until an option is selected. The displayed order is the manifest order, without shuffling. The display does not terminate when an option is merely selected. There is no timeout. **Verification:** BUILD and PILOT; CHECKER on submitted response codes.

**Q9 — Open-ended troubleshooting responses.** Troubleshooting shows a free-text entry field and Submit; whitespace-only answers cannot be submitted; no automatic correctness feedback or machine-generated score is shown. **Verification:** BUILD and PILOT using empty, whitespace-only, and valid responses; CHECKER on response nonemptiness for completed files.

**Q10 — Response-time origin.** A JOU, memory, inference, or troubleshooting response time runs from the **screen flip that first shows the corresponding prompt** to the **valid Submit action** on the same monotonic clock. Submit means a newly detected left mouse-button down event while the pointer is over the enabled Submit button; release and Enter do not submit. The timestamp measures software detection, not independently measured physical button actuation. No earlier fixation or button-selection time is included. **Verification:** CHECKER on timestamps and computed RT; BUILD/PILOT for actual event-handling semantics.

**Q11 — Self-paced screens.** Study, JOU, memory, inference, and troubleshooting screens have no automatically enforced response deadline; completed runs include exactly one submitted response on all JOU and question screens. **Verification:** BUILD/PILOT for deadline behavior; CHECKER for missing responses.

### O — Output properties and data dictionary

The primary output is `data/P###_events.csv`, containing **one row per logged task event** in presentation order. Empty below means a true missing cell, **not** the literal string `None`, `0`, or `NA`. Fields not applicable to an event must be empty. Every O property is checked by `check_spec.py` against the event file unless a limit is stated. Source fields are the participant dialog, committed manifests, PsychoPy state, screen-flip callbacks, and response handlers—not assumptions from a post hoc analysis.

| Property / column | Rows with values | Allowed values / units and provenance | Verification |
|---|---|---|---|
| **O1 `participant_id`** | All 20 | Integer 1–210, from startup dialog | CHECKER vs assignment manifest |
| **O2 `diagram_condition`** | All 20 | `arrows`, `lines`, `none`; assigned in manifest | CHECKER vs D2 |
| **O3 `instruction_condition`** | All 20 | `general`, `tracing`; assigned in manifest | CHECKER vs D2 |
| **O4 `phase`** | All 20 | `experimental` only, from trial scheduler | CHECKER |
| **O5 `topic`** | All 20 | `groundwater`, `magma` | CHECKER vs D3/D5 |
| **O6 `event_id`** | All 20 | Consecutive integers 1–20 in display order, from scheduler | CHECKER uniqueness/order |
| **O7 `event_type`** | All 20 | `study`, `jou`, `memory`, `inference`, `troubleshooting` | CHECKER vs D5/D6 |
| **O8 `item_id`** | Question rows only | Unique ID from `items.csv`; empty on study/JOU | CHECKER |
| **O9 `passage_file`** | Study rows only | Relative path to existing passage file from `topics.csv` | CHECKER existence/matching |
| **O10 `diagram_file`** | Study rows only | Relative path to existing condition-matched diagram | CHECKER; PILOT for image actually displayed |
| **O11 `response`** | JOU/question rows only | JOU: integer text `1`–`5`; MC: `A`–`D`; troubleshooting: nonblank UTF-8 text; study empty | CHECKER; raw submitted value |
| **O12 `correct_option`** | Memory/inference rows only | `A`–`D`, copied from the committed item key; otherwise empty | CHECKER |
| **O13 `accuracy`** | Memory/inference rows only | `1` if response equals key, `0` if not; empty on study/JOU/troubleshooting. In incomplete runs, unsubmitted items have no completed response row and are not coded incorrect | CHECKER independently recomputes |
| **O14 `event_onset_s`** | All 20 | Nonnegative seconds on global clock, captured at the screen flip showing the study/JOU/question screen | CHECKER monotonicity; BUILD for `callOnFlip` behavior |
| **O15 `event_offset_s`** | Study rows only | Seconds of the display flip removing the passage/diagram; empty otherwise | CHECKER for offset > onset |
| **O16 `response_timestamp_s`** | JOU/question rows only | Seconds on the same global clock, sampled on valid Submit; empty for study | CHECKER; BUILD for clock origin |
| **O17 `rt_s`** | JOU/question rows only | Seconds, `response_timestamp_s - event_onset_s`, nonnegative; empty for study | CHECKER with numeric tolerance of 0.005 s |
| **O18 `study_duration_s`** | Study rows only | Seconds, `event_offset_s - event_onset_s`; empty otherwise | CHECKER with numeric tolerance of 0.005 s |
| **O19 `fixation_onset_s`** | Comprehension-question rows only | Seconds of first fixation flip; empty for study/JOU | CHECKER vs event onset |
| **O20 `fixation_frames_expected`** | Comprehension-question rows only | Integer `round(0.500 × refresh_rate_hz)`, from timing configuration | CHECKER |
| **O21 `fixation_frames_actual`** | Comprehension-question rows only | Integer number of executed flip intervals from fixation onset to question onset, measured with a flip counter (not independently measured physical refreshes) | CHECKER vs O20; timing audit |
| **O22 `refresh_rate_hz`** | All 20 | Positive measured/selected display rate (Hz), one consistent value per run | CHECKER; PILOT for measured display stability |
| **O23 `dropped_frames`** | Comprehension-question rows only | Nonnegative integer counted from logged intervals in that question's monitored window; empty on study/JOU | CHECKER vs frame log |

The secondary output is `data/P###_frames.csv`, recorded **only for the 16 fixation-to-question-onset monitoring windows**. Each monitored window contains an initial flip timestamp row (no interval), then one row per subsequent flip through question onset. The interval count equals the number of executed flip intervals; a late interval does not imply that all physical refreshes were independently counted. Its columns also have explicit properties:

| Property / column | Rows with values | Allowed values / units and provenance | Verification |
|---|---|---|---|
| **O24 `event_id`** | Every frame-log row | Integer linking to an event of type memory/inference/troubleshooting; from current task-event ID | CHECKER against events file |
| **O25 `frame_index`** | Every frame-log row | Nonnegative consecutive integer starting at zero within event, from monitored frame counter | CHECKER |
| **O26 `flip_timestamp_s`** | Every frame-log row | Seconds on same global clock, from the frame-flip callback | CHECKER monotonicity |
| **O27 `interval_s`** | Every frame-log row after initial timestamp | Positive seconds between consecutive monitored flips; initial row must be empty | CHECKER on timestamp differences |

**Note on program-generated columns:** This export intentionally relies on the custom fields above. If the final PsychoPy output contains additional `.started`, `.stopped`, or key-response columns that any checker uses, add **one O property for each such relied-upon column through the required specification revision process**. Unused automatic columns do not silently substitute for O14–O27.

### I — Instrumentation and timing properties

**I1 — Same-clock onset and response timestamps.** `event_onset_s`, `event_offset_s`, and `fixation_onset_s` are sampled on software-observed display-flip callbacks; `response_timestamp_s` is taken from the same monotonic clock. It must be possible to calculate O17 and O18 from those fields without mixing keyboard-clock and experiment-clock origins. **Verification:** BUILD inspection of clock/callback code and CHECKER for numerical consistency; **physical display onset remains UNDETERMINED without external hardware**.

**I2 — Frame-interval audit and dropped-frame reconciliation.** For each question, frame recording begins with the fixation's first flip and ends with the first flip displaying the question (the explicitly timing-critical window). Intervals are written to `P###_frames.csv`. At rate `refresh_rate_hz`, an interval is flagged if `interval_s > 1.5 / refresh_rate_hz`; the count for each event must equal its O23 `dropped_frames`, and the sum of O23 over all question events must equal the log-wide flagged-interval count. **Verification:** CHECKER directly recounts frame-log intervals, including a purpose-made faulty file.

**I3 — Timing limits.** The nominal 500-ms fixation is verified at the *software flip/frame-count* level; the true light-emission onset of the diagram, text, and question screens cannot be established from software records alone. Study and response durations are participant-controlled, so they have no prescribed millisecond target. **Verification:** timing-audit report classifies every timing claim as verified from software timestamps, bounded but not verified, or out of reach without hardware; no unsupported physical-onset PASS verdict.

## 3. Traceability

**Reading this table:** `M1`–`M6` identify the Methods subsections above. **ID** means an implementation or output-audit decision introduced for this course build that the proposal itself did not require. Every numbered property appears below, and all numerical or procedural commitments in the Methods section have an associated verification property.

| Methods claim / source of requirement | Corresponding properties |
|---|---|
| **M1:** 3 diagram levels × 2 instruction levels; six between-subjects conditions; condition persists across topics | D1, D2, O1–O3 |
| **M1:** N = 210, 35 per cell; seeded, balanced assignment in six-person blocks **(ID for assignment algorithm)** | D2, O1–O3 |
| **M2:** two scientific topics in groundwater → magma order | D3, D6, O4–O8 |
| **M2:** static passage + three versions of each diagram; shared labels/layout; differing supplemental lines/arrowheads | D4, Q4, O9, O10 |
| **M2:** 225–300-word passages and approximately ninth-grade reading level are material-development targets; reading level is not verified by the event log | D8; **passage-text word-count checker and separate readability review** |
| **M3:** exact common and tracing instructions, one screen once before the groundwater topic, assigned instruction applies throughout, no overt explanation, no arrow-reference in instructions | Q2; PILOT/BUILD |
| **M3:** instructions lead directly to groundwater; no practice events **(ID)** | D5, Q1, Q3, O4–O10 |
| **M4:** two topic cycles; same simultaneous diagram and passage until Continue; no revisit; no minimum or maximum; self-paced study duration | D3, Q1, Q4, Q11, O9–O10, O14–O15, O18 |
| **M4:** immediate JOU 1–5 with five verbal labels, before questions | Q5, O7, O11, O16–O17 |
| **M4:** 3 memory + 3 inference + 2 open-ended troubleshooting per topic **(exact counts ID)**, A–D options and answer key | D6, D7, Q6, Q8, Q9, O7–O8, O11–O13 |
| **M4:** fixed item and option order, balanced keys, answer changes before Submit, required answers, no feedback, no auto-scoring of troubleshooting **(ID)** | D6, Q6, Q8, Q9, Q11, O11–O13 |
| **M5:** 500-ms fixation, whole frames (30 at 60 Hz), 16 questions **(ID)** | Q7, O19–O22, I2, I3 |
| **M5:** screen-based answer selection, left-button-down Submit (no Enter), no deadline; RT measures onset to software detection of Submit **(ID for controls)** | Q8–Q11, O11, O14, O16–O17, I1 |
| **M6:** 2 × 10 experimental rows = 20 event rows, identifiers, conditions, event types | D2, D5, D6, O1–O8 |
| **M6:** study files, event onset/offset and study duration | D4, Q4, O9–O10, O14–O15, O18, I1 |
| **M6:** keyed binary MC accuracy; no machine-scored troubleshooting | D7, Q9, O11–O13 |
| **M6:** same-clock flip/response timing, 1.5-frame threshold, frame log, hardware limitation | Q7, Q10, O14–O27, I1–I3 |
| **Explicit scope:** omit hail practice, circulation and pulley topics, consent/SONA, prior knowledge, drawing, individual-difference tasks, demographics | Q1; scope note; **ID** for this course implementation |

## 4. Revision log

**Status:** Revised after peer review, December 3, 2026; investigator approved the prior revision and requested removal of hail practice and use of PsychoPy Coder. The original specification remains unchanged in the supplied copy. The actual repository history and `spec-v1` tag have not been inspected; commit this revision using `spec-change:` after preserving the original specification. No Assignment 7 experiment or research-participant data were reported to exist at the time of this revision. The investigator subsequently requested two troubleshooting items per topic instead of three. No run data are known to be affected. The acceptance decisions below reflect the investigator’s approval; Git tag and commit status still need local verification.

| Source | Change and rationale | Affected properties | Existing data affected? |
|---|---|---|---|
| Investigator request, Dec 3 | Reduce the course build to groundwater and magma, with three items of each question type per topic. This preserves the factorial design while reducing materials and verification workload. The initial two-topic revision retained hail practice, giving 18 experimental questions, 22 total questions, and 27 event rows; the subsequent scope revision below supersedes those totals. | M1–M6, D3–D8, Q1–Q7, O1–O27 where counts or topics apply, traceability | None known |
| Peer review 1 | Accept: one screen once before the first study topic; common paragraph followed by tracing paragraph in tracing group only. Assigned instruction applies to both topics. With practice removed, the instructions lead directly to groundwater. Prevent unequal repetition of instructions. | M3, Q2 | None known |
| Peer review 2 | Accept: Submit is a newly detected left mouse-button press on enabled Submit; Enter and release do not submit. Clarify software detection rather than hardware actuation. | M5, Q10, O16, I1 | None known |
| Peer review 3 | Accept: allow unlimited selection changes before submission and record the final choice; also apply to JOU. No change-count column is needed for the planned analysis. | M5, Q5, Q8, O11 | None known |
| Peer review 4 | Accept no minimum study time; Continue is active from the first displayed frame and there is no maximum. | M4, Q4, Q11, O18 | None known |
| Peer review 5 | Accept: specify exact initial condition order and one seeded RNG used across all 35 blocks, with fresh copies and no reseeding. Check reproducibility and that blocks are not all identical. | D2 | None known |
| Peer review 6 | Accept with adjusted count: three keys per letter across 12 experimental multiple-choice questions, not eight across 32. Fix option order for all participants. | M4, D7, Q8 | None known |
| Implementation decision, investigator approved | Use PsychoPy Coder with a plain-text Python script instead of Builder-specific source. This meets the assignment software requirement and simplifies the custom screens and CSV exports. Clarify frame log indexing and distinguish executed flip intervals from physical refreshes. | Software, O21, O25–O27, I2–I3 | None known |
| Investigator request, subsequent scope revision | Remove hail practice entirely to simplify the course build; retain both experimental topics, all six conditions and all six accepted peer-review decisions. Instructions now lead directly to groundwater. Totals at that revision: 18 questions, 2 JOU responses, 2 study rows, 22 event rows and 18 timing windows. Retain D5 and Q3 as explicit no-practice properties to preserve property identifiers and traceability. | Scope, M3–M6, D5, D7, Q1–Q3, Q7, O1–O7, O10, O14, O22, O24–O27, traceability | None known |
| Investigator request, latest scope revision | Reduce open-ended troubleshooting items from three to two per topic while retaining three memory and three inference items per topic. This reduces workload without altering the factorial design or multiple-choice key balance. Final totals: 6 memory, 6 inference, 4 troubleshooting, 2 JOU, 2 study rows, 20 event rows, and 16 fixation windows. | Scope, M4, M6, D6, Q7, O1–O7, O14, O22, frame-log description, traceability | None known |
