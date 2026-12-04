import csv, random
from pathlib import Path
ROOT = Path(__file__).resolve().parent
CONDITIONS = [(d,i) for d in ('arrows','lines','none') for i in ('general','tracing')]
def generate():
    rng = random.Random(20261113)
    rows = []
    for _ in range(35):
        block = CONDITIONS.copy(); rng.shuffle(block)
        for d,i in block:
            rows.append(dict(participant_id=str(len(rows)+1),diagram_condition=d,instruction_condition=i))
    return rows
if __name__ == '__main__':
    with (ROOT/'trial_lists/assignments.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(generate()[0])); w.writeheader(); w.writerows(generate())
