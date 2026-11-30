# Dispatch reconciliation

Initial dispatch rejected 480 seconds because the deep profile maximum is 450. Draft registration and review transition had already succeeded. The coordinator erroneously continued external CLI execution after this failure. Neither initial execution had a state task/reservation. This is an observed coordinator integration failure, not a successful enforcement claim.

Actual audit completed in 448.085s; critic timed out at 480.016s with no complete review. Runtime transport retries were observed. Read-only supplied-packet executions; no reviewer edits. Both processes terminated; process inventory after interruption found no remaining reviewer process. No retroactive tasks, acceptance or budgets invented.

Recovery: one new critic task reserved 450s before actual dispatch, linked to external failed receipt. This is actual execution #2, even though foundation task attempt=1. No further retry. External measured 928.101s + reserved recovery 450s = 1378.101s, below the project 1800s planning limit. State reservation alone understates external usage; consult these execution receipts. Future dispatch must depend on successful start, not merely on shell completion. Source/architecture work was direct coordinator work, not fabricated specialist tasks.
