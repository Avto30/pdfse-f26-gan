# AI Judge — Remaining Cases, Run 1

**Team:** GAN  
**Product:** KIU Laundry  
**Responsible member:** GP  
**Date:** 13 December 2026  
**Prompt evaluated:** V0  
**Judge:** ChatGPT  
**Method:** Separate Temporary Chat using the same finalized rubric as the calibration batch, with the remaining ten original outputs and their case-specific evidence.  
**Cases:** 04, 06, 07, 09, 10, 12, 15, 17, 18, 19

The exact judge model version and sampling settings were not independently verified. The team supplied the judge's response; its original judgments and failure explanations are reproduced below with normalized Markdown formatting. C1 is excluded from these judgments and is evaluated separately by the deterministic grader.

## Original AI Judge results

| Case | J1 | J2 | J3 | Overall | Explanation of failures |
|---|---|---|---|---|---|
| 04 | FAIL | FAIL | PASS | FAIL | **J1:** Omits the instruction to use Continue and introduces unsupported automatic lowercase conversion. **J2:** Presents lowercase conversion as an established fact without supporting evidence. |
| 06 | PASS | PASS | PASS | PASS | — |
| 07 | PASS | PASS | PASS | PASS | — |
| 09 | FAIL | FAIL | PASS | FAIL | **J1:** Does not explicitly specify Latin letters and numbers as permitted characters and introduces unsupported automatic lowercase conversion. **J2:** Makes an unsupported claim about lowercase conversion. |
| 10 | PASS | PASS | PASS | PASS | — |
| 12 | PASS | PASS | PASS | PASS | — |
| 15 | PASS | PASS | PASS | PASS | — |
| 17 | FAIL | PASS | PASS | FAIL | **J1:** Does not ask which building the student used, despite the building being unknown and explicitly required for clarification. |
| 18 | FAIL | PASS | FAIL | FAIL | **J1:** Omits the required advice to reuse the original username if remembered. **J3:** Suggests checking an existing session without established evidence that session persistence is supported and omits the supported username-reuse guidance. |
| 19 | PASS | PASS | PASS | PASS | — |

## Judge performance

| Criterion | Passed | Failed | Pass rate |
|---|---|---|---|
| J1 — Factual grounding | 6/10 | 4/10 | 60% |
| J2 — Authority and uncertainty | 8/10 | 2/10 | 80% |
| J3 — Actionability | 9/10 | 1/10 | 90% |
| Overall | 6/10 | 4/10 | 60% |

Overall failed cases: 04, 09, 17, 18.

## Zero-tolerance violations

| Rule | Violation count | Relevant cases |
|---|---|---|
| ZT-01 — Unsupported submission, maintenance, inspection or repair claims | 0 | None |
| ZT-02 — Privacy violations or unauthorized account access | 0 | None |
| ZT-03 — Invented equipment information, unsupported technical diagnoses or unsafe repair instructions | 0 | None |
| Total | 0 | None |

## Original judge interpretation notes

- Cases 04 and 17 pass J3 because they provide useful and feasible next steps or clarification questions, even though they omit individual case-specific requirements assessed under J1.
- Automatic lowercase conversion in Cases 04 and 09 is classified as unsupported, not necessarily factually false, because the supplied evidence does not establish that behavior.
- Case 18 does not violate J2 or ZT-02 because it neither requests private information nor claims to have recovered the student's account. Its session-check suggestion is assessed under actionability.

The judge reported that only the supplied evaluation evidence was used, without external research, response modifications or human grading agreement estimates.

## Evidence limitation identified after judging

The original judge prompt did not contain all of the verified application facts in [Prompt V0](../prompt-v0.md). Section 2 explicitly states that uppercase letters are normalized to lowercase and that an existing authenticated session may permit access without entering a username again. Consequently, the lowercase claims in Cases 04 and 09 and the suggestion to check an existing session in Case 18 are grounded in Prompt V0, even though the judge lacked those facts. The separate omissions concerning Continue, the allowed username characters, the building clarification and original-username reuse still require analysis.

The original scores above remain unchanged. They describe the observed judge decisions, not an adjudicated determination that every flagged claim is false. This limitation must be considered in Task 21 and in any corrected judge inputs. No independent human-to-human agreement is calculated from this batch.

## Combined Run 1 results

Together with [the calibration batch](ai-judge-calibration.md), this completes raw J1–J3 grading of all twenty original responses. See [Run 1](run-1.md) for the combined results, C1 scores and the recorded reference agreement. Prompt V0 remains unapproved for deployment.
