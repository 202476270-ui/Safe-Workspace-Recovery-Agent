# Technical decisions

A02 · Safe Local Workspace Recovery Agent · Nimra Sabir

| Decision | Alternative considered | Reason and trade-off |
|---|---|---|
| Create a private temporary workspace with 13 known samples | Scan an existing user folder | Known labels make mistakes measurable and avoid exposing personal files. The examples do not represent a real disk. |
| Require inventory membership, unchanged contents and a matching folder rule | Select by filename extension alone | A draft called `notes/thesis.tmp` must survive. The conservative policy also excludes legitimate generated files outside the inventory. |
| Compare all feasible subsets | Pick the biggest file first | The agent can trade size against rebuild effort. The search is exponential, so the implementation rejects more than 16 candidates. |
| Move one approved file to quarantine | Permanently remove candidates | A mistake can be reversed while the session exists. Moving a file on the same disk frees no space. |
| Keep the event log in memory with SQLite | Write a persistent database | Queries are simple and the demo leaves no permanent database. Resetting the runtime loses the history. |

## Why the plan changes

The score is potential KiB minus 25 times rebuild effort. The penalty is illustrative. With an effort budget of 2, the two cache files score 70 together. With 3, the report object alone scores 105. With 4, the report and thumbnail score 160. Safety checks happen before scoring, so a large protected file cannot win.
