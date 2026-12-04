# Pilot and timing notes

- Computer: my personal Windows computer; P001 display 1920 × 1080, selected 60 Hz. 
- Baseline: P001, normal condition, confirmed by me.
- Load condition: P002, muted YouTube video playing, confirmed by me.
- P001–P006 were completed by the me. P007 was completed by a different person who had not read the specification (I confirmed). The tester found the term lava confusing and suggested more explanation in the passage.

| Check | Expected (contrary behavior would fail) | Observation / limitation |
|---|---|---|
| D4 | All six images display correctly; matching base layout and intended cues | I confirmed all passages and diagrams displayed correctly and approved diagram mappings; exact visual equivalence not separately established. |
| D7, D8 | Scientific accuracy and suitable reading level | I supplied and approved materials for course build; formal readability suitability remains unverified. P007 identified confusion about lava; clarify its distinction from magma before research data collection. |
| Q1–Q3 | Instructions once, correct condition-specific wording; direct transition, no practice | Six runs completed; exact wording, frequency and transition not separately confirmed by me. |
| Q4 | Passage and diagram visible together; immediately active Continue, no revisit or deadline | Passage and diagram display confirmed correct. |
| Q5 | JOU prompt and anchors correct; answer can change | Answer changes confirmed generally; exact prompt/anchors and JOU-specific changes not separately tested. |
| Q6–Q7 | One item per screen; fixation only before questions; no feedback/revisit | No other problems reported; these visual details not separately confirmed. |
| Q8 | Fixed options, changeable choice, unselected Submit blocked | Answer changes confirmed; fixed display order and disabled Submit not separately tested. |
| Q9 | Text entry and submission work; blank/whitespace blocked; no score | Text entry and submission confirmed; blank/whitespace rejection not separately tested. |
| Q10–Q11 | Left-down Submit only; Enter does not submit; no carried-over click or deadline | No other problems reported; these specific controls not separately tested. |

No experiment-property failure was observed in the actual logs. Deliberate faults verified detection. Initial checker tests missed a Windows encoding bug, found during local checker execution and fixed in `dc14920`. Six late intervals were recorded across P001–P007 (none in P007). The checker did not detect P007’s confusion about lava because it tests file structure and timing, not reader understanding. The passage was retained unchanged for this course build so all seven runs used the same material.
