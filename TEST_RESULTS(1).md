# A02 test results

Nimra Sabir · Automated local verification with Python 3.12.16. Cells executed in order from SafeRecovery.ipynb. The Colab output supplied by Nimra also shows all 15 checks passing and the same classification results.

## Classification on 13 synthetic examples

| Method | Correct | Accuracy | Precision | Recall | False positives |
|---|---:|---:|---:|---:|---:|
| baseline | 10 / 13 | 76.9% | 62.5% | 100.0% | 3 |
| agent | 13 / 13 | 100.0% | 100.0% | 100.0% | 0 |

Baseline false positives included backup/results.cache, logs/current.log, notes/thesis.tmp. The comparison uses known fixtures before applying the effort budget.

## Safety and planning checks

All eight protected requests were refused. A separate HOLD and RESTORE round trip for cache/thumb.tmp at budget 4 preserved the original fingerprint.

| Check | Result |
|---|---|
| No budget, no moves | Pass |
| Budget 4 selects best pair | Pass |
| Preview does not move files | Pass |
| No approval | Pass |
| Wrong approval | Pass |
| Outside plan | Pass |
| Traversal refused | Pass |
| All protected files refused | Pass |
| Approved move | Pass |
| Restore | Pass |
| No overwrite | Pass |
| Changed file refused | Pass |
| Unknown file refused | Pass |
| Linked file protected | Pass |
| Protected contents intact | Pass |

To reproduce, run sections 1–9 with blank approval fields. Sections 8 and 9 create independent samples. These results apply only to this synthetic suite.

## Colab verification

[Section 8 output](PerformanceComparison.png) shows 10 of 13 correct for extension-only classification and 13 of 13 for the rules. Both methods found all five rebuildable samples. The difference lies in the three protected files incorrectly recommended by the baseline.

The Section 9 results above also transcribe the 15 True values visible in the student's Colab photo. The original photo is omitted from the public repository because it includes the browser address bar. These results cover the synthetic examples only.
