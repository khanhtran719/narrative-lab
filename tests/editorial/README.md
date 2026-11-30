# Editorial & Integrity verification — Phase 03.2

Synthetic micro-cases and requirement-derived arithmetic tests, not a new writing benchmark. No old scripts, scores or frozen rubrics changed. [Plan](../../docs/phase-03.2-plan.md), [coordinator oracle](oracles.md), [observed behavior](results/adjudication.md).

```sh
python3 -m unittest discover -s tests/editorial -p 'test_*.py' -v
python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v
python3 studio/integrity.py tests/editorial/fixtures/timing-ledger.json
```

Last command intentionally returns exit 1: it is the impossible-payment fixture. Test suite checks CLI 0/1/2 outcomes and input preservation, exact decimal arithmetic against independent integer cents (60 seeded cases), ordering, malformed values, stock/flow distinctions, real temporary foundation state and unresolved/stale/human gates. G1/G2 judgments in integration are synthetic; no research or prose acceptance is inferred.

`results/s3-review.md` and `s4-review.md` are verbatim independent stdout reports. Their execution JSON records preserve assignment, exact input hashes/order, output/runtime hashes, session identities, process outcome, requested configuration and observed usage. Reconstruct the forward prompt from assignment + each file in insertion order, using delimiters `===== COMPLETE FILE <path> SHA256 <hash> =====` and `===== END FILE =====` with surrounding newlines; rerun only when a changed input or question warrants it. Keep `oracles.md` out of reviewer context. Stochastic execution cannot promise identical prose. Raw runtime logs remain outside Git because tool/runtime details may include private configuration; retained portable records do not require access to those logs for the actual review text.

Foundation interruption is a FAILED_CONNECTION record with no final verdict, not an accepted review. Current engineering review states its own inspected scope. The bundled skill validator's dependency/runtime outcome and final executable verification receipts are recorded in the phase report/results. No package installation or global configuration change is part of this phase.
