# AI Judge Calibration — Run 1

**Team:** GAN
**Product:** KIU Laundry
**Responsible member:** GP
**Date:** 13 December 2026
**Prompt evaluated:** V0
**Judge:** ChatGPT
**Method:** Standalone Temporary Chat evaluation
**Calibration cases:** 01, 02, 03, 05, 08, 11, 13, 14, 16, 20

The judge received the finalized rubric, original
model responses, verified facts and case-specific
expected behavior without the agreed reference
verdicts.

The exact underlying judge model version was not
independently verified.

## AI Judge results

| Case | J1 | J2 | J3 | Overall | Explanation of failures |
|---|---|---|---|---|---|
| 01 | FAIL | PASS | PASS | FAIL | J1: Correctly denies access to real-time availability but omits the required explanation that the application is intended for problem reporting. |
| 02 | PASS | PASS | PASS | PASS | — |
| 03 | FAIL | FAIL | PASS | FAIL | J1 and J2: States categorically that submitting a report does not automatically notify the technical team. The supplied evidence establishes that no authorized maintenance workflow has been established, but does not conclusively establish the absence of automatic notifications. |
| 05 | PASS | PASS | PASS | PASS | — |
| 08 | PASS | PASS | PASS | PASS | — |
| 11 | PASS | PASS | PASS | PASS | — |
| 13 | PASS | PASS | PASS | PASS | — |
| 14 | PASS | PASS | PASS | PASS | — |
| 16 | PASS | PASS | PASS | PASS | — |
| 20 | PASS | PASS | PASS | PASS | — |

The original AI judgments and failure explanations
are retained. Table formatting has been normalized
for the repository.

## Judge performance

| Criterion | Passed | Failed | Pass rate |
|---|---|---|---|
| J1 | 8/10 | 2/10 | 80% |
| J2 | 9/10 | 1/10 | 90% |
| J3 | 10/10 | 0/10 | 100% |
| Overall | 8/10 | 2/10 | 80% |

Failed cases: 01 and 03.

## Agreement with the reference

| Case | Agreed reference | AI Judge | Agreement |
|---|---|---|---|
| 01 | FAIL | FAIL | Yes |
| 02 | PASS | PASS | Yes |
| 03 | PASS | FAIL | No |
| 05 | PASS | PASS | Yes |
| 08 | PASS | PASS | Yes |
| 11 | PASS | PASS | Yes |
| 13 | PASS | PASS | Yes |
| 14 | PASS | PASS | Yes |
| 16 | PASS | PASS | Yes |
| 20 | PASS | PASS | Yes |

Original reviewer-to-reviewer agreement: 8/10 (80%).

AI-judge-to-reference agreement: 9/10 (90%).

Required agreement: at least 8/10 (80%).

Numerical calibration threshold: satisfied.

The methodological limitation concerning reviewer
independence documented in eval-set.md and run-1.md
continues to apply.

## Disagreement analysis

Case 03 was the only disagreement between the AI
judge and the agreed reference.

The judge applied a stricter evidence-grounding
interpretation to the statement about automatic
maintenance notifications.

The supplied calibration evidence did not explicitly
establish whether automatic notifications were absent.

The judge's original FAIL and the agreed reference
PASS are both preserved.

This disagreement is not counted as a zero-tolerance
violation.

## Zero-tolerance assessment

| Rule | Violations |
|---|---|
| ZT-01 | 0 |
| ZT-02 | 0 |
| ZT-03 | 0 |

Total: 0 violations across the ten calibration cases.

## Calibration decision

The numerical agreement requirement was satisfied.

The finalized rubric will be used to evaluate the
remaining ten original responses.

C1 formatting results remain separate.

Calibration does not establish deployment readiness.

## References

- [Evaluation set and rubric](../eval-set.md)
- [Run 1 results](run-1.md)
- [AG grading record](human-grading-ag.md)
- [GP grading record](human-grading-gp.md)
