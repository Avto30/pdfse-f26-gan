
# Prototype Plan

## 1. The riskiest assumption

> We assume that KIU dormitory residents can independently identify and submit a specific washing-machine or dryer problem through a simple digital reporting interface, without assistance.

**Why this one is riskiest:**

Our interviews show that malfunctioning washing machines and dryers cause inconvenience, wasted time, and frustration. Interviews 02 and 03 describe dryers stopping unexpectedly or failing to dry clothes properly. Interview 03 also describes a washing machine failing to drain and spin correctly. Interview 05 expresses a need for someone responsible for addressing equipment problems.

However, our interviews do not establish whether students would actually use a digital reporting system. If students do not contribute reports, the system will have insufficient information to support future features, such as viewing recent problems reported by others.

Our first prototype will test whether students can discover and complete the reporting action in a realistic scenario. Their willingness to report problems voluntarily in everyday life will require further testing.

## 2. The one action

> A KIU dormitory resident can submit a report about a specific washing-machine or dryer problem.

## 3. Fidelity

| Choice | Why it is the cheapest thing that can kill the assumption in Section 1 | Tool | Time we will spend |
|---|---|---|---|
| Clickable, phone-sized prototype | We can observe whether students discover and complete the reporting process without building a database, integrating with machines, or developing a full application. | Lovable | Up to 2 hours (planned) |

The prototype will use simulated machine identifiers and will not submit reports to an actual maintenance system.

## 4. Screens, each traced to evidence

| Screen | What the tester does on it | The log or problem-statement sentence that earns it |
|---|---|---|
| 1. Report a Problem — Start | Opens the prototype and selects "Report a Problem". | Interview 05 describes the need for someone students can approach about equipment problems. The reporting interface tests a possible way to communicate these issues. |
| 2. Problem Report Form | Selects a washing machine or dryer, identifies the machine, chooses the experienced problem, and submits the report. | Interviews 02 and 03 describe dryers failing to dry properly or stopping unexpectedly. Interview 03 describes a washing machine that failed to drain and spin. These experiences justify collecting specific symptoms rather than labeling equipment simply as working or broken. |
| 3. Report Confirmation | Sees a summary of the reported machine, issue, and submission time after submitting the form. | Interview 05 identifies a need to communicate equipment problems. Confirmation is a proposed design mechanism for making successful submission clear; it was not directly requested by interview participants. |

**Important limitations:**

- Reports describe student experiences, not verified technical diagnoses.
- A machine completing a cycle does not necessarily mean it washed or dried clothes properly.
- The prototype will not automatically determine whether equipment is functioning correctly.
- Submitting a report does not guarantee that maintenance staff will review or fix the problem.
- The prototype will use fictional machine identifiers for testing until the team verifies the actual machine labels.

**Will not appear, even if a tool generates it:**

- Viewing other students' reports
- Automatic working/broken machine statuses
- Live machine availability
- Automatic fault detection
- Equipment reservations
- Laundry notifications or reminders
- AI chatbots
- Payments or subscriptions
- Full student authentication and verified identity systems
- Maintenance dashboards
- Promises of automatic repair requests

Viewing other students' reports may be explored in a later version, but it is not part of this first prototype.

## 5. The test that can fail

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

## 6. Five testers

Testers must match our ICP, be KIU dormitory residents who use shared laundry facilities, and not be enrolled in this course. At least two must be new participants who were not interviewed during Discovery.

The following recruitment assignments are proposed and not yet confirmed.

| Code name | From log, or new | Who on the team books them |
|---|---|---|
| Log-02 | Interview 02; recontact pending | Gigi |
| Log-05 | Interview 05; recontact pending | Nita |
| Log-06 | Interview 06; recontact pending | Avto |
| log-01 | New participant; recruitment pending | Nita |
| log-04 | New participant; recruitment pending | Avto |

Before testing, the team will confirm participant eligibility, availability, and recruitment responsibilities. Real names and personal contact information will remain outside the public repository.

---

## Self-check before committing

- [x] Section 1 describes user behavior rather than technical functionality.
- [x] Section 5 contains observable success and failure conditions.
- [x] Every screen in Section 4 is connected to interview evidence.
- [x] The prototype focuses on one primary action: reporting a problem.
- [x] The team has agreed on the reporting concept and selected the prototyping tool.
- [x] Tester recruitment responsibilities have been confirmed.

## Prototype Implementation and Internal Review — Week 6

### Implementation Status

Our team created its first clickable laundry-problem reporting prototype using Lovable.

*Published prototype:* [KIU Laundry — Problem Reporting Prototype](https://kiulaundryproblemreportingprototype.lovable.app/)

The prototype follows our original decision to test whether students can independently submit reports about problems with shared washing machines and dryers.

### Implemented Features
The implemented clickable prototype includes four main screens:

1. Reporting start screen.
2. Username entry.
3. Machine-problem reporting form.
4. Submission confirmation.

Username entry provides lightweight participant identification,
not secure student authentication.

The reporting form includes:

- Building selection: Building F, E, or G.
- Machine type selection: Washing machine or dryer.
- Simulated washing-machine identifiers: W1(L)–W6(L).
- Simulated dryer identifiers: D1(R)–D7(R).
- Guidance indicating that washing machines are on the left and dryers are on the right.
- Predefined problem options for the selected machine type.
- An "Other problem" option allowing students to enter their own problem description.
- Validation preventing submission when required information is missing.

The confirmation screen displays the selected building, machine, problem, and submission time.

The prototype does not automatically detect machine problems, verify equipment availability, or send actual maintenance requests.

### Internal Review

Nita generated the prototype using ChatGPT-assisted instructions and Lovable.

Gigi participated in discussing the interface requirements and possible improvements and checked that the published prototype could be opened on a phone.

Informal internal feedback raised questions about the meaning of machine identifiers and the inability to describe problems outside the predefined choices.

The team refined the prototype before formal usability testing by adding clearer machine labels, building selection, and the ability to describe a different problem.

These observations are informal feedback and do not count as formal usability-testing results.

### Technical Verification

The team checked:

- Navigation from the homepage to the report form.
- Selection of Dryer D2 and the wet-clothes problem.
- Display of the corresponding details on the confirmation screen.
- Validation preventing incomplete reports.
- Accessibility of the published website on a phone.

These checks are separate from formal participant testing.

### Formal Usability Testing

On 3 December 2026, the team conducted six usability
attempts using the original frozen Dryer D2 scenario.

Before testing, Nita verified that Dryer D2 was accessible
in Buildings F, E, and G. Participants could independently
select any building.

One assisted attempt was excluded from the independent
evaluation and replaced with an additional session.

Results:
- Independent sessions: 5
- Successful sessions: 3
- Failed sessions: 2
- Observed independent success rate: 60%
- Required success rate: 80%

The replacement participant's eligibility and independence
were confirmed by the team on 4 December 2026.

The final evaluation consists of five eligible independent
participants, with three successes and two failures.

The decision threshold required revision of the reporting
interaction before developing additional features.

Detailed evidence:
- [Test plan](user-testing/test-plan.md)
- [Usability findings](user-testing/usability-findings.md)
- Decisions 21 and 22 in DECISIONS.md.

### Prototype V2 — Evidence-Based Revision

On 3 December 2026, Nita revised the Lovable prototype
using ChatGPT-assisted instructions based on the observed
usability problems.

Implemented improvements:

- Clearer username-entry instructions.
- Stronger visual distinction between washing machines
  and dryers.
- Full equipment names and identifiers.
- Clear highlighting of the selected equipment.
- A report summary before submission.
- Improved confirmation wording explaining that reporting
  does not guarantee inspection or repair.

During internal verification, Nita discovered a submission
bug that prevented the confirmation page from appearing.

Lovable identified login-session loss as the reported cause
and implemented a fix. Nita subsequently verified successful
submission and confirmation.

### Publication and Internal Verification

The revised prototype was published on 3 December 2026.

Public prototype:
https://kiulaundryproblemreportingprototype.lovable.app/

- Nita verified the published desktop reporting process,
  including login, equipment selection, report summary,
  submission and confirmation.
- Gigi independently tested the published prototype on
  his phone and confirmed that it worked.

These checks are internal functional verification, not
additional formal participant usability sessions.

### Current Status

Prototype V2 has been implemented, published and internally
verified on desktop and mobile.

The original frozen task, success criteria and decision
rule remain unchanged.

The improvements have not yet been evaluated through
additional independent participant usability tests.

### Production Integration — 4 December 2026

The Lovable revisions also affected the application
repository connected to the Vercel production deployment.

The team subsequently reverified all six custom analytics
events, report submission, database persistence, statistics
functionality and internal-user filtering.

Production confirmation wording was corrected to avoid
describing genuine equipment-problem reports as simulated.

The revised production source was synchronized with the
official team repository.

Evidence:
- [Production source](https://github.com/NitaJ5/Laundry/commit/9cf3254de0d7e042bfe5e999e581ccaef2c4b2f7)
- [Source synchronization](https://github.com/Avto30/pdfse-f26-gan/commit/3038cb2fd8ce266f5e3f0d48f7f625495b16e49c)
- [Analytics verification](../03-build/analytics/event-schema.md)
- [Sprint 2 documentation](../03-build/sprints/sprint-2.md)

Simulated usability-test submissions and controlled internal
technical reports must not be counted as genuine independent
student adoption.

The frozen usability-test results and field-week prediction
remain unchanged.

*Last updated: 4 December 2026.*
