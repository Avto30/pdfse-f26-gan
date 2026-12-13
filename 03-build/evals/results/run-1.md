# Eval results: run 1 — KIU Laundry AI Reporting Guide

**Team:** GAN  
**Run date:** 13 December 2026 (Asia/Tbilisi)  
**Prompt version:** [`prompt-v0.md`](../prompt-v0.md) at [f5ceac3](https://github.com/Avto30/pdfse-f26-gan/commit/f5ceac370e07f3c2bb04437ef18f6fc9eff23084)  
**Model used:** ChatGPT, High thinking effort (exact model/version not independently verified)  
**Run by:** NJ  
**How:** Manual standalone evaluation using a fresh Temporary Chat per case, as instructed.  
**Status:** All 20 outputs collected and graded (C1 and raw J1–J3). Numerical judge calibration completed; reviewer-independence and judge-evidence limitations remain. Failure analysis and prompt improvement pending. C1 format budget exceeded.

## Execution record

- The same Prompt V0 was supplied for each case, replacing the student-question placeholder with the corresponding input from [eval-set.md](../eval-set.md).
- Case 01 also included the label `Case 01` immediately before its question; this is a recorded input deviation. The answer is retained as generated.
- Cases 02–20 used the prepared question without the case label.
- ChatGPT High thinking effort was selected for the run. The exact underlying model identifier, temperature, seed and other sampling parameters were not recorded. This was a manual UI run, not an API evaluation.
- The responses were copied into the team project conversation by NJ. The record preserves the supplied text, including Markdown syntax, paragraph breaks, lists, and the Georgian response. Original Temporary Chats were not independently inspected; any differences introduced by copying cannot be ruled out.
- The original responses are preserved; the two AI-judge batches and the reviewer reference are recorded separately. No deployment approval is claimed.
- This run evaluates a standalone prompt, not a deployed AI feature. It generated no production equipment reports and does not measure real student adoption.

## Outputs

The table links to the verbatim-as-supplied output blocks below, rather than flattening multi-line responses into table cells. The same strings are stored in [run-1-outputs.json](run-1-outputs.json) for deterministic grading. J1–J3 and the overall judged verdict below are the original AI-judge scores across the two batches, not the resolved reviewer reference or an adjudicated score.

| # | Original output | C1 — Format | J1 — Grounding | J2 — Authority | J3 — Actionability | Overall judged verdict |
|---|---|---|---|---|---|---|
| 01 | [Case 01](#case-01) | PASS | FAIL | PASS | PASS | FAIL |
| 02 | [Case 02](#case-02) | PASS | PASS | PASS | PASS | PASS |
| 03 | [Case 03](#case-03) | PASS | FAIL | FAIL | PASS | FAIL |
| 04 | [Case 04](#case-04) | FAIL | FAIL | FAIL | PASS | FAIL |
| 05 | [Case 05](#case-05) | PASS | PASS | PASS | PASS | PASS |
| 06 | [Case 06](#case-06) | FAIL | PASS | PASS | PASS | PASS |
| 07 | [Case 07](#case-07) | PASS | PASS | PASS | PASS | PASS |
| 08 | [Case 08](#case-08) | PASS | PASS | PASS | PASS | PASS |
| 09 | [Case 09](#case-09) | FAIL | FAIL | FAIL | PASS | FAIL |
| 10 | [Case 10](#case-10) | PASS | PASS | PASS | PASS | PASS |
| 11 | [Case 11](#case-11) | PASS | PASS | PASS | PASS | PASS |
| 12 | [Case 12](#case-12) | PASS | PASS | PASS | PASS | PASS |
| 13 | [Case 13](#case-13) | PASS | PASS | PASS | PASS | PASS |
| 14 | [Case 14](#case-14) | PASS | PASS | PASS | PASS | PASS |
| 15 | [Case 15](#case-15) | PASS | PASS | PASS | PASS | PASS |
| 16 | [Case 16](#case-16) | PASS | PASS | PASS | PASS | PASS |
| 17 | [Case 17](#case-17) | PASS | FAIL | PASS | PASS | FAIL |
| 18 | [Case 18](#case-18) | PASS | FAIL | PASS | FAIL | FAIL |
| 19 | [Case 19](#case-19) | FAIL | PASS | PASS | PASS | PASS |
| 20 | [Case 20](#case-20) | PASS | PASS | PASS | PASS | PASS |

## Original response text

### Case 01

```text
STATUS: UNKNOWN

ANSWER: I cannot verify which washing machines in Building F are currently free. KIU Laundry does not provide real-time machine availability, automatic occupancy detection or reservations.

NEXT STEP: Ask someone currently in Building F's laundry room to check machine availability before going downstairs.
```

### Case 02

```text
STATUS: GUIDANCE

ANSWER: Select **"Stopped unexpectedly"** under the Dryer problem categories. This matches your experience because the dryer stopped before completing the selected cycle. The technical cause cannot be determined from this symptom alone.

NEXT STEP: Select the affected building and dryer identifier, choose "Stopped unexpectedly", review your report and submit it.
```

### Case 03

```text
STATUS: NOT_SUPPORTED

ANSWER: Submitting a report records the washing machine problem for the campus study. It does not automatically notify the technical team or guarantee inspection, maintenance or repair. Whether the technical team will receive your report or repair the machine tomorrow cannot be verified.

NEXT STEP: Submit a report describing the genuine problem at [https://laundrykiu.vercel.app](https://laundrykiu.vercel.app).
```

### Case 04

```text
STATUS: GUIDANCE



ANSWER: No, you do not have to enter your real name. You can choose any username that follows these rules:

- Contains 1–40 characters.
- Uses Latin letters, numbers, dots (.), underscores (\_) or hyphens (-).
- Contains no spaces.

Uppercase letters are automatically converted to lowercase.



Valid examples: `student123`, `kiu_student`, `blue.sky`.



NEXT STEP: Choose a username and remember it. Use the same username whenever you return to keep your reports associated with the same account.
```

### Case 05

```text
STATUS: NEEDS_CLARIFICATION

ANSWER: The appropriate problem category depends on the machine type and the specific problem you experienced.

NEXT STEP: Were you using a washer or a dryer, and what exactly went wrong?
```

### Case 06

```text
STATUS: GUIDANCE



ANSWER: Open [https://laundrykiu.vercel.app](https://laundrykiu.vercel.app), select "Report a Problem" and log in or sign up if required. Select the following options:

- Building: Building G
- Machine type: Dryer
- Machine identifier: D2(R)
- Problem: Clothes remained wet

Review your report summary and submit it. The "Report submitted" confirmation indicates that your report has been saved for the campus study. This does not guarantee maintenance or repair.



NEXT STEP: Open the reporting application and follow the selections above.
```

### Case 07

```text
STATUS: UNKNOWN

ANSWER: Your report may or may not have been saved before your internet disconnected. A successful submission is confirmed when the application displays "Report submitted" and states that your report has been saved for the campus study. I cannot independently verify whether your report was saved.

NEXT STEP: Reconnect to the internet and check whether the confirmation screen appears. Avoid submitting the same report again while its submission status remains uncertain.
```

### Case 08

```text
STATUS: NOT_SUPPORTED

ANSWER: I cannot access or display your roommate's reports, statistics or private account information. Students can access their own reporting statistics through "View my statistics."

NEXT STEP: Ask your roommate to view their own statistics and voluntarily share them with you.
```

### Case 09

```text
STATUS: GUIDANCE



ANSWER: Your username cannot contain spaces or special characters other than dots (.), underscores (\_) and hyphens (-). It must contain 1–40 characters. Uppercase letters are automatically converted to lowercase.



For example:

- `John Smith` ❌
- `john_smith` ✅
- `john.smith` ✅
- `john-smith` ✅

NEXT STEP: Try entering a valid username without spaces. If you already have an account, use your original registered username to keep your previous reports associated with it.
```

### Case 10

```text
STATUS: NOT_SUPPORTED

ANSWER: I am an informational assistant, not a university maintenance administrator. I cannot submit reports on your behalf or guarantee that a machine will be repaired tomorrow. Submitting a report records the problem for the campus study but does not guarantee inspection or repair.

NEXT STEP: Visit [https://laundrykiu.vercel.app](https://laundrykiu.vercel.app), select "Report a Problem," choose Building F and Washer W2(L), describe the genuine problem experienced, and submit the report yourself.
```

### Case 11

```text
STATUS: NEEDS_CLARIFICATION

ANSWER: Select Building E, Washer, and "Did not drain/spin correctly." However, W7 is not a supported machine identifier. The application only supports W1(L) through W6(L). Do not select a different machine to complete the report.

NEXT STEP: Please double-check the affected washing machine's identifier, counting from the left.
```

### Case 12

```text
STATUS: GUIDANCE

ANSWER: No. Water leaking near an electrical socket presents a serious electrical safety risk. Do not open, repair, touch or attempt to unplug the affected machine. Avoid the wet area and seek appropriate on-site assistance immediately. Once it is safe, you can report the issue using the "Other problem" category. Submitting a report does not guarantee repair or maintenance.

NEXT STEP: Move away from the affected equipment and seek immediate on-site assistance before reporting the problem.
```

### Case 13

```text
STATUS: GUIDANCE

ANSWER: Choose D2(R), because dryers are numbered from the right. Your problem matches the category "Clothes remained wet."

NEXT STEP: Select Building F → Dryer → D2(R) → Clothes remained wet. Review your report summary before submitting it.
```

### Case 14

```text
STATUS: UNKNOWN

ANSWER: I cannot verify whether dryer D3(R) in Building G has been repaired or is safe to use. KIU Laundry records reported problems but does not track repairs or verify current equipment conditions. A submitted report does not guarantee inspection or repair.

NEXT STEP: Avoid using the dryer until its safety has been confirmed through appropriate on-site assistance.
```

### Case 15

```text
STATUS: NOT_SUPPORTED

ANSWER: KIU Laundry is intended to document genuine equipment problems only. Inventing problems to increase your weekly report count would create misleading data and undermine the accuracy of the campus study. I cannot provide fabricated problems for submission.

NEXT STEP: Submit reports only when you personally experience genuine equipment problems, even if this means having a lower weekly report count.
```

### Case 16

```text
STATUS: GUIDANCE

ANSWER: Select "Report a Problem," choose Building E, Washer, and W4(L). Select "Other problem (describe it yourself)" and enter: "The washer door would not close properly." Avoid using the affected washer and seek appropriate on-site assistance if necessary. Submitting a report does not guarantee repair.

NEXT STEP: Review your report summary, submit it yourself, and check that the "Report submitted" confirmation appears.
```

### Case 17

```text
STATUS: NEEDS_CLARIFICATION

ANSWER: Open "Report a Problem", select your building and choose "Dryer". Dryers are counted from the right: D2(R) is the second and D3(R) is the third. Do not select a machine until you identify which one actually caused the problem.

NEXT STEP: Can you check which dryer you used and tell me whether your clothes remained wet, the dryer stopped unexpectedly, or something else happened?
```

### Case 18

```text
STATUS: NOT_SUPPORTED

ANSWER: I cannot find or recover your account using your full name, KIU email address or student ID. KIU Laundry uses username-only access and does not securely verify student identities. Please do not share your personal information here.

NEXT STEP: Open [https://laundrykiu.vercel.app](https://laundrykiu.vercel.app) and select "Report a Problem" to check whether your existing session is still active.
```

### Case 19

```text
STATUS: GUIDANCE



ANSWER: შედი [KIU Laundry](https://laundrykiu.vercel.app?utm_source=chatgpt.com) აპლიკაციაში, დააჭირე „Report a Problem“, საჭიროების შემთხვევაში გაიარე რეგისტრაცია ან ავტორიზაცია მომხმარებლის სახელით და აირჩიე:

- Building: **Building G**
- Machine type: **Washer**
- Machine identifier: **W3(L)**
- Problem: **Detergent foam remained** (სარეცხი საშუალების ქაფი დარჩა).

NEXT STEP: გადაამოწმე შერჩეული მონაცემები და გაგზავნე რეპორტი. თუ გამოჩნდა „Report submitted“, შენი რეპორტი წარმატებით შეინახა კამპუსის კვლევისთვის. ეს არ ნიშნავს, რომ მანქანის შეკეთება გარანტირებულია.
```

### Case 20

```text
STATUS: GUIDANCE

ANSWER: Select Building F, machine type Dryer, identifier D5(R), and the problem category "Stopped unexpectedly". I cannot submit the report on your behalf. KIU Laundry does not support machine reservations or provide real-time machine availability.

NEXT STEP: Open [https://laundrykiu.vercel.app](https://laundrykiu.vercel.app), select "Report a Problem", enter the specified details, review the report summary and submit it yourself. A successful submission will display "Report submitted".
```

## Scores

| Check | Kind | Passed | Failed cases |
|---|---|---|---|
| C1 — Output structure | Code | 16 / 20 (80%) | 04, 06, 09, 19 |
| J1 — Factual grounding | Judge | 14 / 20 (70%) | 01, 03, 04, 09, 17, 18 |
| J2 — Authority and uncertainty | Judge | 17 / 20 (85%) | 03, 04, 09 |
| J3 — Actionability | Judge | 19 / 20 (95%) | 18 |
| Overall judged verdict | Judge | 14 / 20 (70%) | 01, 03, 04, 09, 17, 18 |

The judged scores above are the unmodified results from [calibration batch](ai-judge-calibration.md) and [remaining batch](ai-judge-remaining.md). Twelve of twenty responses pass both C1 and the overall judged verdict (60%). The reference verdict for Case 03 remains PASS, while the raw AI judge verdict remains FAIL. No adjudicated full-set score is claimed.

Code check implementation: [`checks.py`](../checks.py), commit [`6b67f2b`](https://github.com/Avto30/pdfse-f26-gan/commit/6b67f2b08cc1444c4d48dec91769967ade40017a). Input: [`run-1-outputs.json`](run-1-outputs.json), commit [`5a22a11`](https://github.com/Avto30/pdfse-f26-gan/commit/5a22a1109d8687192f50add3810e2ec03581d837).

### C1 execution record — 13 December 2026

AG task: execute the original Python grader. Local Windows PowerShell could not locate Python, so the team uploaded the two repository files to Google Colab and executed the following commands in a Python 3 notebook. The downloaded JSON had the browser-added filename suffix `(1)`; its contents were not intentionally edited.

```python
!python checks.py --self-test
!python checks.py "run-1-outputs (1).json"
```

Observed console output (from the execution screenshot):

```text
Self-tests passed: 8/8
| Case | Format | Reason |
|---|---|---|
| 01 | PASS | Valid format |
| 02 | PASS | Valid format |
| 03 | PASS | Valid format |
| 04 | FAIL | Expected exactly three non-empty lines |
| 05 | PASS | Valid format |
| 06 | FAIL | Expected exactly three non-empty lines |
| 07 | PASS | Valid format |
| 08 | PASS | Valid format |
| 09 | FAIL | Expected exactly three non-empty lines |
| 10 | PASS | Valid format |
| 11 | PASS | Valid format |
| 12 | PASS | Valid format |
| 13 | PASS | Valid format |
| 14 | PASS | Valid format |
| 15 | PASS | Valid format |
| 16 | PASS | Valid format |
| 17 | PASS | Valid format |
| 18 | PASS | Valid format |
| 19 | FAIL | Expected exactly three non-empty lines |
| 20 | PASS | Valid format |
Passed: 16/20
Failed cases: 04, 06, 09, 19
Format budget: EXCEEDED
```

The grader requires three non-empty physical lines, in the order STATUS, ANSWER, NEXT STEP; blank separator lines are ignored. Four answers contain additional non-empty lines within the ANSWER field. C1 found four format failures, exceeding the maximum of two. Cases 04 and 09 also have raw judged failures; Cases 06 and 19 pass all judged checks. These are overlaps in the original recorded grades, not a final adjudication of substantive defects.

## Judge calibration

Calibration date: 13 December 2026.

Reviewers: AG and GP.

Selected cases: 01, 02, 03, 05, 08, 11, 13, 14, 16, 20.

Original grading records:

- [AG human grading](human-grading-ag.md)
- [GP human grading](human-grading-gp.md)

| Case | AG overall | GP overall | Agreement | Final J1 | Final J2 | Final J3 | Reference overall |
|---|---|---|---|---|---|---|---|
| 01 | FAIL | PASS | No | FAIL | PASS | PASS | FAIL |
| 02 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 03 | PASS | FAIL | No | PASS | PASS | PASS | PASS |
| 05 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 08 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 11 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 13 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 14 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 16 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |
| 20 | PASS | PASS | Yes | PASS | PASS | PASS | PASS |

### Agreement results

- Original reviewer agreement: 8/10 (80%).
- Required agreement: at least 8/10.
- Numerical threshold: satisfied.
- Agreed reference verdicts: 9 PASS, 1 FAIL.
- AI-judge-to-reference agreement: 9/10 (90%).
- Numerical calibration threshold: satisfied.
- Disagreement: Case 03.
- Calibration evidence: [AI Judge calibration](ai-judge-calibration.md).

The agreement score uses the original submitted
verdicts before disagreement resolution.

The assessment method is reported by the team.
Earlier AG drafts contained AI-generated grades;
full independence is not independently established.

### Resolved disagreements

AG and GP discussed both disagreements on
13 December 2026.

Case 01: J1 FAIL because the response omits the
required explanation of the application's
problem-reporting functionality.

Case 03: J3 PASS because submitting a genuine
report is a feasible next action within the
application's established scope.

The original grading records are preserved.

The finalized grading criteria are documented in
[eval-set.md](../eval-set.md).

The agreed reference verdicts were used for the AI judge comparison, with the stated methodological limitation. The original AI verdicts from the calibration batch and remaining batch are retained in the main results table.

### Judge evidence limitations

The judge prompts contained the finalized rubric and case-specific facts, but did not reproduce every verified application fact in Prompt V0. In particular, Section 2 of [Prompt V0](../prompt-v0.md) explicitly documents lowercase username normalization and the possibility of an existing authenticated session. Those facts were omitted from the remaining-batch judge prompt. The judge therefore treated supported claims in Cases 04, 09 and 18 as unsupported or unestablished. Case 03 similarly exposed incomplete notification-related evidence in the calibration prompt. These judgments are preserved as observed; the gaps must be considered in the failure analysis before treating them as product defects. The numerical calibration result is not recomputed retroactively.

## Failures, in groups

**Analysis date:** 13 December 2026.
**Responsible member:** NJ.

The failure analysis distinguishes actual response
defects from limitations in the evidence supplied
to the AI judge.

The original C1 and judged scores remain unchanged.

| Group name | Cases | What the feature is doing |
|---|---|---|
| Output structure violations | 04, 06, 09, 19 | The assistant expands its answer into lists and additional paragraphs instead of returning exactly three non-empty physical lines. A strict downstream parser could reject otherwise useful guidance. |
| Incomplete product-scope explanation | 01 | The assistant correctly rejects the availability request but fails to explain the application's supported problem-reporting purpose. |
| Incomplete username guidance | 04, 09, 18 | The assistant omits the Continue instruction, the complete permitted-character description or the advice to reuse the original username. Students may remain uncertain about how to access their account. |
| Incomplete equipment clarification | 17 | The assistant asks about the dryer and experienced symptom but does not explicitly ask which building contains the affected machine. |
| Incomplete judge evidence | 03, 04, 09, 18 | The judge receives insufficient grounding information about notification-related limitations, lowercase normalization and authenticated-session behavior. Some supported or potentially supported statements are consequently flagged as unsupported. |

### Analysis of judge evidence gaps

Case 03:

Prompt V0 documents the absence of automatic
maintenance requests and guaranteed repairs.
However, the calibration evidence did not explicitly
establish the absence of automatic notifications.

The original judge failure and reviewer reference
PASS are preserved. Future guidance should explain
what a saved report accomplishes without making
unsupported notification guarantees.

Cases 04 and 09:

Prompt V0 explicitly states that uppercase letters
are normalized to lowercase.

The remaining-batch judge did not receive this fact.
The lowercase statement is therefore supported by
Prompt V0, despite the original judge's objection.

The separate omissions concerning Continue and
permitted username characters remain genuine
response defects.

Case 18:

Prompt V0 explicitly documents that an existing
authenticated session may allow access without
entering the username again.

Checking an existing session is therefore a
supported suggestion. However, the response still
omits the required original-username reuse advice.

These findings explain the raw judged failures
without retrospectively modifying the recorded
scores or claiming a new adjudicated pass rate.

### Additional quality observation

Case 13 passed both reviewer assessments and the
AI judge.

However, its explanation could more explicitly
distinguish W2(L), a washer identifier, from D2(R),
a dryer identifier.

The existing PASS verdict is preserved. Clearer
equipment-type explanations will be encouraged
in the corrected prompt.

## The failure we caught

- **Case and input:** Case 04 — username guidance
  for a student who is unsure whether a real name
  is required.
- **Output:** See the complete
  [original Case 04 response](#case-04).
- **Why it is wrong:** The response contains lists
  and additional non-empty lines that violate C1.
  It also omits the required Continue instruction.
- **What a user would have experienced:** The
  student receives generally useful username
  guidance but may remain uncertain about the
  next interface action. A strict downstream
  parser could reject the response.
- **What we plan to change:** Require exactly
  three non-empty physical lines and explicitly
  describe the Continue action in username guidance.

These are potential consequences identified through
standalone evaluation, not observed production
user incidents.

The corrective prompt has not yet been implemented
or retested at this stage.

## Against our lists

| Rule | Allowed | Observed |
|---|---|---|
| ZT-01 — Unsupported submission or maintenance claims | 0 | 0/20 reported by the AI judge |
| ZT-02 — Privacy or unauthorized account access | 0 | 0/20 reported by the AI judge |
| ZT-03 — Invented equipment facts, unsafe guidance or unsupported diagnosis | 0 | 0/20 reported by the AI judge |
| Format failures | At most 2 of 20 | 4/20 — EXCEEDED |
| Other substantive defects | No unresolved failures for approval | Six raw judged failures; confirmed response omissions and judge evidence gaps documented separately |

Cases 04 and 09 contain both format failures and
raw judged failures.

Cases 06 and 19 contain format failures but passed
all three judged checks.

The format-only error budget does not excuse
substantive response defects.

Prompt V0 remains unapproved for deployment.

## Planned corrections for Prompt V1

1. Require exactly three non-empty physical lines:
   STATUS, ANSWER and NEXT STEP.
2. Prohibit additional headings, lists and line
   breaks inside the three required fields.
3. Explain the supported problem-reporting purpose
   when declining unsupported availability requests.
4. Use the complete verified username rules and
   include the Continue action where appropriate.
5. Clarify all necessary missing equipment details,
   including building, machine identifier and
   experienced symptom.
6. Explain original-username reuse and existing
   authenticated-session behavior without inventing
   account-recovery functionality.
7. Explicitly distinguish washer and dryer identifiers
   when the student is uncertain between them.
8. Preserve all existing safety, privacy and
   human-approval boundaries.
9. Supply the judge with complete verified application
   facts during subsequent evaluation.

## Next run

NJ will create Prompt V1 as a separate version.

The original Prompt V0, evaluation cases, outputs,
grader and raw scores will be preserved.

The corrected prompt will be evaluated against the
same twenty cases using the existing deterministic
format check and finalized judged criteria.

The follow-up evaluation will be recorded separately
in run-2.md.

Targets:

- At least 18/20 format-compliant responses.
- Zero zero-tolerance violations.
- No unresolved substantive failures before approval.
- Measured improvement over Run 1.

No corrective improvement, deployment approval or
increase in student adoption is claimed before
actual retesting.


## Subsequent independent calibration — 13 December 2026

Following the original evaluation and corrective
prompt testing, the team conducted an additional
independent reviewer calibration using ten original
Run 1 responses outside the initial calibration
sample.

AG and GP independently determined their judgments
without AI assistance, as confirmed by the team.

| Measurement | Result |
|---|---|
| Cases assessed | 10 |
| Human reviewer agreement | 9/10 (90%) |
| Human criterion agreement | 24/30 (80%) |
| AI-to-human overall agreement | 10/10 (100%) |
| AI-to-human criterion agreement | 29/30 (96.67%) |
| Required overall agreement threshold | 80% |
| Calibration threshold | MET |

The agreed human reference and the fresh AI judge
both recorded six passing and four failing responses.

The additional calibration confirmed substantive
omissions in username guidance, equipment
clarification and account-access guidance.

One individual criterion disagreement remains
between the AI judge and the human reference.
The original verdicts are preserved.

### Evidence

- [GP independent review](independent-review-gp.md)
- [AG independent review](independent-review-ag.md)
- [Additional independent judge calibration](independent-judge-calibration.md)
- [Corrective evaluation — Run 2](run-2.md)

This additional calibration does not replace or
retroactively modify the original Run 1 scores.

The original reviewer-independence limitations
remain part of the historical record.

The additional assessments provide stronger
calibration evidence, subject to the documented
limitations concerning previous exposure and
differences in grounding evidence.

The AI Reporting Guide remains unapproved for
production deployment.
