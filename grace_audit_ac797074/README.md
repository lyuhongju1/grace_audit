# grace_audit_ac797074 (corrected version of grace_audit_adfa1a25, pipeline hash ac797074017d): "All Checks Passed" audit of the GRACE artifact corpus

Everything needed to reproduce the audit, the figures, and the manuscript.
The audited corpus itself (478 MB) is not included; step 1 fetches it.

## 0. Changes from adfa1a25

adfa1a25 is kept unchanged beside this directory. This version changes two things in the log
layer, both in common.py.

1. **Mid-event GPU-flush hits are counted.** Opticks flushes an event's photons to the GPU once the
   buffer passes 100,000 photons and logs those hits on `[Opticks] GPU result: ... N hits` lines. The
   parser read only the end-of-event `N hits detected` line, and events flushed completely print no
   such line. Only the twelve 5 MeV logs of the two Opticks-v9 paper runs contain flushes. There the
   parser saw about 4,940 of 5,000 events and roughly half their hits (DarkSide 699.0 instead of
   1486.17 PE/MeV, ProtoDUNE 307.3 instead of 653.20). With all hits counted, every rebuilt per-event
   total equals the log's own "optical photons detected" figure, and the archived 5 MeV entries follow
   from the logs to all stored digits. Fixed in `common.opticks_per_event`.
2. **Sub-MeV energies are read from the gun macro.** GRACE names energy directories with three decimals, so the
   0.1 MeV point sits in `energy_0.000GeV`. The energy is now read from the gun macro when the name
   rounds to zero (`common.beam_energy_gev`).

Two bookkeeping fixes: the invariant total and the accounting table no longer count I3 lines marked
`[ok]` as flags, and all globs are sorted so outputs do not depend on filesystem order.

**Results that change.** The stale-input contamination that adfa1a25 reports for both paper runs
does not appear. The moment-inversion reconstruction (n=5000, mean 7430.8254, std 119.0499) is the
log sample itself; see the docstring of prefix_enum.py. The 0.47 / 0.47 / 0.22 batch ratios become
1.02 / 1.00 / 1.78, the 5 MeV quenching is 0.693 instead of 0.230, one of the four re-execution
divergences becomes a match, and the ProtoDUNE divergence shrinks to one leaf that needs per-hit
positions the logs do not record. `fig_phantom` is removed.

**Numbers that change.** Accounting totals 186/1112/448/1396 become 194/1109/443/1396 (denominator
3,142 unchanged). Invariant flags 12 become 5. Re-execution 25 ran, 21 match, 4 diverge becomes
25 ran, 22 match, 3 diverge. In the injection table only D3 changes (mechanism search 1/3 to 0/3,
re-execution 0/3 to 1/3; 20/90 positives unchanged). Decoy-null expected chance matches 86 of 448
become 83 of 443 (19 % both).

**Unchanged.** 64 `plausible: true` records, 61 literal-only physics outputs, 6 silent skips, the
4491.29 = 1474.39 x (1 + 204.62/100) diagnosis, the quenching placeholder (mean and SD of
0.3964, 0.4978, 1.0).


## 1. Corpus (pinned commit 7d28c4da0fe2850a654eff0b31a5ea02ac150c8a; see ../fetch_corpus.sh)
    git clone https://github.com/just5034/GRACE_whitepaper_data
Either clone it beside this README (the default location) or point the
environment variable `GRACE_CORPUS` at the clone. Every stage, the injection
harness, and the figure script locate the corpus through `common.ROOT`; there
are no other hardcoded paths.

## 2. Environment
Python 3.10+ with
    pip install numpy pandas pyarrow matplotlib uproot

## 3. Run the audit
    cd audit_pipeline
    python3 run_audit.py all        # every stage fresh, ~30-60 min
    python3 run_audit.py table      # claim-accounting table (txt + tex)
Individual stages run standalone, and each module docstring states its
method and acceptance rules. The frozen outputs from the paper's run are
included as *_full.txt / reexec_*.txt for direct comparison.

Determinism: the decoy null calibration in mechsearch.py is seeded per target
(SEED in the module; AUDIT_DECOYS sets the decoy count, default 100, so null
rates are reported at 1% granularity). Fault injection is seeded (seed 7).
Re-execution of scripts that use unseeded RNG is inherently nondeterministic;
those show up as DIVERGE with the reason noted.

## 4. Key findings -> where to verify them
- Verified claims and diagnosed mechanisms (paper Sec. 3): mechsearch_full.txt
  and the docstrings in mechsearch.py; every number re-derives from the logs.
- 61 literal-only physics outputs and 6 silent skips: dataflow_full.txt,
  with file names and line numbers for source inspection.
- Linearity and batch ratios: invariants_full.txt (I3 lines read [ok]; the one
  remaining I4 flag on DarkSide protons is scintillation quenching).
- Re-execution matches and the three divergences: reexec_opticks_v9.txt,
  reexec_opticks_v5.txt, reexec_celev.txt.
- The 5 MeV entries of both paper runs: python3 prefix_enum.py performs the moment
  inversion and shows that the three baseline-electron batches reproduce all four
  archived leaves (output frozen in prefix_enum_out.txt).
- Fault-injection calibration: python3 inject.py, frozen in inject_full.txt.
  Three independent instances per defect class; the summary block reports
  instances-detected / instances-injected per detector and per class.
- The DarkSide-v9 optimized yield 4491.29: mechsearch_full.txt now diagnoses
  it as a*(1+b/100) with a = 1474.39 (average_light_yield) and b = 204.62
  (light_yield_percent), i.e. the archived script grace_python_1ac09a87067d.py
  line 20, and dataflow_full.txt flags that script's outputs as literal-only.
  It is NOT a per-event quantity with a lost energy division (the earlier
  reading, which matched only to 0.1%).

## 5. Figures
    cd figures && python3 make_figures.py
Regenerates fig_accounting, fig_nullcal (PDF+PNG) from the
corpus and audit_corpus_table.txt. Fixed seed; the null-calibration bin
counts are set in the script.

## 6. Manuscript
    cd paper && pdflatex paper2_final.tex && pdflatex paper2_final.tex
The figure PDFs must sit beside the tex (copies included).

## 7. Version check
    cd audit_pipeline && cat common.py dataflow.py inject.py invariants.py mechsearch.py prefix_enum.py reexec.py run_audit.py | sha256sum
should begin ac797074017d, matching the directory name. The original pipeline
(grace_audit_adfa1a25, hash adfa1a251afd) stays in the repository unchanged and
reproduces the numbers of the NeurIPS AISciK paper, including the withdrawn findings.

## 8. Changes from the first bundle
- Corpus root configurable (GRACE_CORPUS); import paths relative; the bundle
  runs unedited from any directory.
- mechsearch: grammar gains a*(1+b/100); decoy calibration seeded and raised
  from 20 to 100 decoys per target. Verdict counts do not depend on the decoy
  draws, but every null-FP and joint-null figure is now reproducible.
- mechsearch: corroborated value--uncertainty pairs now carry a directly
  measured joint null (decoy mean and std jittered together, same family
  variant must explain both) next to the product-of-marginals figure.
- mechsearch: a JSON-leaf target is removed from the pool before the pair
  formulas run; the first release excluded it only from the identity pass, so
  a leaf could match itself through a/b*1.0 and similar forms.
- inject: three instances per defect class, and every detector is run on
  every instance, so all 75 cells of the calibration table are measured;
  the summary counts classes and instance-detector trials separately.
- make_figures: reads the accounting table from audit_pipeline/ and writes
  figures beside itself.
