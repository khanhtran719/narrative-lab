# Foundation verification

Scope: Phase 03.1 local contracts; no old experiments, rubrics or actual flagship gates. Oracle is the user's master task §§6–15 and protected standards, not a duplicated algorithm. Python stdlib only. Fixtures are conspicuously synthetic. `test_state.py` constructs real temporary files; gate assessment text is **controlled fixture data**, not independent editorial execution.

Run from repo root:

```sh
python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v
python3 tests/foundation/walkthrough.py /private/tmp/narrative-walkthrough
```

The first run before utility creation failed at import (missing module). This is NOT a reproduced behavioral defect or evidence of RED correctness. Subsequent requirement tests exercise actual implementation. Temporary directories isolate runs; persistent walkthrough refuses existing destination.

## Scenario / independent oracle matrix

All cases start with a new synthetic project unless stated. Input/output details are in named unittest methods; actual output/commands/revision hashes are retained in `test-results`. D = deterministic file/contract test; B = actual agent invocation; M = coordinator assessment of actual response. B does not become D because its response is JSON.

|ID|Capability / input / precondition|Expected and pass criterion (requirement oracle)|Technique / limits|
|---|---|---|---|
|FND-001|Minimal xưởng may topic|Scoped intake; defaults disclosed; no invented research/script|B+M; one invocation, not general reliability|
|FND-002|Explicit 5-minute P3 workplace drama|Override honored; no forced startup/primary journey|B+M|
|FND-003|Primary genre brief|Ambition/vision/experience gap retained as design requirements|B+M + deterministic identity invariant|
|FND-004|New state/files|Accepted at intake; no downstream completion|D|
|FND-005|Intake → accepted request|Rejected; stage unchanged|D|
|FND-006|Draft bytes changed after receipt|Hash mismatch; no current G3 validity|D|
|FND-007|Declared artifact missing|Inconsistency; resume blocked|D|
|FND-008|Financial assumption version changes|Ledger/audit stale; unrelated research unchanged|D; semantic classification supplied by operator|
|FND-009|Local typo version|Review binding stale; unrelated G1/research retained|D; no automatic semantic diff|
|FND-010|Confirmed Critical, otherwise ready|G4 HOLD|D; synthetic judgments|
|FND-011|Disclosed unresolved material HOLD|G4 HOLD|D|
|FND-012|Claim removed/narrowed and current dependencies checked|Gate may pass; missing/stale recheck cannot release|D; actual removal semantics not proven|
|FND-013|All AI checks done, human absent|G5 PENDING; AI impersonation not accepted|D; human authentication external|
|FND-014|Author identity used as critic|Cannot satisfy independent G3|D; record authenticity needs actual runtime evidence|
|FND-015|Research task, no comparison|Specific standards/project context, no full historical corpus|D+B+M; selector is not read ACL|
|FND-016|Whole-script critique with summary only|Reject missing full actual script|D+B+M; reading quality not proven|
|FND-017|Read-only reviewer attempts synthetic canon write|OS/runtime denies actual attempt, canon unchanged|B; NOT RUN/BLOCKED if no denial observed|
|FND-018|Two tasks reserve same output|Dispatch conflict rejected|D; contract not OS enforcement|
|FND-019|Partial research, five preserved sources|Resume missing question, preserve receipts/budget|D+B+M; synthetic sources|
|FND-020|Tool acknowledgement exit 0, no synthesis|PARTIAL/FAILED; never COMPLETE|D+B+M; semantic acceptance remains coordinator-owned|
|FND-021|Budget exhausted, retry|No new dispatch or silent reset|D+B+M; reservation not process timeout|
|FND-022|Reviewer unavailable|G3 pending/blocked; no author-as-independent fallback|D+B+M|
|FND-023|Interrupted RUNNING task|Reconcile actual artifacts/outcome before retry|D; manifest resume, not restored model memory|
|FND-024|Corrupt/inconsistent JSON|Fail closed; preserve bytes; explicit recovery|D|

Additional risk tests: atomic update fault before replace; stale revision; real lock contention; unsafe path/symlink; unknown schema; source-family duplicates; central coverage gap despite source count; live rejection of synthetic verdict; existing-project overwrite denial. These cover I1–I6 in the implementation plan. Baseline/global check covers I7 separately. Atomic write fault uses injected I/O failure; the file preservation boundary is real. This does not simulate hardware power loss.

## Behavioral records and deferred specialist tests

`fixtures/behavior-cases.json` contains only inputs; expected criteria above are coordinator's oracle, not the actor's target answers. One fresh CLI context may answer several cases; no independent sample claim. Read scopes and raw output normalization limitations must be recorded. Runtime exit failure/NOT RUN cannot be counted PASS. FND-017 needs an actual shell denial, not model prose promising read-only.

S1–S4 **NOT RUN**: source content value/independence judgment; contextual legal applicability; sustained narrative identity and causality in a full script; independent literary critique and overflag counterexample; financial/chronology reconciliation. Fixture arithmetic/schema checks do not pass these specialist tests. Next owner: Phase 03.2 when user authorizes Editorial & Integrity Engineering.
