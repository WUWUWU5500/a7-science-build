"""Check manifests, event logs and paired frame logs. No PsychoPy dependency."""
import argparse, csv, math, collections, re, sys
from pathlib import Path
from generate_assignments import generate, CONDITIONS
ROOT=Path(__file__).resolve().parent
TYPES=['study','jou']+['memory']*3+['inference']*3+['troubleshooting']*2
TOPICS=['groundwater','magma']; MC={'memory','inference'}; QUESTIONS=MC|{'troubleshooting'}
FIELDS='participant_id diagram_condition instruction_condition phase topic event_id event_type item_id passage_file diagram_file response correct_option accuracy event_onset_s event_offset_s response_timestamp_s rt_s study_duration_s fixation_onset_s fixation_frames_expected fixation_frames_actual refresh_rate_hz dropped_frames'.split()
FRAME_FIELDS='event_id frame_index flip_timestamp_s interval_s'.split()

def load(path):
    with Path(path).open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def num(x):
    v=float(x); assert math.isfinite(v); return v
def integer(x):
    assert re.fullmatch(r'\d+',str(x)); return int(x)
def near(a,b,tol=.005): return abs(num(a)-num(b))<=tol
def cond(r): return r['diagram_condition'],r['instruction_condition']
def strictly(xs): return all(b>a for a,b in zip(xs,xs[1:]))
class Results:
    def __init__(self): self.rows=[]
    def test(self,p,label,fn):
        try: ok=bool(fn()); detail=label
        except Exception as e: ok=False; detail=f'{label}: {type(e).__name__}: {e}'
        self.rows.append((p,'PASS' if ok else 'FAIL',detail))
    def note(self,p,verdict,label): self.rows.append((p,verdict,label))
    def print(self):
        for p,v,d in self.rows: print(f'{v:12} {p:4} {d}')
    def failed(self): return any(v=='FAIL' for _,v,_ in self.rows)

def manifests(base=ROOT,assignments=None,topics=None,items=None,passages=None):
    r=Results(); base=Path(base)
    a=load(assignments or base/'trial_lists/assignments.csv'); t=load(topics or base/'trial_lists/topics.csv'); q=load(items or base/'trial_lists/items.csv')
    r.test('D1','exact condition combinations',lambda:set(map(cond,a))==set(CONDITIONS))
    r.test('D2','210 sequential IDs, blocks, balance and reproducible RNG',lambda:a==generate() and len({tuple(map(cond,a[i:i+6])) for i in range(0,210,6)})>1)
    r.test('D3','topic sequence',lambda:[(x['topic'],x['topic_order']) for x in t]==list(zip(TOPICS,['1','2'])))
    r.test('D4','six distinct existing diagram paths',lambda:len({x[d] for x in t for d in ['arrows','lines','none']})==6 and all((base/x[d]).is_file() for x in t for d in ['arrows','lines','none']))
    r.note('D4','PILOT','inspect six images: equivalent labels/base and supplemental cues')
    r.test('D5','experimental-only manifest scope',lambda:set(x['topic'] for x in t)==set(x['topic'] for x in q)==set(TOPICS))
    def counts():
        return len(q)==16 and len({x['item_id'] for x in q})==16 and [(x['topic'],x['event_type'],integer(x['item_order'])) for x in q]==[(t,k,i) for t in TOPICS for k,n in [('memory',3),('inference',3),('troubleshooting',2)] for i in range(1,n+1)]
    r.test('D6','item counts, uniqueness and order',counts)
    r.test('D7','prompt/options/key validity and balanced keys',lambda:len({x['item_id'] for x in q})==16 and all(x['prompt'].strip() and ((x['correct_option'] in 'ABCD' and len(x['correct_option'])==1 and all(x[c].strip() for c in 'ABCD') and len({x[c] for c in 'ABCD'})==4) if x['event_type'] in MC else x['event_type']=='troubleshooting' and not any(x[c] for c in ['A','B','C','D','correct_option'])) for x in q) and collections.Counter(x['correct_option'] for x in q if x['event_type'] in MC)==dict(A=3,B=3,C=3,D=3))
    r.note('D7','UNDETERMINED','scientific correctness requires investigator review; option display order requires pilot')
    r.test('D8','225-300 words for each passage',lambda:all(225<=len((Path(passages[x['topic']]) if passages and x['topic'] in passages else base/x['passage_file']).read_text(encoding='utf-8').split())<=300 for x in t))
    r.note('D8','UNDETERMINED','readability estimate and investigator review separate from word counts')
    return r

def events(ep,fp,base=ROOT):
    r=Results(); base=Path(base); e=load(ep); f=load(fp)
    a={x['participant_id']:x for x in load(base/'trial_lists/assignments.csv')}; t={x['topic']:x for x in load(base/'trial_lists/topics.csv')}; q={x['item_id']:x for x in load(base/'trial_lists/items.csv')}
    expected=[(topic,k, iid) for topic in TOPICS for k,iid in [('study',''),('jou','')]+[(x['event_type'],x['item_id']) for x in q.values() if x['topic']==topic]]
    groups=collections.defaultdict(list)
    for x in f: groups[x.get('event_id')].append(x)
    def on(k): return [x for x in e if x['event_type'] in k]
    question=lambda: on(QUESTIONS)
    def per(col, kinds, fn):
        return len(e)==20 and all(col in x and (fn(x) if x['event_type'] in kinds else x[col]=='') for x in e)
    allk=set(TYPES); responses=allk-{'study'}
    def seq(): return [(x['topic'],x['event_type'],x['item_id']) for x in e]==expected
    def assign(x): return a[x['participant_id']]
    def unique_pid(): return len({x['participant_id'] for x in e})==1
    r.test('D2','one participant and consistent manifest assignment',lambda:unique_pid() and len(e)==20 and all(cond(x)==cond(assign(x)) for x in e))
    r.test('D3','two topics in order',lambda:[x['topic'] for x in e]==[t for t in TOPICS for _ in range(10)])
    r.test('D4','assigned diagram path matches manifest',lambda:per('diagram_file',{'study'},lambda x:x['diagram_file']==t[x['topic']][assign(x)['diagram_condition']] and (base/x['diagram_file']).is_file()))
    r.test('D5','no practice events',lambda:len(e)==20 and all(x['phase']=='experimental' and x['topic'] in TOPICS for x in e))
    r.test('D6','complete item sequence',seq)
    r.test('Q1','logged task event order',seq)
    r.note('Q1','PILOT','instructions/end and absence of omitted tasks')
    r.note('Q2','PILOT','exact instructions once in both groups; no arrow mention')
    r.test('Q3','first event groundwater study and no practice',lambda:bool(e) and (e[0]['topic'],e[0]['event_type'])==('groundwater','study') and all(x['phase']=='experimental' for x in e))
    r.note('Q3','PILOT','direct transition from instructions')
    r.note('Q4','PILOT','simultaneous passage and image; immediately active Continue; no revisit or deadline')
    r.test('Q5','JOU immediately after study, integer 1-5',lambda:len(e)==20 and all(e[i]['event_type']=='study' and e[i+1]['event_type']=='jou' and e[i]['topic']==e[i+1]['topic'] and e[i+1]['response'] in '12345' and len(e[i+1]['response'])==1 for i in [0,10]))
    r.note('Q5','PILOT','exact prompt/anchors and change selection')
    r.test('Q6','question types and item order',seq)
    r.note('Q6','PILOT','single question screens; no feedback or revisit')
    def fixcounts(): return len(question())==16 and all(integer(x['fixation_frames_expected'])==round(.5*num(x['refresh_rate_hz']))==integer(x['fixation_frames_actual']) and num(x['event_onset_s'])>num(x['fixation_onset_s']) for x in question()) and all(not any(x[c] for c in ['fixation_onset_s','fixation_frames_expected','fixation_frames_actual','dropped_frames']) for x in on({'study','jou'}))
    r.test('Q7','16 fixation windows; correct executed frame counts',fixcounts)
    r.note('Q7','PILOT','visible fixation cross; no fixation for study/JOU')
    r.test('Q8','submitted MC code',lambda:len(on(MC))==12 and all(x['response'] in list('ABCD') for x in on(MC)))
    r.note('Q8','PILOT','fixed options, change selections, disabled Submit and no timeout')
    r.test('Q9','nonblank troubleshooting responses; no key or score',lambda:len(on({'troubleshooting'}))==4 and all(x['response'].strip() and not x['correct_option'] and not x['accuracy'] for x in on({'troubleshooting'})))
    r.note('Q9','PILOT','blank/whitespace blocked; no feedback')
    r.test('Q10','RT = detected Submit - prompt flip',lambda:per('rt_s',responses,lambda x:num(x['rt_s'])>=0 and num(x['response_timestamp_s'])>=num(x['event_onset_s']) and near(x['rt_s'],num(x['response_timestamp_s'])-num(x['event_onset_s']))))
    r.note('Q10','PILOT','left-down only, not release or Enter; clock origin requires source inspection')
    r.test('Q11','complete responses',lambda:len(e)==20 and len(on(responses))==18 and all(x['response'].strip() for x in on(responses)))
    r.note('Q11','PILOT','no enforced deadlines')
    tests={
    'O1':('participant_id',allk,lambda x:unique_pid() and str(integer(x['participant_id'])) in a),
    'O2':('diagram_condition',allk,lambda x:x['diagram_condition']==assign(x)['diagram_condition']),
    'O3':('instruction_condition',allk,lambda x:x['instruction_condition']==assign(x)['instruction_condition']),
    'O4':('phase',allk,lambda x:x['phase']=='experimental'),
    'O5':('topic',allk,lambda x:x['topic']==expected[integer(x['event_id'])-1][0]),
    'O6':('event_id',allk,lambda x:[integer(z['event_id']) for z in e]==list(range(1,21))),
    'O7':('event_type',allk,lambda x:x['event_type']==expected[integer(x['event_id'])-1][1]),
    'O8':('item_id',QUESTIONS,lambda x:x['item_id'] in q and x['item_id']==expected[integer(x['event_id'])-1][2]),
    'O9':('passage_file',{'study'},lambda x:x['passage_file']==t[x['topic']]['passage_file'] and (base/x['passage_file']).is_file()),
    'O10':('diagram_file',{'study'},lambda x:x['diagram_file']==t[x['topic']][assign(x)['diagram_condition']] and (base/x['diagram_file']).is_file()),
    'O11':('response',responses,lambda x:x['response'] in list('12345') if x['event_type']=='jou' else x['response'] in list('ABCD') if x['event_type'] in MC else bool(x['response'].strip())),
    'O12':('correct_option',MC,lambda x:x['correct_option']==q[x['item_id']]['correct_option']),
    'O13':('accuracy',MC,lambda x:x['accuracy']==str(int(x['response']==q[x['item_id']]['correct_option']))),
    'O14':('event_onset_s',allk,lambda x:num(x['event_onset_s'])>=0 and strictly([num(z['event_onset_s']) for z in e])),
    'O15':('event_offset_s',{'study'},lambda x:num(x['event_offset_s'])>num(x['event_onset_s']) and near(x['event_offset_s'],e[integer(x['event_id'])]['event_onset_s'])),
    'O16':('response_timestamp_s',responses,lambda x:num(x['response_timestamp_s'])>=num(x['event_onset_s']) and (integer(x['event_id'])==20 or num(x['response_timestamp_s'])<=num(e[integer(x['event_id'])]['event_onset_s']))),
    'O17':('rt_s',responses,lambda x:num(x['rt_s'])>=0 and near(x['rt_s'],num(x['response_timestamp_s'])-num(x['event_onset_s']))),
    'O18':('study_duration_s',{'study'},lambda x:num(x['study_duration_s'])>0 and near(x['study_duration_s'],num(x['event_offset_s'])-num(x['event_onset_s']))),
    'O19':('fixation_onset_s',QUESTIONS,lambda x:0<=num(x['fixation_onset_s'])<num(x['event_onset_s']) and near(x['fixation_onset_s'],groups[x['event_id']][0]['flip_timestamp_s'])),
    'O20':('fixation_frames_expected',QUESTIONS,lambda x:integer(x['fixation_frames_expected'])==round(.5*num(x['refresh_rate_hz']))),
    'O21':('fixation_frames_actual',QUESTIONS,lambda x:integer(x['fixation_frames_actual'])==integer(x['fixation_frames_expected'])==len(groups[x['event_id']])-1),
    'O22':('refresh_rate_hz',allk,lambda x:num(x['refresh_rate_hz'])>0 and len({num(z['refresh_rate_hz']) for z in e})==1),
    'O23':('dropped_frames',QUESTIONS,lambda x:integer(x['dropped_frames'])==sum(num(z['interval_s'])>1.5/num(x['refresh_rate_hz']) for z in groups[x['event_id']][1:])),
    }
    for p,(col,kinds,fn) in tests.items(): r.test(p,f'{col}: applicable rows, domain and consistency',lambda col=col,kinds=kinds,fn=fn:per(col,kinds,fn))
    r.test('O24','all and only question event IDs in frame log',lambda:set(groups)=={x['event_id'] for x in question()} and len(groups)==16)
    r.test('O25','frame indices start at zero and are consecutive',lambda:bool(f) and all([integer(x['frame_index']) for x in g]==list(range(len(g))) for g in groups.values()))
    r.test('O26','global flip timestamps strictly increasing and endpoints linked',lambda:bool(f) and strictly([num(x['flip_timestamp_s']) for x in f]) and all(near(groups[x['event_id']][0]['flip_timestamp_s'],x['fixation_onset_s']) and near(groups[x['event_id']][-1]['flip_timestamp_s'],x['event_onset_s']) for x in question()))
    r.test('O27','initial interval empty; positive intervals match timestamp differences',lambda:bool(f) and all(g[0]['interval_s']=='' and all(num(b['interval_s'])>0 and near(b['interval_s'],num(b['flip_timestamp_s'])-num(a['flip_timestamp_s']),.000001) for a,b in zip(g,g[1:])) for g in groups.values()))
    r.test('I1','same-clock arithmetic and ordered offsets',lambda:len(e)==20 and per('rt_s',responses,lambda x:near(x['rt_s'],num(x['response_timestamp_s'])-num(x['event_onset_s'])) and num(x['response_timestamp_s'])>=num(x['event_onset_s'])) and per('study_duration_s',{'study'},lambda x:near(x['study_duration_s'],num(x['event_offset_s'])-num(x['event_onset_s'])) and num(x['event_offset_s'])>num(x['event_onset_s'])))
    r.note('I1','UNDETERMINED','physical onset/actuation; same-clock implementation requires source review')
    r.test('I2','per-window and global dropped interval reconciliation',lambda:set(groups)=={x['event_id'] for x in question()} and len(groups)==16 and all(integer(x['dropped_frames'])==sum(num(y['interval_s'])>1.5/num(x['refresh_rate_hz']) for y in groups[x['event_id']][1:]) and len(groups[x['event_id']])==integer(x['fixation_frames_actual'])+1 for x in question()) and sum(integer(x['dropped_frames']) for x in question())==sum(num(y['interval_s'])>1.5/num(e[0]['refresh_rate_hz']) for y in f if y['interval_s']))
    r.note('I3','UNDETERMINED','physical light onset requires photodiode; timing bins in report')
    return r

def main():
    # Windows console/redirection may use a legacy code page.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('path',nargs='?',type=Path,help='event/manifest/fault CSV; default: manifests and all current runs'); p.add_argument('--frames',type=Path); p.add_argument('--manifest',choices=['assignments','topics','items']); p.add_argument('--passage-topic',choices=TOPICS); args=p.parse_args()
    try:
        if args.manifest: rs=[manifests(**{args.manifest:args.path})]
        elif args.passage_topic: rs=[manifests(passages={args.passage_topic:args.path})]
        elif args.path:
            if args.path.name.endswith('_frames.csv'):
                fp=args.path; ep=args.frames or fp.with_name(fp.name.replace('_frames.csv','_events.csv'))
            elif args.path.name in ['assignments.csv','topics.csv','items.csv']:
                rs=[manifests(**{args.path.stem:args.path})]; ep=None
            else: ep=args.path; fp=args.frames or ep.with_name(ep.name.replace('_events.csv','_frames.csv'))
            if ep is not None: rs=[events(ep,fp)]
        else:
            rs=[manifests()]
            for ep in sorted((ROOT/'data').glob('P*_events.csv')):
                print(f'\nFILE {ep.name}'); rr=events(ep,ep.with_name(ep.name.replace('_events.csv','_frames.csv'))); rr.print(); rs.append(rr)
        if args.path or args.manifest or args.passage_topic: rs[0].print()
        else: print('\nMANIFESTS'); rs[0].print()
        return int(any(r.failed() for r in rs))
    except Exception as exc: print(f'FAIL: unable to check file: {exc}'); return 1
if __name__=='__main__': raise SystemExit(main())
