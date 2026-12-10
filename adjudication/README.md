# Hand adjudication of pipeline outputs (pipeline ac797074, corpus 7d28c4d)

Each file records a human judgement on a set of pipeline outputs. None of them feeds the pipeline.

- `adj_log_identities.csv`: all 194 claims the pipeline marks log-verified, each classed as a physics result,
  an event count, or a coincidence (a low-information number matching a log quantity of a different meaning).
  Totals 25 physics results, 11 event counts, 158 coincidences.
- `adj_literal_outputs.csv`: all 61 physics-labelled outputs reachable only from literals, each classed from the
  script source. 47 are results (44 transcribed, 2 modeled stand-ins, 1 asserted), 13 are configuration values,
  inputs, declared assumptions or predictions, and 1 is a taint false positive.
- `adj_verification_records.csv`: the 64 physics-verification records in the reasoning traces, with the three
  that examined a quantity the audit shows to be defective.
- `adj_invariant_flags.csv`: the five Stage-3 flags, all false alarms.
- `extract_pv.py <corpus> <out.json> <out.txt>`, `logver_dump.py <audit_pipeline>`, `verdict_dump.py <audit_pipeline>`, `dump43.py` (reads `hc61.txt`, extracted from `dataflow_full.txt` with the physics-label pattern of `run_audit.py`): scripts that regenerate the inputs to these judgements. Set `GRACE_CORPUS` first.
