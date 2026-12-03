# Prototype Test Plan

**Prototype v1 link:** https://kiulaundryproblemreportingprototype.lovable.app

**Riskiest assumption under test:**

We assume that KIU dormitory residents can independently identify and submit a specific washing-machine or dryer problem through a simple digital reporting interface, without assistance.

## The frozen test (copied from `02-design/prototype-plan.md`, section 5, unchanged)

**Task, read aloud to the tester, word for word:**

"You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

**Success looks like:**

Within 90 seconds, without assistance, the tester:

1. Finds and opens the reporting interface.
2. Selects dryer D2.
3. Selects the issue "Clothes remained wet" or an equivalent option.
4. Submits the report and reaches the confirmation screen.

**Failure looks like:**

- The tester does not attempt to report the problem.
- The tester cannot find the reporting interface.
- The tester selects the wrong machine or issue.
- The tester cannot complete the report within 90 seconds.
- The tester requires guidance from the interviewer.

**Decision rule:**

We will test the prototype with five students who match our ICP.

If at least four out of five testers complete the reporting action correctly within 90 seconds without assistance, we will proceed to investigate whether students voluntarily submit reports after experiencing real equipment problems.

If two or more testers fail, we will review the reasons for failure, reconsider the reporting process, and revise the prototype before developing additional features.

This test evaluates the usability and initial appeal of reporting. It does not prove that students will regularly submit reports in real life.

**Our prediction of the first thing a tester gets wrong:**

A tester may hesitate to report the problem because they do not understand what happens after submission or whether reporting provides any benefit.

After the task, we will ask what the tester expected to happen after submitting the report. This answer will be recorded separately from the observed success or failure.

## Five testers

All testers must match our ICP: KIU dormitory residents who use shared campus laundry facilities.

None may be enrolled in the PDFSE-F26 course. At least two must be new participants who were not interviewed during Discovery.

Real names and contact information remain in private team communication. Only participant codes appear in the public repository.

| # | Code name | Role | Session runner | Session logger | Actual session date | Status |
|---|---|---|---|---|---|---|
| 1 | Log-02 | KIU dormitory resident | Gigi | Nita | 3 Dec 2026 | Done |
| 2 | Log-05 | KIU dormitory resident | Nita | Avto | 3 Dec 2026 | Done |
| 3 | Extra-01 | Laundry user | Nita | Gigi | 3 Dec 2026 | Done |
| 4 | New-01 | KIU dormitory resident | Nita | Gigi | 3 Dec 2026 | Done |
| 5 | New-02 | KIU dormitory resident | Avto | Nita | 3 Dec 2026 | Done |

**Recruitment and scheduling update:**

The five usability attempts were conducted on 3 December 2026 rather than the originally proposed November dates.

The originally planned participant Log-06 was replaced by Extra-01 for prototype usability testing. This replacement does not change the existing Lab 7 field-week participant assignments.

All five attempts are documented in [usability-findings.md](usability-findings.md).

The team confirmed the eligibility of the original five participants,
including that New-01 and New-02 had not previously participated
in Discovery.

An additional participant, New-03, completed the frozen usability
task on 3 December 2026 in approximately 50 seconds, with Nita
as runner and Avto as logger.

This session replaces Session 2 in the independent usability
evaluation because Session 2 involved interviewer clarification.

All six attempts remain documented in usability-findings.md.
The original frozen task, success criteria and decision rule remain unchanged.

## Session protocol (same every time)

1. The tester opens the original clickable prototype link on their own phone, not a teammate's phone.
2. The runner reads the frozen task word for word, then says nothing and does not guide the tester.
3. The logger starts the timer on the last word of the task and records:
   - Time to first tap.
   - Time to completed report submission and confirmation.
   - Every unprompted sentence, verbatim.
   - Wrong selections, hesitation, navigation errors, and assistance requested.
4. The session ends when the tester stops or the 90-second limit is reached.
5. The runner asks one question only: "What were you expecting to happen?"
6. The logger records the answer separately from observations.
7. The logger records a PASS or FAIL against the frozen success rule before anyone discusses the session.

## Testing preparation and evidence

The original frozen scenario specifies Dryer D2 but does not specify a building.

The updated prototype requires building selection. On 3 December 2026, Nita verified that Dryer D2 was accessible in Buildings F, E, and G. Participants could independently select any building without receiving guidance.

The original frozen task wording, success criteria and time threshold remained unchanged.
The building chosen by each participant will be recorded. A building-selection problem will be documented as an observation.

Each formal session will be documented in:

`02-design/user-testing/usability-findings.md`

The findings will include the participant code, actual session date, observed actions, timing, direct comments, assistance required, and PASS/FAIL verdict.

Internal technical checks, teammate reviews, and database verification are not counted as participant usability sessions.

## Current status

- Original clickable prototype: Built and published.
- Frozen task and decision rule: Documented and unchanged.
- Prototype readiness: Verified on 3 December 2026.
- Total usability attempts: 6.
- Assisted attempts excluded from independent evaluation: 1.
- Eligible independent sessions: 5.
- Successful independent sessions: 3.
- Failed independent sessions: 2.
- Independent success rate: 60%.
- Required success rate: 80%.
- Decision threshold: Revision required.
- Original participant eligibility: Confirmed.
- Replacement participant eligibility and independence: Confirmed on 4 December 2026.
- Reporting interaction improvements: Implemented and internally verified.

The team confirmed that New-03 is a KIU dormitory
resident who uses shared laundry facilities, is not
enrolled in PDFSE, and independently completed the
frozen task in approximately 50 seconds.

Prototype V2 incorporates the evidence-based improvements
identified during usability testing.

The revised prototype has been internally verified on
desktop and mobile. Its effectiveness has not yet been
measured through additional independent usability tests.

The original frozen task, success criteria and decision
rule remain unchanged.

Detailed evidence:
- [Usability findings](usability-findings.md)
- [Prototype plan](../prototype-plan.md)

*Last updated: 4 December 2026.*
Detailed evidence is recorded in
[usability-findings.md](usability-findings.md).

*Last updated: 3 December 2026.*
