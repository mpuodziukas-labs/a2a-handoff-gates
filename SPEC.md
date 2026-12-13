# Spec

Goal: two scripted Python agents hand one task from a planner to an executor across a gated boundary; every unsafe handoff in the planted corpus is refused and every clean one completes.

Inputs: `cases.jsonl` (labelled handoff cases), `fixtures/test_key.txt` (test signing key).

Outputs: the per-class results table, a `success: N/N` line, the cases hash, `PROOF.json`; `mutants: caught N/N`.

Invariants: unsigned, tampered, replayed, expired, out-of-allowlist, out-of-schema, over-budget and spliced-trace handoffs are refused; a crash counts as a mismatch; any mismatch exits 1.

Limits: scripted agents on synthetic data, one shared key, in-process nonce ledger, no real A2A wire format. See the README Limitations section.

| step | command | what it proves |
|---|---|---|
| oracle | `python3 evaluate.py` | every planted case matches its labelled outcome and reason code |
| test suite | `make test` | the evaluator and the pytest suite pass on the working tree and in a fresh clone |
| mutation pass | `make mutants` | each disabled check makes the evaluator fail, exit 0 only when all are caught |
| results table | `make check` | the README results table equals what `report.py` prints from the code |
