"""Generate the concise report from actual current and superseded test files.
Never treats synthetic fixtures or fault files as observed timing evidence.
"""
from pathlib import Path
from collections import defaultdict
from statistics import median
import subprocess, re
from check_spec import ROOT, manifests, events, load

def fmt(x): return f'{x:.3f}'
def aggregate(rows):
    return '; '.join(f'{v}: {d}' for _,v,d in rows)
def readability(path):
    # Transparent approximate Flesch-Kincaid calculation; heuristic syllable count.
    text=path.read_text(encoding='utf-8'); words=re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?",text); sentences=max(1,len(re.findall(r'[.!?]+(?=\s|$)',text)))
    def syllables(w):
        w=w.lower(); n=len(re.findall(r'[aeiouy]+',w)); return max(1,n-int(w.endswith('e') and not w.endswith('le') and n>1))
    return .39*len(words)/sentences+11.8*sum(map(syllables,words))/len(words)-15.59

def main():
    runs=sorted((ROOT/'data').rglob('P*_events.csv')); mr=manifests(); results={'Manifests':mr.rows}; timing=[]; coverage=[]; missing=[]
    for ep in runs:
        fp=ep.with_name(ep.name.replace('_events.csv','_frames.csv')); label=str(ep.relative_to(ROOT/'data')).replace('\\','/')
        if not fp.exists(): missing.append(label+' missing frame file'); continue
        try:
            rr=events(ep,fp); results[label]=rr.rows; e=load(ep); f=load(fp)
        except Exception as exc: missing.append(f'{label}: {exc}'); continue
        if not e: missing.append(label+' empty run'); continue
        meta=ep.with_name(ep.name.replace('_events.csv','_run.txt')); metadata={}
        if meta.exists(): metadata=dict(x.split('=',1) for x in meta.read_text(encoding='utf-8').splitlines() if '=' in x)
        if len(e)==20 and 'superseded' not in ep.parts: coverage.append((e[0]['participant_id'],e[0]['diagram_condition'],e[0]['instruction_condition'],metadata.get('run_label','unspecified')))
        try:
            q=[x for x in e if x['event_type'] in ['memory','inference','troubleshooting']]; hz=float(e[0]['refresh_rate_hz']); ex=[int(x['fixation_frames_expected']) for x in q]; act=[int(x['fixation_frames_actual']) for x in q]; dur=[1000*(float(x['event_onset_s'])-float(x['fixation_onset_s'])) for x in q]; ints=[float(x['interval_s']) for x in f if x['interval_s']]; drops=sum(i>1.5/hz for i in ints)
            from collections import Counter
            timing.append((label,metadata.get('run_label','unspecified'),hz,Counter(ex),Counter(act),len(q),min(dur),median(dur),max(dur),drops,sum(x!=y for x,y in zip(ex,act)),len([x for x in dur if abs(x-500)>1000/hz]),1000*max(ints),metadata.get('measured_refresh_hz','unknown')))
        except Exception as exc: missing.append(f'{label}: timing incomplete ({exc})')
    ids=[f'{prefix}{n}' for prefix,count in [('D',8),('Q',11),('O',27),('I',3)] for n in range(1,count+1)]
    lines=['# Assignment 7 report','','## Part C — verification','',f'Current complete test files: {len(coverage)}; unique conditions: {len({(d,i) for _,d,i,_ in coverage})}/6. Synthetic fixtures excluded.','', '| Property | '+ ' | '.join(results)+' |','|---|'+'---|'*len(results)]
    for p in ids:
        cells=[]
        for rows in results.values():
            match=[(a,v,d) for a,v,d in rows if a==p]; cells.append(aggregate(match) if match else '— (not applicable)')
        if not runs and p[0] in 'QOI': cells[0]='UNDETERMINED: no actual event/frame file yet'
        lines.append('| '+p+' | '+' | '.join(cells)+' |')
    lines+=['','PILOT means the stated screen behavior must be observed. A mismatch to the listed expected behavior is a failure; see `pilot_notes.md` for actual observations (not yet supplied). UNDETERMINED means no sufficient evidence; physical timing requires hardware and scientific validity requires investigator review.','', 'Fault suite: see `faults/README.md` for changes, expected and observed failures.']
    lines+=['','### Material readability','']
    for x in load(ROOT/'trial_lists/topics.csv'):
        path=ROOT/x['passage_file']; lines.append(f'- {x["topic"]}: {len(path.read_text(encoding="utf-8").split())} whitespace-delimited words; approximate Flesch–Kincaid grade {readability(path):.1f} (heuristic syllable count; not proof of suitability).')
    lines+=['','### Runs','']
    for c in coverage: lines.append('- P'+str(c[0]).zfill(3)+': '+', '.join(c[1:]))
    if not coverage: lines.append('No actual runs yet.')
    lines+=['','Naive run and computer details: see `pilot_notes.md`.']
    if missing: lines+=['','Incomplete/missing evidence: '+ '; '.join(missing)]
    try: fixes=subprocess.check_output(['git','log','--format=%h %s','--grep=^fix:'],cwd=ROOT,text=True).strip()
    except Exception: fixes=''
    lines+=['','### Fixes','',fixes or 'No fix commits recorded yet. Do not invent a failure. Document the check or pilot observation for each actual fix in `build_log.md`.','','## Part D — timing audit','','Fixed-duration event: fixation, expected `round(0.5 × refresh_rate_hz)` executed flip intervals; question onset is the final flip. Intervals over 1.5 nominal frames are counted once as late.','', '| Run | Label | Hz | Expected counts (frequency) | Observed counts (frequency) | Windows | Duration ms min/median/max | Late intervals | Count deviations | Duration >1 frame from 500 ms | Max interval ms | Measured Hz |','|---|---|---:|---|---|---:|---|---:|---:|---:|---:|---|']
    for label,mode,hz,ex,act,n,lo,mid,hi,drops,dev,delta,imax,measured in timing:
        counts=lambda c:', '.join(f'{k}: {v}' for k,v in sorted(c.items()))
        lines.append(f'| {label} | {mode} | {hz:g} | {counts(ex)} | {counts(act)} | {n} | {fmt(lo)}/{fmt(mid)}/{fmt(hi)} | {drops} | {dev} | {delta} | {fmt(imax)} | {measured} |')
    if not timing: lines.append('| Pending actual runs | — | — | — | — | — | — | — | — | — | — | — |')
    lines+=['','### Deviations by window','']
    for ep in runs:
        try:
            es=load(ep); fs=load(ep.with_name(ep.name.replace('_events.csv','_frames.csv'))); grouped=defaultdict(list)
            for r in fs:
                if r['interval_s']: grouped[r['event_id']].append(float(r['interval_s']))
            for x in es:
                if not x['fixation_frames_expected']: continue
                hz=float(x['refresh_rate_hz']); dur=float(x['event_onset_s'])-float(x['fixation_onset_s']); late=[v for v in grouped[x['event_id']] if v>1.5/hz]; mismatch=x['fixation_frames_expected']!=x['fixation_frames_actual']
                if late or mismatch or abs(dur-.5)>1/hz: lines.append(f'- {ep.name}, event {x["event_id"]}: {dur*1000:.2f} ms; planned/executed {x["fixation_frames_expected"]}/{x["fixation_frames_actual"]}; {len(late)} late intervals; '+('executed frame count mismatch; ' if mismatch else '')+('software detected late flips; physical cause not established.' if late else 'duration differs from nominal target; examine measured refresh and interval log.'))
        except Exception: continue
    if lines[-1]=='': lines.append('No deviations listed from available actual files; no timing conclusion if no runs.')
    lines+=['','### Three bins','', '| Bin | Timing claims | Evidence / limit |','|---|---|---|','| Verified from software timestamps | Q7, Q10; O14–O21, O23–O27; I1–I2 | Executed flip counts, callback timestamps, study/response durations and detected late intervals can be compared to the CSV logs. Pending until real files exist. |','| Bounded but not verified | Q4, Q5, Q8–Q11; O14–O16, O22 | Self-paced screen transitions and detected mouse press are software events; polling/refresh and selected or measured refresh rate limit precision. Pilot can observe controls, not prove physical timing. |','| Out of reach without hardware | Physical onset of passage, diagram, fixation and question; actual mouse actuation (Q7/Q10, O14–O16, I3) | Photodiode and response hardware required. No sound/video stimuli in task. |','','Idle vs video condition and computer differences: document in `pilot_notes.md`; run labels are not independent proof of browser state.','','No real research-participant data are included.']
    (ROOT/'a7_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8'); print('Wrote a7_report.md')
if __name__=='__main__': main()
