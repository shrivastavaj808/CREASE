# CREASE: Design Decision Log
Every design decision is linked to the risk(s) it treats. Newest at the bottom.

| ID | Date | Decision | Risk(s) treated |
|---|---|---|---|
| D1 | 2026-12-03 | CREASE suggests load changes only, never selection | R4, R7 |
| D2 | 2026-12-03 | Medical staff approve every suggestion; nothing reaches coaches without approval | R4, R7, R1 |
| D3 | 2026-12-03 | Build and train on synthetic data only, no real player data | R1, R2 |
| D4 | 2026-12-03 | Contract, auction and agent data are architecturally excluded from the agent | R6 |
| D5 | 2026-12-03 | Synthetic squad is deliberately 85% male / 15% female, to test whether fairness monitoring catches subgroup underperformance | R3 |