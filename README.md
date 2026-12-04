# A7 — science text–diagram comprehension

PsychoPy Coder, two topics, six conditions. No Builder file required. Use test IDs only, never real research data.

## Run locally (Windows)

1. Extract the ZIP to a normal folder (including hidden `.git`). Open PsychoPy Standalone → Coder → File → Open `experiment.py` → Run (green Run button). Do not use Pilot mode. Use a full-screen display; Escape aborts and preserves partial files. No extra Python packages beyond PsychoPy's bundled Pillow are required for the experiment.
2. Run ID **1** with nothing else open; choose label `normal`. Select answers and type nonblank responses. Use IDs 1–6 for all six conditions. Use ID **2** with a muted browser video playing; choose `video`. At least one of IDs 3–6 should be completed by a naive tester who has not read the specification. Record actual observations in `pilot_notes.md`.
3. In PowerShell opened in this folder (regular Python is sufficient for checker), after the first run and **before any fixes**:

   ```powershell
   python check_spec.py > first_run_P001.txt
   git add data first_run_P001.txt
   git commit -m "first-run: initial actual Run-mode checker output"
   ```

   On this Windows setup, replace `python` with `& "C:\Program Files\PsychoPy\python.exe"` in PowerShell. Use `python check_spec.py` to see results directly. To check a single run: `python check_spec.py data/P001_events.csv`.
4. If a bug is found, preserve old run files in `data/superseded/` (all three associated files; use unique subfolders), document the failed check/pilot, and commit the correction with `fix:`. Commit `pre-handoff:` before sending an existing experiment file to AI to edit. Rerun affected IDs. Do not invent fixes or timing data.
5. After completing all six runs, regenerate fault files from a passing **actual** run and update the report:

   ```powershell
   python generate_faults.py --events data/P001_events.csv
   python check_spec.py > checker_final.txt
   python make_report.py
   ```

   The initial synthetic fixture is retained under `tests/`; the final fault suite uses edited copies of actual P001. Neither is participant or timing evidence. `faults/README.md` gives each test and observed failure. The report is generated from data files only. Complete `pilot_notes.md` and add concise actual observations and fix details to `build_log.md`; keep the AI-use note last. Review the report and add any manual explanations of actual deviations.
6. Before final submission, verify `git status`, all evidence, and final checker. Add/commit changes, tag `a7-submitted`, and push if a remote is configured. Submit the repository URL and ZIP including `.git` per instructions. Example:

   ```powershell
   git add .
   git commit -m "Complete A7 test runs and report"
   git tag a7-submitted
   git log --oneline --decorate -10
   ```

   Before tagging, include actual run evidence and confirm pilot observations. A remote is not configured in this starter repository; create one locally if Canvas requires URL.

## Reproduce checks from a fresh clone

```powershell
python generate_assignments.py
python check_spec.py
python generate_faults.py --events data/P001_events.csv
python make_report.py
```

If no real run exists yet, use `python generate_faults.py` for synthetic unit tests only. Individual fault example: `python check_spec.py faults/O17/fault_events.csv`. Manifest example: `python check_spec.py faults/D7/items.csv`. Word count fault: `python check_spec.py faults/D8/groundwater.txt --passage-topic groundwater`.

Data CSVs use the approved O1–O27 fields; `P###_run.txt` records operator-selected run label, measured/selected refresh and screen dimensions. Troubleshooting responses are not automatically scored. No real research data. The supplied `spec-v1` is a late preservation tag; no history was backdated.
