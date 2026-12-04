"""Create and verify faults from manifests and a paired complete event/frame file.
Default uses explicitly synthetic checker fixtures, not participant data.
Run again with --events data/P001_events.csv after saving first-run results.
"""
import argparse,csv,copy,shutil
from pathlib import Path
from check_spec import ROOT,load,manifests,events,FIELDS,FRAME_FIELDS

def write(path, rows, fields=None):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0])); w.writeheader(); w.writerows(rows)

def fixture():
    a=load(ROOT/'trial_lists/assignments.csv')[0]; ts=load(ROOT/'trial_lists/topics.csv'); items=load(ROOT/'trial_lists/items.csv'); e=[]; f=[]; t=1.
    for topic in ts:
        for typ,item in [('study',None),('jou',None)]+[(x['event_type'],x) for x in items if x['topic']==topic['topic']]:
            i=len(e)+1; r=dict.fromkeys(FIELDS,''); r.update(a,phase='experimental',topic=topic['topic'],event_type=typ,event_id=str(i),refresh_rate_hz='60')
            if item:
                times=[t+j/60 for j in range(31)]
                for j,x in enumerate(times): f.append(dict(event_id=str(i),frame_index=str(j),flip_timestamp_s=str(x),interval_s='' if j==0 else str(x-times[j-1])))
                r.update(item_id=item['item_id'],fixation_onset_s=str(t),fixation_frames_expected='30',fixation_frames_actual='30',dropped_frames='0'); t=times[-1]
            r['event_onset_s']=str(t)
            if typ=='study':
                r.update(passage_file=topic['passage_file'],diagram_file=topic[a['diagram_condition']],event_offset_s=str(t+2),study_duration_s='2'); t+=2
            else:
                ans='3' if typ=='jou' else item['correct_option'] if typ in ('memory','inference') else 'Synthetic test response.'
                r.update(response=ans,response_timestamp_s=str(t+.6),rt_s='.6')
                if typ in ('memory','inference'): r.update(correct_option=item['correct_option'],accuracy='1')
                t+=1
            e.append(r)
    ep=ROOT/'tests/SYNTHETIC_events.csv'; fp=ROOT/'tests/SYNTHETIC_frames.csv'; write(ep,e,FIELDS); write(fp,f,FRAME_FIELDS); return ep,fp

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--events',type=Path); p.add_argument('--frames',type=Path); args=p.parse_args()
    if args.events: ep=args.events.resolve(); fp=(args.frames or ep.with_name(ep.name.replace('_events.csv','_frames.csv'))).resolve()
    else: ep,fp=fixture()
    baseline=events(ep,fp); assert not baseline.failed(), 'Source file fails checks; use a conforming completed run or synthetic fixture.'
    a=load(ROOT/'trial_lists/assignments.csv'); t=load(ROOT/'trial_lists/topics.csv'); q=load(ROOT/'trial_lists/items.csv'); e=load(ep); f=load(fp)
    out=ROOT/'faults'; lines=['# Fault files','',f'Source: `{ep.relative_to(ROOT) if ep.is_relative_to(ROOT) else ep.name}`. '+('Synthetic checker fixture; not collected data. Regenerate from a completed real test run when possible.' if not args.events else 'Edited copies of a completed test run.'),'','Every listed fault is executed by this generator. PASS is never inferred from a synthetic file for an actual run.','','| Folder | Deliberate change | Expected FAIL | Observed FAIL |','|---|---|---|---|']
    coverage=set()
    def log(name,desc,target,r):
        bad={p for p,v,d in r.rows if v=='FAIL'}; assert set(target)<=bad,(name,target,bad); coverage.update(bad); lines.append(f'| {name} | {desc} | {", ".join(target)} | {", ".join(sorted(bad))} |')
    def mf(name,kind,edit,target,desc):
        dest=out/name; rows=copy.deepcopy({'assignments':a,'topics':t,'items':q}[kind]); edit(rows); path=dest/f'{kind}.csv'; write(path,rows); log(name,desc,target,manifests(**{kind:path}))
    mf('D1_D2','assignments',lambda x:x[0].update(diagram_condition='invalid'),['D1','D2'],'Invalid assignment condition')
    mf('D3','topics',lambda x:x.reverse(),['D3'],'Reverse topic manifest')
    mf('D4','topics',lambda x:x[0].update(arrows='missing.png'),['D4'],'Missing diagram')
    mf('D5_D6','items',lambda x:x[0].update(topic='hail'),['D5','D6'],'Add out-of-scope topic')
    mf('D7','items',lambda x:x[0].update(correct_option='A'),['D7'],'Unbalance correct keys')
    pp=out/'D8'/'groundwater.txt'; pp.parent.mkdir(exist_ok=True); pp.write_text('Too short.',encoding='utf-8'); log('D8','Short passage',['D8'],manifests(passages={'groundwater':pp}))
    def ef(name,idx,col,value,target,desc):
        ee=copy.deepcopy(e); ee[idx][col]=value; folder=out/name; epath=folder/'fault_events.csv'; fpath=folder/'fault_frames.csv'; write(epath,ee,FIELDS); write(fpath,f,FRAME_FIELDS); log(name,desc,target,events(epath,fpath))
    mutations=[
      ('O1',0,'participant_id','999',['O1','D2'],'Invalid participant ID'),('O2',0,'diagram_condition','wrong',['O2'],'Wrong condition'),('O3',0,'instruction_condition','wrong',['O3'],'Wrong instruction'),('O4',0,'phase','practice',['O4','D5','Q3'],'Practice phase'),('O5',0,'topic','magma',['O5','D3','Q1','Q3','Q6'],'Wrong first topic'),('O6',0,'event_id','2',['O6'],'Duplicate ID'),('O7',0,'event_type','memory',['O7','D6'],'Wrong event type'),('O8',2,'item_id','bogus',['O8'],'Unknown item'),('O9',0,'passage_file','missing.txt',['O9'],'Missing passage'),('O10',0,'diagram_file','missing.png',['O10','D4'],'Wrong diagram'),('O11',1,'response','7',['O11','Q5'],'Invalid JOU'),('O12',2,'correct_option','X',['O12'],'Wrong key'),('O13',2,'accuracy','9',['O13'],'Incorrect score'),('O14',0,'event_onset_s','-1',['O14'],'Negative onset'),('O15',0,'event_offset_s','0',['O15','I1'],'Offset before onset'),('O16',1,'response_timestamp_s','0',['O16','Q10'],'Submit before onset'),('O17',1,'rt_s','999',['O17','Q10','I1'],'Wrong RT'),('O18',0,'study_duration_s','999',['O18'],'Wrong study duration'),('O19',2,'fixation_onset_s','999',['O19','Q7'],'Fixation after question'),('O20',2,'fixation_frames_expected','999',['O20','Q7'],'Wrong planned frames'),('O21',2,'fixation_frames_actual','999',['O21','I2'],'Wrong observed frames'),('O22',0,'refresh_rate_hz','0',['O22'],'Invalid refresh'),('O23',2,'dropped_frames','999',['O23','I2'],'Wrong drop count'),('Q8',2,'response','Z',['Q8'],'Invalid MC answer'),('Q9',8,'response','   ',['Q9','Q11'],'Whitespace response')]
    for x in mutations: ef(*x)
    for name,idx,col,value,target in [('O24',0,'event_id','999',['O24']),('O25',0,'frame_index','99',['O25']),('O26',0,'flip_timestamp_s','999',['O26']),('O27',1,'interval_s','-1',['O27'])]:
        ff=copy.deepcopy(f); ff[idx][col]=value; folder=out/name; epath=folder/'fault_events.csv'; fpath=folder/'fault_frames.csv'; write(epath,e,FIELDS); write(fpath,ff,FRAME_FIELDS); log(name,f'Corrupt {col}',target,events(epath,fpath))
    checks={p for rr in [manifests(),baseline] for p,v,d in rr.rows if v=='PASS'}
    assert checks<=coverage,checks-coverage
    lines.extend(['',f'All {len(checks)} property IDs with automated PASS have a demonstrated FAIL in this suite.','', 'To check individual faults: `python check_spec.py faults/O17/fault_events.csv`; for manifest CSV use its path; for D8 use `python check_spec.py faults/D8/groundwater.txt --passage-topic groundwater`.'])
    (out/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8'); print(f'{len(checks)} automated properties covered by {len(lines)-9} fault entries (see README for exact list).')
if __name__=='__main__': main()
