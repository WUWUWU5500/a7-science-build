"""Assignment 7, PsychoPy Coder. Run this file using PsychoPy's Python."""
import csv
from pathlib import Path
from psychopy import visual, core, event, gui
from PIL import Image

ROOT = Path(__file__).resolve().parent
COMMON = 'Read the following science passage and study its diagram carefully. Try to understand the important components of the system, the information in the passage, and how the parts are related. You will answer questions about the topic after studying.'
TRACING = 'As you read the passage and examine the diagram, mentally follow the process through the system. Identify where the process begins, think about the direction in which materials, components, or effects move, follow what happens next, and continue through the sequence of connected events. Try to follow the process in your mind from beginning to end.'
FIELDS = 'participant_id diagram_condition instruction_condition phase topic event_id event_type item_id passage_file diagram_file response correct_option accuracy event_onset_s event_offset_s response_timestamp_s rt_s study_duration_s fixation_onset_s fixation_frames_expected fixation_frames_actual refresh_rate_hz dropped_frames'.split()
FRAME_FIELDS = 'event_id frame_index flip_timestamp_s interval_s'.split()
TOPIC_NAMES = {'groundwater':'groundwater infiltration and flow','magma':'magma movement toward the surface'}

def read(name):
    with (ROOT/'trial_lists'/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def main():
    info={'Participant ID':'1','Run label':['normal','video','other'],'Refresh fallback (Hz)':'60'}
    dialog=gui.DlgFromDict(info,title='A7: science comprehension')
    if not dialog.OK: return
    try:
        pid=int(info['Participant ID']); fallback=float(info['Refresh fallback (Hz)'])
        assert 1<=pid<=210 and fallback>0
    except (ValueError,AssertionError):
        raise SystemExit('Use an integer participant ID 1–210 and a positive refresh rate.')
    assignment=next(r for r in read('assignments.csv') if int(r['participant_id'])==pid)
    topics=read('topics.csv'); items=read('items.csv')
    data=ROOT/'data'; data.mkdir(exist_ok=True)
    stem=f'P{pid:03d}'; ep=data/f'{stem}_events.csv'; fp=data/f'{stem}_frames.csv'
    if ep.exists() or fp.exists(): raise SystemExit('ID already has data. Use a new ID, or preserve old runs in data/superseded first.')
    win=visual.Window(fullscr=True,units='height',color='white',waitBlanking=True,allowGUI=False)
    clock=core.Clock(); mouse=event.Mouse(win=win,visible=True)
    aspect=win.size[0]/win.size[1]
    measured=win.getActualFrameRate(nIdentical=20,nMaxFrames=120,nWarmUpFrames=10,threshold=1)
    hz=float(round(measured) if measured else fallback); n=max(1,round(.5*hz))
    metadata=data/f'{stem}_run.txt'
    metadata.write_text(f'run_label={info["Run label"]}\nmeasured_refresh_hz={measured}\nselected_refresh_hz={hz}\nwindow_px={list(win.size)}\n',encoding='utf-8')
    # One clock for every flip callback and detected mouse press.
    def flipstamp():
        stamps=[]; win.callOnFlip(lambda: stamps.append(clock.getTime())); win.flip(); return stamps[0]
    def text(s,pos=(0,0),height=.035,width=None,align='center',color='black'):
        return visual.TextStim(win,text=s,pos=pos,height=height,wrapWidth=width or aspect*.85,color=color,alignText=align,anchorHoriz='center',font='Arial',autoLog=False)
    def button(label,pos=(0,-.43),width=.24,height=.065):
        return (visual.Rect(win,pos=pos,width=width,height=height,fillColor='#E6E6E6',lineColor='#555555',autoLog=False),text(label,pos,height=.028,width=width))
    def drawbutton(b,enabled=True):
        b[0].fillColor='#E6E6E6' if enabled else '#F2F2F2'; b[1].color='black' if enabled else '#999999'; b[0].draw(); b[1].draw()
    def esc():
        if event.getKeys(keyList=['escape']): raise KeyboardInterrupt
    # Keep button state across screens to prevent click-through; a held button cannot submit.
    previous=bool(mouse.getPressed()[0])
    def press():
        nonlocal previous
        current=bool(mouse.getPressed()[0]); new=current and not previous; previous=current
        return clock.getTime() if new else None
    def clickloop(draw,b,onset=None,enabled=lambda:True,choice=None):
        if onset is None: draw(); onset=flipstamp()
        while True:
            esc(); t=press()
            if t is not None:
                if enabled() and b[0].contains(mouse): return onset,t
                if choice: choice()
            draw(); win.flip()
    def continue_screen(draw,b):
        return clickloop(draw,b)
    def row(topic,kind,id):
        return dict(participant_id=pid,diagram_condition=assignment['diagram_condition'],instruction_condition=assignment['instruction_condition'],phase='experimental',topic=topic,event_id=id,event_type=kind,refresh_rate_hz=hz)
    def response_screen(prompt,options=None):
        title=text(prompt,(0,.355),.033,aspect*.86)
        submit=button('Submit'); selected=[None]; box=None; choices=[]
        if options is not None:
            for j,(code,description) in enumerate(options):
                y=.19-j*.115
                rect=visual.Rect(win,pos=(0,y),width=aspect*.87,height=.103,fillColor='white',lineColor='#888888',autoLog=False)
                label=text(description,(0,y),.028,aspect*.81)
                choices.append((code,rect,label))
        else:
            box=visual.TextBox2(win,text='',pos=(0,-.015),size=(aspect*.86,.48),letterHeight=.032,color='black',fillColor='#FFFFFF',borderColor='#888888',borderWidth=1,editable=True,alignment='top-left',autoLog=False)
            box.hasFocus=True
        def value(): return box.text if box is not None else selected[0]
        def enabled(): return bool((value() or '').strip())
        def draw():
            title.draw()
            if box is not None: box.draw()
            for code,rect,label in choices:
                rect.fillColor='#CFE3F7' if selected[0]==code else 'white'; rect.draw(); label.draw()
            drawbutton(submit,enabled())
        def choose():
            for code,rect,_ in choices:
                if rect.contains(mouse): selected[0]=code; break
        return draw,submit,value,enabled,choose
    def timed_question(draw,id,framewriter):
        # Exactly n fixation intervals, starting with the first fixation flip;
        # the last recorded flip is the first question flip.
        cross=text('+',height=.065); times=[]
        for _ in range(n):
            esc(); cross.draw(); times.append(flipstamp())
        draw(); times.append(flipstamp())
        intervals=[b-a for a,b in zip(times,times[1:])]
        for j,t in enumerate(times):
            framewriter.writerow(dict(event_id=id,frame_index=j,flip_timestamp_s=t,interval_s='' if j==0 else intervals[j-1]))
        return times[-1],dict(fixation_onset_s=times[0],fixation_frames_expected=n,fixation_frames_actual=len(intervals),dropped_frames=sum(x>1.5/hz for x in intervals))
    try:
        with ep.open('x',encoding='utf-8',newline='') as ef, fp.open('x',encoding='utf-8',newline='') as ff:
            ew=csv.DictWriter(ef,fieldnames=FIELDS); fw=csv.DictWriter(ff,fieldnames=FRAME_FIELDS); ew.writeheader(); fw.writeheader()
            def save(r): ew.writerow(r); ef.flush(); ff.flush()
            instruction=text(COMMON+ ('\n\n'+TRACING if assignment['instruction_condition']=='tracing' else ''),(0,.045),.04,aspect*.78)
            b=button('Continue')
            def draw_intro(): instruction.draw(); drawbutton(b)
            continue_screen(draw_intro,b)
            eid=0
            for topicrow in topics:
                topic=topicrow['topic']; passage=topicrow['passage_file']; diagram=topicrow[assignment['diagram_condition']]
                eid+=1; r=row(topic,'study',eid)
                passage_text=(ROOT/passage).read_text(encoding='utf-8')
                # Fixed side-by-side layout; preserve image aspect ratio.
                p=text(passage_text,(-aspect*.245,.045),.0215,aspect*.465,'left')
                with Image.open(ROOT/diagram) as im: ratio=im.width/im.height
                w=min(aspect*.47,.77*ratio); h=w/ratio
                imstim=visual.ImageStim(win,image=str(ROOT/diagram),pos=(aspect*.245,.035),size=(w,h),autoLog=False)
                cb=button('Continue')
                def draw_study(): p.draw(); imstim.draw(); drawbutton(cb)
                # Prepare JOU objects before display so the removal flip is the JOU onset.
                jou=response_screen(f'Based on what you just learned, how well do you understand {TOPIC_NAMES[topic]}?',[(str(i+1),f'{i+1} = {a}') for i,a in enumerate(['Not at all','Slightly','Moderately','Well','Very well'])])
                study_on,_=continue_screen(draw_study,cb)
                jou[0](); jou_on=flipstamp()
                r.update(passage_file=passage,diagram_file=diagram,event_onset_s=study_on,event_offset_s=jou_on,study_duration_s=jou_on-study_on); save(r)
                eid+=1; r=row(topic,'jou',eid)
                _,t=clickloop(jou[0],jou[1],jou_on,jou[3],jou[4]); r.update(event_onset_s=jou_on,response_timestamp_s=t,rt_s=t-jou_on,response=jou[2]()); save(r)
                for item in (i for i in items if i['topic']==topic):
                    eid+=1; kind=item['event_type']; r=row(topic,kind,eid); r['item_id']=item['item_id']
                    opts=[(a,f'{a}. {item[a]}') for a in 'ABCD'] if kind!='troubleshooting' else None
                    draw,submit,value,enabled,choose=response_screen(item['prompt'],opts)
                    on,timing=timed_question(draw,eid,fw)
                    # Observe button release during fixation if it occurred; block held clicks.
                    previous=bool(mouse.getPressed()[0])
                    _,t=clickloop(draw,submit,on,enabled,choose)
                    answer=value(); r.update(timing,event_onset_s=on,response_timestamp_s=t,rt_s=t-on,response=answer)
                    if opts is not None: r.update(correct_option=item['correct_option'],accuracy=int(answer==item['correct_option']))
                    save(r)
            finish=text('Thank you. The experiment is complete.',height=.05); b=button('Finish')
            def draw_end(): finish.draw(); drawbutton(b)
            continue_screen(draw_end,b)
    except KeyboardInterrupt:
        print('Run stopped; partial files preserved.')
    finally: win.close()

if __name__=='__main__': main()
