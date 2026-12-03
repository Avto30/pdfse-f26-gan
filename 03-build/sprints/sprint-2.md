
# Sprint 2: The Field Week

*Project:* KIU Laundry — Campus Laundry Problem Reporting

*Team:* GAN

*Production URL:* https://laundrykiu.vercel.app

*Analytics dashboard:* https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ

*Sprint period:* Lab 7 to Lab 8

*Last updated:* 4 December 2026

*Planning status:* All five technical shipping-gate rungs have passed. All six Sprint 1 stories are closed, and the latest production source is synchronized with the official team repository.

The field-week prediction was frozen on 29 November 2026. All three selected participants were contacted on 3 December 2026.

The final Lab 8 readout was completed on 4 December 2026. PostHog and Supabase reconciled at zero qualifying non-internal successful reports in both measured observation windows.

The frozen prediction was unmet within the measured periods. The project remains in State B.

Experiment 1 was subsequently frozen and launched, with three additional recruitment messages sent on 4 December 2026.

Participant eligibility, website-opening confirmation and genuine independent adoption remain outstanding.

## Sprint 1 review


| Story | Owner | Done by our definition? | Review evidence and remaining limitations |
|---|---|---|---|
| S1 — Successful submission / North Star | NJ | Yes | AG independently verified successful production reporting, database reconciliation and invalid-input behavior. Database failure handling was reviewed in code. All 9 acceptance criteria are checked and Issue #1 is closed. |
| S2 — Username login | NJ | Yes | GP independently verified explicit username login and its analytics event. Server-side failure handling was reviewed in code. |
| S3 — Reporting form opening | NJ | Yes | AG independently verified the production form-opening event on a phone and reviewed duplicate-protection logic. All 6 acceptance criteria are checked and Issue #3 is closed. |
| S4 — Machine selection | GP | Yes | NJ independently verified production event capture and required properties. One unexpected extra desktop event was not reproduced during subsequent controlled testing. |
| S5 — Problem selection | GP | Yes | NJ independently verified predefined and custom problem-selection events. A minor cosmetic issue remains. Successful custom-description submission was not tested during the review. |
| S6 — Deployment, statistics event and reconciliation | AG | Yes | NJ independently verified the production journey and statistics event on a phone. Analytics configuration and reconciliation were completed. Application source was included under app/ in the official team repository. All 12 acceptance criteria were completed, Issue #6 was closed, and S6 was moved to Done. |


All six Sprint 1 stories have been moved to Done on the GitHub project board.

### Implementation evidence

- [S1 — North Star event](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec)
- [S2 — Username login](https://github.com/NitaJ5/Laundry/commit/165dcfab72de658f5689ee89fea9f3c43f6f0288)
- [S3 — Reporting form opening](https://github.com/NitaJ5/Laundry/commit/1bdc692b2921613e65a740e510c9619e709703b9)
- [S4 — Machine selection](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d)
- [S5 — Problem selection](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a)
- [S6 — Statistics opening](https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d)
- [Analytics verification and reconciliation](../analytics/event-schema.md)
- [Application source in the official team repository](../../app/)
- [Sprint 1 GitHub project board](https://github.com/users/Avto30/projects/1)

### Independent review evidence

- [S2 — GP review](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526)
- [S4 — NJ review](https://github.com/Avto30/pdfse-f26-gan/issues/4#issuecomment-7244771129)
- [S5 — NJ review](https://github.com/Avto30/pdfse-f26-gan/issues/5#issuecomment-7245177844)
- [S6 — NJ review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)
- [S1 — AG independent review](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247822200)
- [S1 — Additional negative-path verification](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247866812)
- [S3 — AG independent review](https://github.com/Avto30/pdfse-f26-gan/issues/3#issuecomment-7247881557)



All six Sprint 1 stories have documented independent reviewer evidence. All 53 acceptance criteria are checked, and all six GitHub issues are closed. Code-based verification limitations remain documented in the corresponding reviewer comments.

### Application repository resolution

The functional application was originally developed in the separate [NitaJ5/Laundry repository](https://github.com/NitaJ5/Laundry).

On 29 November 2026, the application source was included in the official team repository under `app/`.

The copied source corresponds to the original application commit:

`639dc7df70b26c8b20fae0f25a36df4473e2791a`

The application source, dependencies, database migrations and build configuration were compared against the original repository.

Environment files and Lovable-specific project metadata were excluded. Hidden configuration files were restored, including `.gitignore`, `.prettierrc` and `.prettierignore`.

The original repository retains the development history and remains connected to the existing Vercel deployment.

The copied application was not independently rebuilt. Including the source snapshot does not retroactively establish daily merges into the official team repository.

Future application changes must also be synchronized with the official team repository.

The repository resolution is documented in:

- [Issue #6 — Repository resolution](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)
- [Completed Issue #6](https://github.com/Avto30/pdfse-f26-gan/issues/6)
- [README.md](../../README.md)
- [DECISIONS.md — Decision 20](../../DECISIONS.md)

### Slip rule

Sprint 1 instrumentation was not fully completed by the intended checkpoint. The existing functional reporting journey was preserved, and the North Star event and database reconciliation were prioritized.

The remaining instrumentation and independent technical reviews were carried forward and completed by 29 November 2026.

No required journey event was removed from the scope.

The application source was subsequently included in the official team repository, S6 was closed, and all six stories were moved to Done.

Standalone S1 and S3 issue-level reviews were documented and both issues were closed on 29 November 2026.

No new application functionality will be prioritized before collecting genuine field-week evidence unless a defect prevents the reporting journey from working.

## The gate

| Rung | Reached? | Evidence: a link or a number | If not: owner, and by when |
|---|---|---|---|
| 1 — Production URL loads on a phone | Yes | AG opened the production website using LTE. NJ subsequently verified it on an iPhone using Mobile Safari and mobile data. | — |
| 2 — Journey completes there | Yes | AG and NJ independently completed controlled production reporting journeys. | — |
| 3 — North Star event in Activity, from production | Yes | student_submitted_problem_report observed with the expected properties. | — |
| 4 — Counts reconcile | Yes | AG post-fix reconciliation: PostHog 3 = Supabase 3. Additional NJ reconciliation: PostHog 1 = Supabase 1. | — |
| 5 — Dashboard, linked in README | Yes | [Public dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ) and [README](../../README.md). Public access verified without authentication. | — |

### Reconciliation evidence

The original reconciliation window on 27 November 2026, 20:40–21:35 UTC, returned four Supabase reports and three PostHog events.

After correcting the PostHog project token configuration, a separate post-fix window of 20:50–21:50 UTC returned three Supabase reports and three matching PostHog events.

The original missing event was not fabricated, deleted or backfilled. The discrepancy remains documented.

On 29 November 2026, NJ independently submitted one controlled production report and verified one corresponding Supabase record and one PostHog event.

The report ID, participant ID and submission timestamp matched across both systems.

| Verification | Supabase | PostHog | Result |
|---|---:|---:|---|
| Original reconciliation | 4 | 3 | Discrepancy identified |
| Post-fix reconciliation | 3 | 3 | Passed |
| Additional independent NJ reconciliation | 1 | 1 | Passed |

- [Saved reconciliation insight](https://eu.posthog.com/project/371831/insights/nCZCXBjm)
- [Event schema and reconciliation documentation](../analytics/event-schema.md)
- [Independent NJ verification](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)

All five technical shipping-gate rungs have supporting evidence.

Passing the technical gate does not establish independent student adoption, complete all course deliverables or replace formal prototype usability testing.

### Final analytics configuration

Verified on 29 November 2026:

- All six planned analytics events are implemented and observed in production.
- The complete five-event reporting funnel is configured.
- The funnel uses unique users, sequential event ordering and a 14-day conversion window.
- The project timezone is Asia/Tbilisi.
- Weekly boundaries run from Monday to Sunday.
- All four known internal test accounts have explicit exclusion rules.
- Filtering verification returned four submission events with filtering disabled and zero with filtering enabled.
- The public dashboard displays aggregate North Star, funnel and retention insights.
- Participant-level North Star analysis is maintained in a separate private insight.
- Public dashboard access was verified in an Incognito browser window without authentication.
- No individual participant identifiers were displayed on the public dashboard.

The North Star remains:

**Successfully submitted laundry equipment-problem reports per week per user.**

Distinct report IDs are counted to avoid counting repeated event delivery as additional successful reports.

The public dashboard shows aggregate weekly successful report counts. The [private insight](https://eu.posthog.com/project/371831/insights/ixBBURXm) provides the participant-level breakdown required by the exact North Star definition.

No qualifying independent student activity was visible during the final dashboard verification.

## Real hours before Lab 8

The team confirmed the following remaining availability on 29 November 2026.

| Initials | Hours free | When, specifically |
|---|---:|---|
| NJ | 4 h | Monday, 30 November 2026 |
| GP | 4 h | Monday, 30 November 2026 |
| AG | 4 h | Monday, 30 November 2026 |
| **Total** | **12 h** | **Confirmed** |

The team will work collaboratively on field-week preparation, participant recruitment, analytics monitoring and remaining course documentation.

These hours represent planned availability, not hours already worked.

## Stories this week

The initial Sprint 2 plan carried forward unfinished Sprint 1 analytics work.

The technical implementation and review portions have now been completed. The remaining priority is genuine field-week usage, evidence collection and outstanding course documentation.

### S4 — Machine-selection analytics · owner GP · reviewer NJ · original estimate 1.5 h

*As* a KIU dormitory resident, *I* select the affected machine *so that* my report identifies the correct equipment.

*Acceptance criteria:*

- [x] Selecting a valid machine generates student_selected_laundry_machine.
- [x] The event includes participant_id, building, machine_type and machine_id.
- [x] Empty or invalid machine selections do not generate a valid selection event in the controlled tests.
- [x] NJ independently verifies the event on the production phone site.

*Status:* Completed.

*Evidence:* [Issue #4](https://github.com/Avto30/pdfse-f26-gan/issues/4).

*Known limitation:* One unexpected extra desktop event occurred and was not reproduced during subsequent controlled testing.

### S5 — Problem-selection analytics · owner GP · reviewer NJ · original estimate 2 h

*As* a KIU dormitory resident, *I* select or describe the experienced problem *so that* my report explains what happened.

*Acceptance criteria:*

- [x] Selecting a predefined problem generates student_selected_problem_type with selection_kind: predefined.
- [x] Selecting the custom problem option generates the same event with selection_kind: custom.
- [x] The event includes participant_id and machine_type.
- [x] Custom problem descriptions are not sent to PostHog.
- [x] NJ independently verifies both selection types on the production phone site.

*Status:* Completed.

*Evidence:* [Issue #5](https://github.com/Avto30/pdfse-f26-gan/issues/5).

*Known limitations:* A minor cosmetic indentation issue remains. Successful custom-description submission was not tested during the independent review.

### S2 — Complete independent login review · owner NJ · reviewer GP · original estimate 0.5 h

*Acceptance criteria:*

- [x] GP completes an explicit username login on the production phone site.
- [x] The corresponding student_completed_username_login event is observed in PostHog.
- [x] The event contains the expected participant identifier and login_success: true.
- [x] Restoring an existing session does not generate an unnecessary login event.

*Status:* Completed.

*Evidence:* [Issue #2](https://github.com/Avto30/pdfse-f26-gan/issues/2).

*Known limitation:* Server-side login failure handling was reviewed in code rather than directly tested.

### S6 — Complete dashboard and production verification · owner AG · reviewer NJ · original estimate 2 h

*Acceptance criteria:*

- [x] Complete the phone-based statistics-event verification.
- [x] Add S4 and S5 to the journey funnel.
- [x] Verify all five configured journey events in the correct order.
- [x] Confirm public dashboard access without authentication.
- [x] Configure exclusions for all four known internal test accounts.
- [x] Verify the project timezone and weekly grouping boundaries.
- [x] Update the event schema with verified results.
- [x] Maintain a working public dashboard link in the README.
- [x] Capture final public dashboard verification evidence.
- [x] Complete the final S6 GitHub project board and issue updates.
- [x] Include the required application source code in the official team repository.

*Status:* Completed. Independent verification passed, all twelve Issue #6 acceptance criteria were completed, the issue was closed, and S6 was moved to Done.

*Evidence:*

- [Issue #6](https://github.com/Avto30/pdfse-f26-gan/issues/6)
- [Independent NJ review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)
- [Application repository resolution](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)
- [Event schema](../analytics/event-schema.md)

### Remaining field-week work

| Task | Owner | Reviewer or supporting teammate | Status |
|---|---|---|---|
| Contact Log-02 | GP | Team | Contacted on 3 December |
| Contact Log-05 | NJ | Team | Contacted on 3 December |
| Contact Log-06 | AG | Team | Contacted on 3 December |
| Confirm planned working hours | Team | Team | Confirmed: 4 h each |
| Agree and freeze the prediction | Team | Team | Frozen on 29 November 2026 |
| Send production links | NJ / GP / AG | Team | Completed on 3 December |
| Monitor genuine usage | AG | NJ / GP | Initial observation completed |
| Conduct analytics review | AG | NJ / GP | Initial delayed review completed on 4 December |
| Verify participant website openings | Team | Team | Unverified |
| Reconcile genuine successful reports against Supabase | AG | NJ | Pending Lab 8 readout |
| Document standalone S1 and S3 reviews | AG | NJ | Completed |
| Complete remaining documentation | Team | Team | In progress |

### Original proposed sprint allocation

| Work | Originally estimated hours |
|---|---:|
| Remaining stories and implementation verification | 6 h |
| Additional independent teammate reviews | 1.5 h |
| Participant recruitment, field-week monitoring and documentation | 4.5 h |
| *Total* | *12 h* |

These figures represent the initial planning estimates, not recorded hours worked.

The confirmed remaining availability is 12 person-hours on 30 November (4 hours per teammate). This time is reserved for participant contact, field-week preparation and outstanding documentation.

The original implementation estimates above are historical, not additional remaining hours. The time needed for the later analytics review is not included in the confirmed 30 November allocation.

No new application feature is proposed before observing actual student behavior.

## Field week: who uses it

Participants were selected from existing discovery interviews.
Each participant must be a KIU dormitory resident who uses
shared laundry facilities and is not enrolled in PDFSE.

Participation is voluntary. Only participant codes and roles
are used in public documentation.

| Participant | Discovery evidence | Contact method | Sender | Actual contact date | Opened? |
|---|---|---|---|---|---|
| Log-02 | Discovery Interview 02 | Private direct message | GP | 3 December 2026 | Not yet verified |
| Log-05 | Discovery Interview 05 | Private direct message | NJ | 3 December 2026 | Not yet verified |
| Log-06 | Discovery Interview 06 | Private direct message | AG | 3 December 2026 | Not yet verified |

### Recruitment update

All three teammates confirmed that they sent the production
application link to their assigned participants on
3 December 2026.

Production URL:
https://laundrykiu.vercel.app

The actual contact date was later than the originally
planned date of 30 November 2026.

Log-02 and Log-05 previously participated in prototype
usability testing. This prior exposure will be considered
when interpreting field-week behavior.

Participants were invited to report genuine equipment
problems voluntarily rather than repeat simulated
usability-test submissions.

Website openings, reporting-form activity and successful
genuine reports remain subject to verification.

The original frozen prediction and participant assignments
remain unchanged.

### What we tell them

"We are testing a student laundry-problem reporting website for our university project: https://laundrykiu.vercel.app.

If you experience a washing-machine or dryer problem, you can use it to report what happened.

We record completed reports and pseudonymous usage events to understand how the website is used. The public dashboard does not display individual participant identifiers.

Reporting does not guarantee maintenance or repair, and participation is voluntary."

Participants should not submit invented equipment problems merely to increase our metric.

### Field-week responsibilities

- GP contacts Log-02.
- NJ contacts Log-05.
- AG contacts Log-06.
- Each teammate confirms that their participant meets the eligibility requirements.
- Each teammate records the actual contact date and whether the participant opened the production link.
- AG monitors field-week analytics through PostHog.
- NJ assists with database verification and reconciliation.
- GP helps investigate reporting-journey issues if genuine participant evidence identifies a problem.
- All internal teammate activity is excluded from field-week adoption analysis.
- Additional internal test accounts must be excluded before interpreting field-week results.

The field-week experiment is separate from the frozen prototype usability test.

Internal technical tests must not be counted as independent student usage.

## Prediction

*Status:* Confirmed and frozen on 29 November 2026.

*By Lab 8:* At least two distinct successful equipment-problem reports from eligible independent participants and at least three independent participants generating student_opened_problem_form.

Successful reports will be counted using distinct report IDs.

*We are wrong if:* None of the recruited independent participants successfully submits a genuine equipment-problem report by Lab 8.

If either target is missed, the full prediction will be considered unmet.

Students may not encounter equipment problems during the observation period. A low report count alone does not establish that the reporting interface is unusable.

### Prediction confirmation

- Confirmation date: 29 November 2026.
- Confirmed by: Team GAN (NJ, GP, AG).
- Field-week start date: 30 November 2026.
- Field-week end: Lab 8.
- Prediction status: Frozen.
- Decision reference: Decision 19 in DECISIONS.md.

The prediction must remain unchanged after participant testing begins.

### How we measure the prediction

| Metric | Measurement |
|---|---|
| Independent participants opening the reporting form | Distinct eligible participant IDs associated with student_opened_problem_form |
| Successful reports | Distinct report_id values associated with student_submitted_problem_report |
| Exact North Star | Distinct successful reports per participant per ISO week |
| Journey conversion | Sequential five-event PostHog funnel |
| Returning reporters | Participants submitting successful reports in subsequent weeks |

All metrics exclude known internal test accounts.

The field-week observation period and recruited participant cohort must be distinguished from the dashboard's general date range and broader production traffic.

Supabase remains the authoritative source for successfully saved reports.

## Mid-week look

*Owner:* AG, supported by NJ and GP.

*Scheduled date:* 2 December 2026 (proposed; subject to confirmation of the Lab 8 date).

The review is intended to take place between the start of field testing and Lab 8.

If Lab 8 occurs on or before 2 December, AG will arrange an earlier review before the lab.

AG will inspect the dashboard and record:

- Number of eligible participants contacted.
- Number of eligible participants who opened the production link.
- Number of distinct independent participants opening the reporting form.
- Number of distinct successful reports.
- Observed journey funnel progression and possible drop-off points.
- Any discrepancy between PostHog successful-submission events and Supabase reports.
- One evidence-based action to take, or no change if the evidence is insufficient.


### Mid-week observation

The originally proposed review date of 2 December
2026 was missed because participant recruitment
occurred later than planned.

| Observation | Result |
|---|---|
| Actual initial review | 4 December 2026, approximately 01:03–01:04 Tbilisi time |
| Participants contacted | 3 |
| Participants opening the link | Unknown |
| Recorded filtered reporting-form opening events | 0 |
| Recorded filtered successful submission events | 0 |
| Supabase total saved reports | 9 |
| Additional saved reports since the previous check | 0 |
| Final same-window reconciliation | Pending Lab 8 readout |
| Observed drop-off | No recorded independent reporting-form activity |
| Decision | Continue observing genuine usage without changing the frozen prediction |

PostHog was inspected using its Last 7 days date range.

The observation does not establish that participants
failed to visit the website.

This is an initial delayed observation, not evidence
that the original field-week deadline was satisfied.

Empty charts before genuine independent usage are not evidence of failed instrumentation or student retention.

Returning authenticated users may bypass the explicit login event. This limitation must be considered when interpreting funnel conversion.

The participant-level North Star insight currently has a breakdown limit of 25. This is sufficient for the proposed field-week cohort but may need adjustment for a larger population.

## The DECISIONS.md line

The Week 7 technical gate result is recorded in Decision 13 of [DECISIONS.md](../../DECISIONS.md):

13. Wk7 · Gate passed: live at https://laundrykiu.vercel.app, north star event firing from production, PostHog 3 = database 3 in the post-fix reconciliation window of 27 November 2026, 20:50–21:50 UTC. The original reconciliation returned PostHog 3 versus database 4; the missing event remains documented. AG independently completed the reporting journey on a phone using mobile data. The public analytics dashboard was created, tested without authentication, and linked in the README. · evidence: README.md; 03-build/analytics/event-schema.md; https://eu.posthog.com/project/371831/insights/nCZCXBjm · owner: AG/NJ

Decision 14 documents analytics privacy configuration.

Decision 15 documents the original incremental instrumentation plan and statistics-opening implementation.

Decision 16 records the completion of S4 and S5.

Decision 17 records the independent S2 login verification.

Decision 18 documents final analytics configuration and independent S6 verification.

Decision 19 documents the confirmed field-week prediction and participant responsibilities.

Decision 20 documents the application repository resolution, S6 issue closure and final project board update.

Previous decisions preserve the historical development process. Later decisions supersede outdated statuses without removing earlier evidence.

## Before Lab 8

### Completed technical work

- [x] Production URL available.
- [x] Production reporting journey verified on a phone.
- [x] North Star event observed in production.
- [x] Original reconciliation discrepancy documented.
- [x] Post-fix database reconciliation passed.
- [x] Additional independent NJ reconciliation passed.
- [x] Public analytics dashboard linked in README.
- [x] Statistics-opening event implemented.
- [x] S4 machine-selection analytics completed.
- [x] S5 problem-selection analytics completed.
- [x] Independent S2 login review completed.
- [x] Independent S6 phone verification completed.
- [x] All six analytics events observed in production.
- [x] Five-event journey funnel configured.
- [x] Asia/Tbilisi timezone verified.
- [x] Monday–Sunday weekly grouping verified.
- [x] All four known internal test accounts excluded through configured rules.
- [x] Internal test-user filtering functionally verified for observed submissions.
- [x] Public aggregate North Star insight configured.
- [x] Private participant-level North Star insight configured.
- [x] Public dashboard verified without authentication.
- [x] Final dashboard screenshot captured.
- [x] Event schema updated with final verification evidence.
- [x] Application source included under app/ in the official team repository.
- [x] Application source compared against the original repository.
- [x] Environment files excluded and hidden configuration files restored.
- [x] All twelve S6 acceptance criteria completed.
- [x] Issue #6 closed.
- [x] All six Sprint 1 stories moved to Done on the project board.

### Documentation and course requirements

- [x] Document standalone issue-level S1 and S3 reviewer evidence.
- [x] Update DECISIONS.md with final analytics verification.
- [x] Update DECISIONS.md with the frozen field-week prediction.
- [x] Update DECISIONS.md with the repository resolution and S6 completion.
- [x] Update the GitHub project board.
- [x] Include application source code in the official team repository.
- [x] Complete final S6 acceptance-criteria review and issue closure.
- [x] Finalize individual Homework 2 reports.
- [x] Submit individual Homework 2 forms.
- [x] Update README.md with the final Sprint 1 status.
- [X] Complete the remaining documentation consistency checks.
- [X] Update the AI usage log with recent AI-assisted work.

The application source was included in the official team repository on 29 November 2026.

The original development history remains in the separate application repository. Future application changes must also be synchronized with the official team repository.

Formal prototype usability testing has been completed.
The team retains six discovery interviews.
Independent evaluation of the revised prototype and
genuine student adoption remain outstanding.

### Remaining field-week work

- [x] Confirm planned working hours and dates.
- [x] Select three field-week participants.
- [x] Confirm and freeze the field-week prediction.
- [x] Document the original planned start date.
- [x] Send production links to all three participants.
- [x] Record actual link-sending dates.
- [x] Complete the initial delayed analytics observation.
- [x] Document the missed original field-week schedule.
- [ ] Verify participant eligibility for field-week analysis and actual website openings where possible.
- [x] Complete same-window independent-report reconciliation.
- [x] Evaluate the frozen prediction in the Lab 8 readout.
- [x] Record an evidence-based decision about the next iteration.

## Current sprint conclusion

The application is live, the reporting journey has been technically verified, and the planned analytics instrumentation is operational.

The technical shipping gate has passed with supporting evidence.

The application source is included in the official team repository. S6 has been independently reviewed and closed, and all six Sprint 1 stories have been moved to Done on the project board.

All three team members have completed their individual Homework 2 reports and submitted their forms.

The next objective is to learn whether eligible independent students voluntarily use the reporting application when they experience genuine laundry equipment problems.

Internal testing does not establish product adoption, conversion or retention.

The team will evaluate these outcomes using genuine field-week activity rather than manufactured reports or retrospective changes to the prediction.

Formal prototype usability testing has been completed.
The team retains six discovery interviews.
Independent evaluation of the revised prototype and
genuine student adoption remain outstanding.

## Production source synchronization — 4 December 2026

The usability improvements implemented through Lovable on
3 December also affected the application repository connected
to the production Vercel deployment.

The team subsequently reverified all six custom analytics
events, successful report submission, database persistence,
statistics functionality and internal-user filtering.

NJ corrected the production confirmation wording to remove
the inappropriate reference to simulated reports.

The updated production deployment was verified as Ready
and Current in Vercel.

GP synchronized the latest application source with the
official team repository under app/.

### Synchronization evidence

- Production source commit: 9cf3254de0d7e042bfe5e999e581ccaef2c4b2f7
- Team repository commit: 3038cb2fd8ce266f5e3f0d48f7f625495b16e49c
- Existing files updated: 11
- New regression test files added: 2
- Identical files verified through Git hashes: 102
- Unexpected source differences: 0

Environment files and Lovable-specific metadata remain
excluded. Existing team configuration files were preserved.

The synchronized application was not independently rebuilt.

The earlier session-persistence issue and PostHog
memory-persistence warning remain documented limitations.

All controlled technical tests remain excluded from
independent student adoption analysis.

The frozen field-week prediction remains unchanged.

## Initial Field-Week Observation — 4 December 2026

### Recruitment

All three selected participants were contacted on
3 December 2026.

Individual website-opening status remains unverified.

### Analytics Review

Observation date: 4 December 2026, approximately
01:03–01:04 Tbilisi time.

PostHog date range: Last 7 days.

- Participants contacted: 3
- Unfiltered successful submission events: 5
- Filtered reporting-form opening events: 0
- Filtered successful submission events: 0
- Supabase total saved reports: 9
- Additional saved reports since the previous check: 0

The internal-user exclusion filter was enabled and
verified.

The latest database report remains the controlled
internal submission from 4 December at 00:15:44
Tbilisi time.

### Interpretation

No qualifying independent reporting activity has
been recorded at the time of this observation.

The absence of recorded reporting events does not
establish that participants did not visit the website.

The original field-week schedule was missed.
Recruitment occurred after the scheduled Lab 8 week.

The original prediction cannot be claimed as achieved
within its intended deadline.

The team will continue observing genuine participant
activity while completing the remaining lab requirements.

No artificial reports will be requested, and the
original frozen prediction will remain unchanged.

This is an initial observation, not the final readout
of the delayed field experiment.

*Last updated: 4 December 2026.*
## Final Lab 8 Review — 4 December 2026

### Field-week outcome

| Measurement | Predicted | Observed |
|---|---:|---:|
| Distinct eligible independent reporting-form participants | At least 3 | 0 |
| Distinct genuine successful equipment-problem reports | At least 2 | 0 |

The final observation cutoff was 4 December 2026 at
01:45:57 Asia/Tbilisi time.

PostHog and Supabase reconciled at zero non-internal
successful reports in both fixed observation windows.

One controlled internal report appeared in both
overlapping windows and was excluded.

The frozen prediction was unmet within the measured
periods. The original field-week schedule was missed,
and the official Lab 8 cutoff remains unverified.

**Product state:** B — Live, but no recorded qualifying
independent usage.

### Evidence-based decision

The widest observable gap was between three production
links being sent and zero recorded reporting-form
participants.

The team decided to defer additional reporting-interface
development and investigate recruitment and activation
through a frozen experiment.

This decision is recorded as Decision 26 in DECISIONS.md.

### Experiment 1

- Owner: GP.
- Supporting teammates: AG / NJ.
- Frozen on 4 December 2026 at 02:10:31 Asia/Tbilisi time.
- Freeze commit: 399e4f2379abf0f42afeec93fd3c6a2b70b904bc.
- Launch date: 4 December 2026.
- Additional recruitment messages sent: 3.
- Individual eligibility and exact sending times: pending verification.
- Primary metric: distinct eligible experiment participants opening the reporting form.
- Final observation cutoff: 5 December 2026 at 23:59:59 Asia/Tbilisi time.
- Result: pending completion of the observation period.

The frozen design, thresholds and decision rules remain
unchanged.

### AI feature preparation

The team selected a narrowly scoped AI Reporting Guide
to help students understand application access, equipment
selection, reporting and submission outcomes.

The feature is recorded in Decision 27 in DECISIONS.md.

Prompt V0 and ten initial evaluation cases have been
completed and committed.

The feature is not deployed, and no improvement in
activation or AI evaluation performance is claimed.

### Lab 8 deliverable evidence

- [Field-week readout](../analytics/break-readout.md)
- [Experiment 1](../experiments/experiment-1.md)
- [Decisions 26 and 27](../../DECISIONS.md)
- [AI Prompt V0](../evals/prompt-v0.md)
- [Initial ten-case evaluation set](../evals/eval-set.md)

### Outstanding evidence and carryover

- Confirm original participant eligibility and website-opening status.
- Conduct the follow-up conversations identified in the readout.
- Confirm Experiment 1 participant eligibility and actual invitation times.
- Monitor genuine independent participant activity.
- Evaluate Experiment 1 after its frozen observation period.
- Expand and formally evaluate the AI feature during Lab 9.

The original Sprint 2 prediction remains unchanged.

No internal or artificial reporting activity will be
counted as genuine adoption.
