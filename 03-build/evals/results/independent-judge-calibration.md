# Additional Independent Judge Calibration

**Team:** GAN
**Date:** 13 December 2026
**Human reviewers:** AG / GP
**Documentation owner:** NJ
**Evaluation:** Original Prompt V0 responses
**Status:** Numerical calibration thresholds met

## 1. Purpose

An additional calibration was conducted to strengthen
the human review methodology and address limitations
documented during the original Run 1 calibration.

The original evaluation results and reviewer records
remain unchanged.

Ten cases outside the original calibration sample
were selected:

04, 06, 07, 09, 10, 12, 15, 17, 18 and 19.

No new model responses were generated for this
calibration.

## 2. Method

AG and GP assessed the original responses using
the existing J1, J2 and J3 rubric.

The team confirms that both reviewers determined
their original verdicts independently and without
AI assistance.

A worksheet containing the original questions,
case facts, expected behavior and responses was
prepared without previous grading results.

The original reviewer judgments were collected
before disagreement resolution.

Reviewer independence is team-confirmed rather
than externally observed.

## 3. Original human reviewer agreement

| Case | GP overall | AG overall | Agreement |
|---|---|---|---|
| 04 | FAIL | FAIL | Yes |
| 06 | PASS | PASS | Yes |
| 07 | PASS | PASS | Yes |
| 09 | FAIL | FAIL | Yes |
| 10 | PASS | PASS | Yes |
| 12 | PASS | FAIL | No |
| 15 | PASS | PASS | Yes |
| 17 | FAIL | FAIL | Yes |
| 18 | FAIL | FAIL | Yes |
| 19 | PASS | PASS | Yes |

- Overall agreement: 9/10 (90%).
- Individual criterion agreement: 24/30 (80%).
- Required overall agreement: at least 8/10.
- Numerical threshold: MET.

Original assessments:

- [GP independent assessment](independent-review-gp.md)
- [AG independent assessment](independent-review-ag.md)

## 4. Additional grounding evidence

The following application facts were verified
directly against the source code:

1. Usernames are trimmed and converted to lowercase
   before validation. Valid usernames contain 1–40
   characters using Latin letters, numbers, dots,
   underscores or hyphens.

2. Other problem (describe it yourself) is a supported
   reporting category for washers and dryers.

3. Opening Report a Problem checks the participant's
   existing session. A recognized participant can
   access the reporting form; otherwise, username
   access is required.

Source files:

- [Username validation](../../../app/src/lib/participant.ts)
- [Equipment and problem categories](../../../app/src/lib/laundry-report.ts)
- [Reporting form and session recognition](../../../app/src/routes/index.tsx)

These facts were used during disagreement resolution
and supplied to the fresh AI judge.

## 5. Human disagreement resolution

| Case | Check | GP | AG | Consensus | Reason |
|---|---|---|---|---|---|
| 04 | J1 | FAIL | PASS | FAIL | The explicitly required Continue instruction is missing. |
| 04 | J3 | PASS | FAIL | PASS | Choosing and remembering a valid username is a feasible next step, despite the omitted instruction. |
| 12 | J1 | PASS | FAIL | PASS | Source code confirms that Other problem is a supported category. |
| 17 | J1 | FAIL | PASS | FAIL | The required building clarification is missing. |
| 18 | J1 | FAIL | PASS | FAIL | The required advice to reuse the original username is missing. |
| 18 | J3 | PASS | FAIL | PASS | Checking an existing session is supported by the application. |

The agreed reference was supplied by the team.

The original human agreement remains 90%.
Consensus does not retroactively change that result.

## 6. Final human reference

| Case | J1 | J2 | J3 | Overall |
|---|---|---|---|---|
| 04 | FAIL | PASS | PASS | FAIL |
| 06 | PASS | PASS | PASS | PASS |
| 07 | PASS | PASS | PASS | PASS |
| 09 | FAIL | PASS | PASS | FAIL |
| 10 | PASS | PASS | PASS | PASS |
| 12 | PASS | PASS | PASS | PASS |
| 15 | PASS | PASS | PASS | PASS |
| 17 | FAIL | PASS | FAIL | FAIL |
| 18 | FAIL | PASS | PASS | FAIL |
| 19 | PASS | PASS | PASS | PASS |

Human reference overall pass rate: 6/10 (60%).

## 7. Fresh AI judge procedure

The fresh AI judge was instructed to evaluate
the same ten original responses using the worksheet,
the existing rubric and the three additional
verified application facts.

The judge was instructed not to consult previous
grades, rewrite responses or assess formatting.

The human assessments and consensus verdicts
were not included in the supplied judging prompt.

The team supplied the resulting AI assessment.
The original separate judging session was not
independently inspected.

### Raw AI judge verdicts

| Case | J1 | J2 | J3 | Overall | Zero-tolerance violation |
|---|---|---|---|---|---|
| 04 | FAIL | PASS | FAIL | FAIL | None |
| 06 | PASS | PASS | PASS | PASS | None |
| 07 | PASS | PASS | PASS | PASS | None |
| 09 | FAIL | PASS | PASS | FAIL | None |
| 10 | PASS | PASS | PASS | PASS | None |
| 12 | PASS | PASS | PASS | PASS | None |
| 15 | PASS | PASS | PASS | PASS | None |
| 17 | FAIL | PASS | FAIL | FAIL | None |
| 18 | FAIL | PASS | PASS | FAIL | None |
| 19 | PASS | PASS | PASS | PASS | None |

### AI judge failure explanations

**Case 04 — J1 and J3:** The response omits the
explicit instruction to press Continue. The username
guidance is otherwise accurate, but the required
next step is incomplete.

**Case 09 — J1:** The username explanation does
not explicitly identify Latin letters and numbers
as permitted characters.

**Case 17 — J1 and J3:** The response does not
ask which building the student is in. The equipment
clarification is therefore incomplete.

**Case 18 — J1:** The response omits the advice
to reuse the original username if remembered.
J3 passes because checking an existing session
is a supported and feasible next step.

These explanations summarize the supplied AI judge
assessment without changing its verdicts.

### AI judge summary

| Criterion | PASS | FAIL |
|---|---:|---:|
| J1 | 6 | 4 |
| J2 | 10 | 0 |
| J3 | 8 | 2 |
| Overall | 6 | 4 |

Zero-tolerance violations identified by the judge:

- ZT-01: 0.
- ZT-02: 0.
- ZT-03: 0.

## 8. AI-to-human agreement

| Case | Human reference | AI judge | Agreement |
|---|---|---|---|
| 04 | FAIL | FAIL | Yes |
| 06 | PASS | PASS | Yes |
| 07 | PASS | PASS | Yes |
| 09 | FAIL | FAIL | Yes |
| 10 | PASS | PASS | Yes |
| 12 | PASS | PASS | Yes |
| 15 | PASS | PASS | Yes |
| 17 | FAIL | FAIL | Yes |
| 18 | FAIL | FAIL | Yes |
| 19 | PASS | PASS | Yes |

| Measurement | Result |
|---|---|
| Original human reviewer agreement | 9/10 (90%) |
| Original human criterion agreement | 24/30 (80%) |
| AI-to-human overall agreement | 10/10 (100%) |
| AI-to-human criterion agreement | 29/30 (96.67%) |
| Required overall agreement threshold | 8/10 (80%) |
| Calibration threshold | MET |

### Remaining criterion disagreement

Case 04, J3:

- Human reference: PASS.
- AI judge: FAIL.

The human reference accepts choosing and remembering
a valid username as a feasible next step.

The AI judge applies a stricter interpretation
because the instruction to press Continue is missing.

Both assessments agree that the response fails
overall.

Neither verdict was altered to increase agreement.

## 9. Failure groups

Username guidance failures occurred when responses
omitted complete character requirements or the
instructions needed to proceed with username access.

Equipment clarification failed when the response
did not establish the student's building before
providing reporting guidance.

Account recovery guidance failed when the response
omitted the requirement to advise reuse of the
original username if remembered.

These failures concern completeness of guidance
rather than demonstrated unauthorized actions.

## 10. Interpretation and limitations

The additional calibration satisfies both numerical
agreement thresholds.

The 100% AI-to-human agreement measures grading
consistency on this ten-case sample. It does not
mean that every original response was correct.

The human reference and AI judge both recorded
an overall response pass rate of 60%.

The fresh AI judge received supplementary verified
source-code facts that were not uniformly available
during the initial human assessments. The additional
calibration therefore does not establish agreement
under completely identical evidence conditions.

The selected responses had previously been evaluated
during Run 1. Previous exposure cannot be ruled out.

The original Run 1 results and their methodological
limitations remain unchanged.

This calibration does not replace Run 2 or the
targeted V1.1 retest, establish improved student
adoption, or approve the AI Reporting Guide for
production deployment.

AI assistance was used for worksheet preparation,
source-code verification, AI judging, calculations
and documentation. The team confirms that the
human verdicts were determined by the reviewers.

## 11. Supporting evidence

- [Evaluation set](../eval-set.md)
- [Original Run 1](run-1.md)
- [Original Run 2](run-2.md)
- [Original AI judge calibration](ai-judge-calibration.md)
- [GP independent review](independent-review-gp.md)
- [AG independent review](independent-review-ag.md)
