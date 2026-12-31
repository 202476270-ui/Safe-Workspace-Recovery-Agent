# How the agent handles a file

A02 · Nimra Sabir

![Workspace recovery architecture](Architecture.png)

| Notebook section | Function | Input and output |
|---|---|---|
| 1 | newDemo, sampleSet, addSample | Create temporary Workspace and Quarantine folders, an inventory of SHA-256 fingerprints and an in-memory SQLite log. |
| 2 | scan, inspectFile | Read paths, sizes and file properties. Return a reason, eligibility, effort and score per file. Protect unverified files by default. |
| 3 and 5 | plan, preview | Use the effort budget to select the highest-scoring feasible subset. Display potential savings and retain a list of selectable names. |
| 4 and 6 | transfer | Match the HOLD command to the exact planned name. Recheck source and destination. Move one approved file and record the result. |
| 7 | transfer, history | Match RESTORE to a saved name, check its fingerprint and refuse an occupied original path. Display the event history. |
| 8 and 9 | metrics, runTests | Use separate synthetic workspaces for baseline comparisons and automated safety checks. |

## Course concepts

- **Agent and PEAS** — Sensors observe file properties in a controlled environment. Actions include recommending, refusing, moving and restoring. Performance measures include classification accuracy and blocked unsafe actions.
- **Logic** — A matching suffix alone cannot approve a file. For example, the folder rule protects `notes/thesis.tmp`.
- **Utility** — The planner balances potential KiB against rebuilding effort under the selected limit.

## Reproduce one round trip

Run the notebook with blank commands. Set the budget to 4 and rerun section 5. Enter `HOLD cache/thumb.tmp` in section 6. Run section 7 with `RESTORE cache/thumb.tmp`. Check the integrity result and clear both commands afterwards. Rerunning section 1 creates a fresh session.
