# Automated Factual Grounding Check — Results

**Team:** GAN
**Date:** 2 January 2027
**Owner:** AG
**Environment:** Windows / Python 3.14.11
**Status:** Completed

## Motivation

Following the M2 feedback, the team extended
automated evaluation beyond output-format validation.

The original C1 check validates response structure.
The new C2 check verifies specific factual selections
against the documented evaluation cases.

## Implementation

- [C2 implementation](../factual-checks.py)
- [Original C1 implementation](../checks.py)
- [Evaluation set](../eval-set.md)
- [Run 2 outputs](run-2-outputs.json)

C2 checks the expected building, equipment type,
machine identifier and problem category for
Cases 06 and 16.

## Self-test results

| Test | Expected | Actual |
|---|---|---|
| Correct dryer selections | PASS | PASS |
| Incorrect dryer identifier | FAIL | FAIL |
| Incorrect building | FAIL | FAIL |
| Incorrect problem category | FAIL | FAIL |
| Correct washer selections | PASS | PASS |
| Incorrect washer identifier | FAIL | FAIL |

All six synthetic responses passed C1 formatting.

**Self-test result: 6/6 (100%).**

The tests demonstrate that valid formatting alone
does not guarantee factual correctness.

## Evaluation against existing Run 2 outputs

| Case | C2 result | Reason |
|---|---|---|
| 06 | PASS | Expected reporting selections found |
| 16 | PASS | Expected reporting selections found |

**C2 result: 2/2 covered cases passed.**

## Reproduction

Run from the repository root:

    python 03-build/evals/factual-checks.py --self-test

    python 03-build/evals/factual-checks.py 03-build/evals/results/run-2-outputs.json

## Limitations

C2 covers two of the twenty evaluation cases.
It checks expected factual terms and identifiers,
not complete semantic correctness.

It does not detect every unsupported claim,
contradiction, privacy violation or safety issue.

Human and AI-judge checks remain necessary.

The original evaluation results remain unchanged.
The unresolved Case 03 failure requires separate
corrective retesting.

## Conclusion

The automated evaluation now includes a targeted
factual grounding check alongside format validation.

Both covered Run 2 responses passed C2.
The AI Reporting Guide remains unapproved for
production deployment.
