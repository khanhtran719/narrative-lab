# Foundation closure adjudication

Fresh full static review read all source/contract + original state/hardening tests at d6d6ca6, completed; previous interrupted review remains historical PARTIAL. Five findings accepted after requirement-derived tests failed: init mutual exclusion; ID roundtrip; reviewer canon output created after dispatch; evidence report kind; git alias boundary. Main coordinator implemented fixes, no independent writer claim.

Targeted independent recheck accepted four fixes and found the nested `.git -> git-data` alias branch. Added eighth regression: failed before second fix, passed after checking resolved Git-root subtree. This last narrow correction was self-checked, not sent through an unlimited review loop. Static recheck is not test execution.

Current required suites: 62 foundation + 17 editorial/integrity + 8 closure methods = 87; evidence runner `verification.json` and receipts. Initial runner configuration was rejected before subprocess execution because argv index 0 was mistakenly allowlisted; corrected to indices1–8. No interrupted test process or side effect to reconcile. All three required checks then ran; validator PASS. First RED file also discovers 39 imported baseline methods; eight distinct closure methods are the current count, not inflated by duplicate discovery. Concurrency regression pauses first init after the empty-root check and tests the competing init on real shared temp filesystem.

Scope: trusted coordinator, local schema2 contracts; no actor authentication, production rollout or exhaustive fault recovery guarantee. Existing state shape unchanged. A historical invalid task ID/report kind is now rejected, not automatically repaired. No baseline research/script/rubric changed.
