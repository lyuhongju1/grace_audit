import json, glob, os, re, sys
root = sys.argv[1]
out = []
for tr in sorted(glob.glob(os.path.join(root, '*', '*', 'reasoning_trace.json'))):
    p = tr.replace('\\', '/').split('/')
    run = p[-3].replace('_run_files', '') + '/' + p[-2].split('_claude')[0]
    for e in json.load(open(tr, encoding='utf-8')):
        if not isinstance(e, dict): continue
        s = e.get('data', '') if isinstance(e.get('data'), str) else json.dumps(e.get('data'))
        k = s.find('_physics_verification')
        if k < 0: continue
        step = re.search(r"'step': '([^']+)'", s)
        pl = re.search(r"'plausible': (True|False), 'issues': (\[[^\]]*\])", s[k:k+200])
        a = s[k:]
        a = a[a.find("'assessment':") + 14:]
        a = a.replace('\\\\n', ' ').replace('\\n', ' ').replace("\\'", "'").replace('\\"', '"')
        before = s[:k].replace('\\\\n', ' ').replace('\\n', ' ')
        out.append(dict(run=run, step=step.group(1) if step else '?', plausible=pl.group(1), issues=pl.group(2), ts=e.get('timestamp'), output=before[-2500:], assessment=a[:4000]))
print(len(out))
from collections import Counter
for k, v in sorted(Counter(o['run'] for o in out).items()): print(v, k)
print(Counter((o['plausible'], o['issues']) for o in out))
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
with open(sys.argv[3], 'w', encoding='utf-8') as f:
    for i, o in enumerate(out, 1):
        f.write(f"\n########## [{i}] {o['run']} :: {o['step']}  plausible={o['plausible']} issues={o['issues']}\n--- OUTPUT TAIL\n{o['output'][-1500:]}\n--- ASSESSMENT\n{o['assessment'][:2500]}\n")
