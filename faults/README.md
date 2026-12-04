# Fault files

Source: `tests/SYNTHETIC_events.csv`. Synthetic checker fixture; not collected data. Regenerate from a completed real test run when possible.

Every listed fault is executed by this generator. PASS is never inferred from a synthetic file for an actual run.

| Folder | Deliberate change | Expected FAIL | Observed FAIL |
|---|---|---|---|
| D1_D2 | Invalid assignment condition | D1, D2 | D1, D2 |
| D3 | Reverse topic manifest | D3 | D3 |
| D4 | Missing diagram | D4 | D4 |
| D5_D6 | Add out-of-scope topic | D5, D6 | D5, D6 |
| D7 | Unbalance correct keys | D7 | D7 |
| D8 | Short passage | D8 | D8 |
| O1 | Invalid participant ID | O1, D2 | D2, D4, O1, O10, O2, O3 |
| O2 | Wrong condition | O2 | D2, O2 |
| O3 | Wrong instruction | O3 | D2, O3 |
| O4 | Practice phase | O4, D5, Q3 | D5, O4, Q3 |
| O5 | Wrong first topic | O5, D3, Q1, Q3, Q6 | D3, D4, D6, O10, O5, O9, Q1, Q3, Q5, Q6 |
| O6 | Duplicate ID | O6 | O15, O6, O7 |
| O7 | Wrong event type | O7, D6 | D4, D6, I1, I2, O10, O11, O12, O13, O15, O16, O17, O18, O19, O20, O21, O23, O24, O26, O27, O7, O8, O9, Q1, Q10, Q11, Q3, Q5, Q6, Q7, Q8 |
| O8 | Unknown item | O8 | D6, O12, O13, O8, Q1, Q6 |
| O9 | Missing passage | O9 | O9 |
| O10 | Wrong diagram | O10, D4 | D4, O10 |
| O11 | Invalid JOU | O11, Q5 | O11, Q5 |
| O12 | Wrong key | O12 | O12 |
| O13 | Incorrect score | O13 | O13 |
| O14 | Negative onset | O14 | I1, O14, O18 |
| O15 | Offset before onset | O15, I1 | I1, O15, O18 |
| O16 | Submit before onset | O16, Q10 | I1, O16, O17, Q10 |
| O17 | Wrong RT | O17, Q10, I1 | I1, O17, Q10 |
| O18 | Wrong study duration | O18 | I1, O18 |
| O19 | Fixation after question | O19, Q7 | O19, O26, Q7 |
| O20 | Wrong planned frames | O20, Q7 | O20, O21, Q7 |
| O21 | Wrong observed frames | O21, I2 | I2, O21, Q7 |
| O22 | Invalid refresh | O22 | I2, O22 |
| O23 | Wrong drop count | O23, I2 | I2, O23 |
| Q8 | Invalid MC answer | Q8 | O11, O13, Q8 |
| Q9 | Whitespace response | Q9, Q11 | O11, Q11, Q9 |
| O24 | Corrupt event_id | O24 | I2, O19, O21, O24, O25, O26, O27 |
| O25 | Corrupt frame_index | O25 | O25 |
| O26 | Corrupt flip_timestamp_s | O26 | O19, O26, O27 |
| O27 | Corrupt interval_s | O27 | O27 |

All 46 property IDs with automated PASS have a demonstrated FAIL in this suite.

To check individual faults: `python check_spec.py faults/O17/fault_events.csv`; for manifest CSV use its path; for D8 use `python check_spec.py faults/D8/groundwater.txt --passage-topic groundwater`.
