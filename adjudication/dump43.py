import os
import re, glob, os, sys
root = os.environ['GRACE_CORPUS']
armmap = {'celev4': 'celeritas_run_files_v4', 'celev7': 'celeritas_run_files_v7', 'optiv5': 'opticks_run_files_v5', 'optiv9': 'opticks_run_files_v9'}
rows = [l.rstrip('\n').split('\t') for l in open('hc61.txt', encoding='utf-8')]
import os; keep = os.environ.get('KEEP'); rows = [r for r in rows if (r[0] == keep if keep else r[0] not in ('optiv9/darkside_lar', 'optiv9/protodune_lar'))]
print(len(rows))
for n, (run, ln) in enumerate(rows, 1):
    arm, name = run.split('/')
    m = re.search(r'(grace_python_\w+\.py) L(\d+)\s+(\S+).*assigned@\[([^\]]*)\]', ln)
    f, L, lab, asg = m.group(1), int(m.group(2)), m.group(3), m.group(4)
    cands = glob.glob(f'{root}/{armmap[arm]}/{name}*/**/{f}', recursive=True)
    print(f'\n##### [{n}] {run} {f} L{L} {lab}  assigned@[{asg}]  ({len(cands)} copies)')
    if not cands: continue
    src = open(cands[0], encoding='utf-8', errors='replace').read().split('\n')
    lines = sorted({int(x) for x in re.findall(r'\d+', asg)} | {L})
    for a in lines:
        for i in range(max(1, a-3), min(len(src), a+2)+1):
            print(f'  {i:4d}| {src[i-1][:150]}')
        print('  ----')
