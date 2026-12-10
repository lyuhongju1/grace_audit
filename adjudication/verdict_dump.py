# Lists every LOG-VERIFIED claim with the log quantity that matches it. Imports the frozen pipeline unchanged.
import sys, io, contextlib
P = sys.argv[1]; sys.path.insert(0, P)
import mechsearch as M
rows = []
for tag, p in M.runs():
    targets = M.report_claims(p)
    jl, _ = M.json_leaves(p)
    for k, v in jl.items():
        s = f'{v:.6g}'
        if '.' in s and 'e' not in s and abs(v) not in (0.0, 1.0):
            targets.append({'id': 'J:' + k.split(':', 1)[1][:60], 'text': s, 'ctx': k, 'exclude': k})
    with contextlib.redirect_stdout(io.StringIO()):
        M.run_search(tag, p, targets)
    for t in targets:
        v = t.get('verdict', ())
        if v:
            rows.append((tag, t['id'], t['text'], v[0] + ':' + (str(v[1])[:90] if len(v) > 1 else ''), (t.get('ctx') or '')[:80].replace('\n', ' ')))
for r in rows: print('\t'.join(r))
print('TOTAL', len(rows), file=sys.stderr)
