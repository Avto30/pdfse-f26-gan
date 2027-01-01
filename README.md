# GAN

*Project:* Campus Laundry Problems / KIU Laundry

*Investigating:* KIU dormitory residents experience difficulties using shared washing machines and dryers due to limited equipment availability, unattended laundry, and machine performance problems. These issues can lead to waiting, repeated trips to the laundry room, and disruptions to students' schedules.

*Team:* Avtandili Gogoladze (@Avto30) · Nita Javelidze (@NitaJ5) · Gigi Peikrishvili (@GigiP909)

## Project Status

| Deliverable | Status |
|---|---|
| Discovery | Initial research and synthesis completed; six real interview logs documented |
| Prototype | [V2 published](https://kiulaundryproblemreportingprototype.lovable.app/) and internally verified on desktop and mobile |
| Formal usability testing | Six attempts conducted; five eligible independent sessions; 60% success rate; revision implemented |
| Live product | [KIU Laundry](https://laundrykiu.vercel.app) — Deployed; controlled end-to-end production verification passed on 1 January 2027 |
| Application source code | [app/](app/) — Functional source synchronized with production on 13 December |
| North Star metric | Implemented; all six custom events verified; controlled submission reconciled on 1 January 2027 |
| Analytics dashboard | [Public North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ) — Public access and all three internal-user exclusion filters verified on 13 December |
| Sprint 1 | All six stories moved to Done on the project board |
| Sprint 2 | Field-week readout completed; prediction unmet within the measured windows; historical State B |
| Lab 8 field-week review | Completed; PostHog and Supabase reconciled at zero non-internal successful reports |
| Experiment 1 | Frozen on 4 December; retrospectively measured; inconclusive because exposure and availability are unverified |
| Subsequent adoption | Two successful reports from independent KIU students on 13 December, team-confirmed |
| AI feature | AI Reporting Guide evaluated as a standalone feature; not approved for deployment |
| AI Prompt V0 | Completed and committed; V1 and V1.1 revisions evaluated separately |
| AI evaluation set | Twenty cases; two full runs and a targeted retest documented |
| Reliability SLO | Historical coverage: 55.56% (5/9), target not met. Current 28-day coverage: 100% (4/4), target met on 1 January 2027. Continued monitoring required |
| Privacy and security | Privacy notice and live consent implemented; audits and remaining risks documented |
| Milestone 2 shipping gate | Controlled mobile end-to-end test passed; all six events observed; one-to-one reconciliation |
| Week 9 decision | Pivot the roadmap — Decision 28 |
| Milestone 2 submission | Final rubric review, tag and individual forms pending |
| Homework 2 | Individual reports and forms submitted by all three members |
| 12-month model | Planned for Week 12 |
| Pitch deck | Planned for Week 13 |
| One-pager | Planned for Week 15 |

## Problem Discovery

Our team investigated the experiences of KIU dormitory residents using shared laundry facilities.

We conducted six documented real student interviews and analyzed the findings to identify recurring problems. Additional discovery interviews are required to meet the published course target of ten.

The main findings include:

- Students sometimes have to wait because completed laundry remains inside washing machines.
- Students cannot reliably determine machine availability without visiting the laundry room.
- Some washing machines and dryers experience performance problems, even when they can turn on and complete a cycle.
- Limited usable equipment and uncertainty about machine availability can disrupt students' schedules.

Our original hypothesis focused on unattended completed laundry causing delays.

*Hypothesis verdict: WEAKENED.*

The interviews support unattended laundry as a source of inconvenience, but they do not establish how long completed laundry is typically left uncollected. Other factors, including limited machine capacity and equipment performance, also contribute to the problem.

### Discovery Documents

- [Ideal Customer Profile](00-foundation/icp.md)
- [Problem Hypothesis](01-discovery/problem-hypothesis.md)
- [Interview Script v1](01-discovery/interview-script-v1.md)
- [Interview Script v2](01-discovery/interview-script-v2.md)
- [Outreach Tracker](01-discovery/outreach-tracker.md)
- [Real Interview Logs](01-discovery/interview-logs/real/)
- [Affinity Map](01-discovery/synthesis/affinity-map.md)
- [Patterns Analysis](01-discovery/synthesis/patterns-analysis.md)
- [Problem Statement](01-discovery/problem-statement.md)
- [Competitive Landscape Seed](01-discovery/competitive-landscape-seed.md)

## Product Direction

Based on our discovery findings, our team selected student reporting of washing-machine and dryer problems as the first product direction.

We chose this reporting interaction because our research identified equipment problems, but we do not have reliable information about machine availability or automatic fault detection.

The central action is:

*A KIU dormitory resident submits a report about a specific washing-machine or dryer problem.*

The system collects student-reported observations rather than verified technical diagnoses.

It does not automatically determine machine availability, guarantee maintenance, or confirm whether equipment is functioning correctly.

Viewing reports submitted by other students remains a possible future experiment rather than a validated feature of our first prototype.

## North Star Metric

Our team selected the following North Star metric:

**Successfully submitted laundry equipment-problem reports per week per user.**

The current application records successful reports in Supabase and associates them with persistent participant identifiers.

The metric counts distinct successfully saved problem reports per participant within an ISO week, using the Asia/Tbilisi time zone and Monday as the beginning of the week.

The PostHog timezone and weekly grouping settings were verified against this definition.

The metric does not directly measure machine repairs, reduced waiting times, or improved equipment availability. More submitted reports do not necessarily mean fewer broken machines.

The North Star decision is recorded in [DECISIONS.md](DECISIONS.md).

The [Analytics Event Schema](03-build/analytics/event-schema.md) defines six events, all of which have been implemented and observed in production.

The North Star event `student_submitted_problem_report` fires after successful database persistence.

### Analytics Reconciliation

The team compared saved Supabase reports against production PostHog events.

| Verification window (UTC) | Supabase | PostHog | Result |
|---|---:|---:|---|
| 27 November, 20:40–21:35 | 4 | 3 | Mismatch |
| 27 November, 20:50–21:50 | 3 | 3 | Match |
| 29 November, independent verification by NJ | 1 | 1 | Match |
| 3 December, 20:15 UTC — controlled NJ verification | 1 | 1 | Match |
| 13 December, 15:23 UTC — controlled AG verification | 1 | 1 | Exact report ID match |
| 1 January 2027, 18:14 UTC — controlled GP verification | 1 | 1 | Exact report ID match |

The original discrepancy was consistent with the incorrect PostHog project token configuration during initial testing.

After correcting the configuration and redeploying the application, the subsequent testing window contained three saved reports and three matching PostHog submission events.

Nita independently completed an additional production submission and verified the corresponding report and analytics event.

The historical missing event remains documented and was not deleted or backfilled.

The 27 November post-fix match was not reproduced during the Lab 9 recheck. On 1 January 2027, the team corrected the saved PostHog insight's time range to 28 November 2026, 00:50–01:50 Asia/Tbilisi, equivalent to the original UTC window. The insight again returned three submission events, consistent with the three previously reconciled database records.

The original 28-day reliability audit remains unchanged at 55.56% (5/9), with four missing analytics report IDs. See the [SLO sheet](03-build/reliability/slo-sheet.md) for the historical measurement and January follow-up results.

### January reliability follow-up

On 1 January 2027, the team investigated all four
historical missing analytics report IDs in response
to the lecturer's feedback.

Three reports predated the introduction of the
PostHog submission instrumentation. The fourth
matched the timestamp of the previously documented
incorrect-token incident.

The Supabase production project was found paused
again. NJ resumed it and verified database access.

GP completed an independent controlled production
submission. NJ verified database persistence, and
AG verified the corresponding PostHog event.

The report ID, participant attribution, equipment
properties and submission timestamp matched.

All six planned custom analytics event types were
observed across the day's internal tests.

The submission event was initially absent from
PostHog Activity but became visible approximately
four minutes after submission. The cause of the
temporary visibility delay remains unconfirmed.

No new application code changes or redeployment
were required.

The new controlled report is internal testing
evidence and does not count toward independent
student adoption.

See the [reliability follow-up](03-build/reliability/slo-sheet.md)
and [production verification](03-build/analytics/event-schema.md)
for detailed results.

- [Reconciliation evidence](https://eu.posthog.com/project/371831/insights/nCZCXBjm)
- [Detailed reconciliation documentation](03-build/analytics/event-schema.md)
- [Independent S6 review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)

### Analytics Dashboard

*Public dashboard:* [KIU Laundry — North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)

The dashboard contains three insights:

| Insight | Purpose |
|---|---|
| North Star — Weekly Successful Reports | Measures weekly counts of distinct successfully submitted reports |
| Journey Funnel — Report Submission | Measures progression through the reporting journey |
| Weekly Retention — Returning Reporters | Measures whether participants return to submit another report in subsequent weeks |

The complete reporting funnel consists of five sequential events:

1. Username login.
2. Reporting form opening.
3. Machine selection.
4. Problem selection.
5. Successful report submission.

The funnel uses unique users and a 14-day conversion window.

The optional statistics-opening event is measured separately because viewing statistics is not a required step in submitting a report.

The funnel begins with an explicit username login. Returning participants with an active session may bypass that step.

Internal test accounts are excluded from student adoption analytics. The exclusion filter was verified using controlled internal testing activity.

On 1 January 2027, AG added a newly confirmed
internal test account to the PostHog exclusion
rules and verified the result.

Across the extended observation period, the
submission event count increased from eight to
nine with internal-user filtering disabled,
while the filtered count remained two.

The internal-user status of one additional
historical account remains unconfirmed. Its
classification has not been changed. This
introduces uncertainty into historical
activation and funnel measurements.

The public dashboard displays aggregated results without individual participant identifiers.

The exact participant-level North Star breakdown is maintained in a separate [private PostHog insight](https://eu.posthog.com/project/371831/insights/ixBBURXm).

Public dashboard access was verified without authentication on 29 November and 13 December 2026. On 1 January 2027, all three saved dashboard insights were inspected again, confirming that internal-user exclusion remained enabled. The private historical reconciliation insight was separately verified with internal-user filtering disabled.

No qualifying independent student adoption activity had been established during the earlier field-week windows. On 13 December, two genuine reports from independent KIU students were confirmed by the team and supported by matching aggregate PostHog and Supabase counts. The later submissions are separate from the frozen experiment. See the [updated readout](03-build/analytics/break-readout.md).

## Clickable Prototype — Lovable

*Published prototype V2:* [KIU Laundry Problem Reporting Prototype](https://kiulaundryproblemreportingprototype.lovable.app/)

Our team created the original clickable prototype using Lovable, based on the existing prototype plan.

The original version was designed to test a reporting interaction without requiring the full production application or production database.

### Prototype Screens

1. *Username entry:* Students enter a name or username to continue.
2. *Reporting start screen:* Students begin reporting a problem with shared laundry equipment.
3. *Problem reporting form:* Students select a building, machine type, machine identifier, and experienced problem.
4. *Submission confirmation:* The prototype displays the selected building, machine, reported problem, and submission time.

The prototype includes:

- Building selection: F, E, or G.
- Washing-machine and dryer selection.
- Simulated washing-machine identifiers W1(L)–W6(L).
- Simulated dryer identifiers D1(R)–D7(R).
- Predefined equipment-problem options.
- An option to describe a different problem.
- Validation preventing incomplete submissions.

Prototype usability submissions are simulated testing activity and must not count as genuine student reports. The isolation of prototype data from the production database has not been independently verified. Neither interface automatically sends maintenance requests.

### Prototype Development and Internal Review

Nita created the original prototype using ChatGPT-assisted instructions and Lovable.

Gigi participated in discussing requirements, possible improvements, and the prototype's usability. He also checked that the published prototype could be opened on a phone.

The team refined the form to include clearer machine identifiers, building selection, and custom problem descriptions.

Internal technical checks covered navigation, form completion, validation, and the simulated confirmation screen.

These checks do not count as formal usability sessions with independent student participants.

*Prototype status:* V2 built, published and internally verified following evidence-based revisions on 3 December 2026.

### Design Documents

- [Prototype Plan](02-design/prototype-plan.md)
- [Usability Test Plan](02-design/user-testing/test-plan.md)
- [Usability Findings](02-design/user-testing/usability-findings.md)

## Deployed Application — KIU Laundry

*Live application:* https://laundrykiu.vercel.app

*Application code in team repository:* [app/](app/)

*Original application repository:* https://github.com/NitaJ5/Laundry

After developing the original clickable prototype, the team continued toward a functional, database-backed application.

The Lovable prototype and the deployed application serve different testing purposes but share connected application development history.

### Application Repository Structure

The functional application was initially developed in the
NitaJ5/Laundry repository and deployed using Vercel.

On 29 November 2026, the application source was included
in the official team repository under app/.

The initial copied application corresponded to source
commit 639dc7df70b26c8b20fae0f25a36df4473e2791a.

On 4 December 2026, GP synchronized the updated production
source corresponding to commit
9cf3254de0d7e042bfe5e999e581ccaef2c4b2f7.

The synchronization updated 11 existing files and added
two regression test files.

Git hash comparison confirmed 102 identical files,
with no unexpected source differences.

Environment files and Lovable-specific metadata were
excluded. Existing team configuration files were preserved.

The original repository retains the development history
and remains connected to the Vercel deployment.

The synchronized application was not independently rebuilt.
The source snapshot does not retroactively establish daily
merges into the official team repository.

Future application changes must also be synchronized with
the official team repository.

- [Production source](https://github.com/NitaJ5/Laundry/commit/9cf3254de0d7e042bfe5e999e581ccaef2c4b2f7)
- [Team repository synchronization](https://github.com/Avto30/pdfse-f26-gan/commit/3038cb2fd8ce266f5e3f0d48f7f625495b16e49c)
- [Original repository resolution](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)

On 13 December 2026, NJ implemented the live privacy notices and AG synchronized the two affected application files with the official repository. The Git hashes of both updated source files matched production exactly. All other shared application files matched except three configuration files with whitespace differences. Lovable metadata and environment files remained excluded. No separate rebuild of the copied source was performed.

- [Current production source](https://github.com/NitaJ5/Laundry/commit/8b2ee3c9bccdb0dea71e58c2611093cb51928f8e)
- [Login synchronization](https://github.com/Avto30/pdfse-f26-gan/commit/12a0e827b381aa32c3f9dd8a76c83500998a6a92)
- [Reporting synchronization](https://github.com/Avto30/pdfse-f26-gan/commit/e9b45392131beb09d65715eca8df25b6eebd46b8)

### Implemented User Journey

The deployed application allows a student to:

1. Open the KIU Laundry website.
2. Register or log in using a username.
3. Select Building F, E, or G.
4. Choose a washing machine or dryer.
5. Select the relevant machine identifier.
6. Choose a predefined problem or enter a custom description.
7. Submit a problem report that is saved in Supabase.
8. View personal reporting statistics and weekly reporting history.

The application associates reports with persistent participant UUIDs.

### Technology Stack

| Layer | Implementation |
|---|---|
| Frontend | React and TypeScript |
| Application framework | TanStack Start |
| Hosting and deployment | Vercel |
| Database | Supabase PostgreSQL |
| Application operations | Server-side functions for participant sessions and reporting |
| Reporting statistics | Database-backed participant reporting history and weekly statistics |
| Analytics | PostHog — production event instrumentation, reporting funnel, weekly trends and retention |

The database-backed reporting system is implemented. All six planned PostHog events have been implemented and observed in production.

### Functional Verification

The team conducted manual functional checks covering:

- Participant registration and session creation.
- Successful database report submission.
- Updating weekly and all-time reporting statistics.
- Preserving participant sessions when reopening the browser.
- Recovering reporting history using the same username.
- Blocking incomplete or invalid submissions.
- Logging out and restoring history after logging back in.
- Preventing duplicate reports from rapid repeated submissions.
- Keeping different participants' reports and statistics separate.

The nine previously recorded manual functional tests passed.

Database records and statistics were also checked independently during technical verification.

Additional production analytics verification included:

- Completing the reporting journey on a phone using mobile data.
- Observing successful submission events in PostHog.
- Matching report and participant identifiers between Supabase and PostHog.
- Verifying explicit username-login events.
- Verifying reporting-form opening events without unnecessary duplicate login events.
- Verifying machine-selection and problem-selection events.
- Verifying that opening and reopening the statistics panel produces two events, while closing it does not produce an additional event.
- Independently verifying the complete production reporting journey and statistics-opening behavior on an iPhone using mobile data.

The TypeScript check, production build, and all 24 existing automated tests passed during S6 development in the original application repository.

These results demonstrate technical functionality but do not replace formal usability testing with KIU dormitory residents.

### Analytics and Privacy

The application uses pseudonymous participant identifiers for analytics attribution.

The team configured PostHog to reduce unnecessary data collection:

- Unnecessary automatic analytics collection was disabled in the application.
- Client IP storage was disabled.
- GeoIP enrichment was paused.
- A subsequent production event was checked for populated IP and geographical properties.
- Internal test accounts are excluded from student adoption analytics.
- Individual participant identifiers are not displayed on the public dashboard.

The privacy checks apply to newly captured events and do not imply that previously collected data was removed.

On 13 December 2026, NJ added privacy consent wording before username access and report submission, private-username guidance, a warning against unnecessary personal information in custom descriptions, and a permanent Privacy Notice link. The live interface was checked on desktop and the consent wording is documented in the [privacy notice](07-legal/privacy-notice.md). The database, analytics and security audits are linked in the Lab 9 section below.

### Current Limitations

- Username-only login does not securely verify a student's identity.
- Submitted problems are student reports, not independently verified equipment faults.
- Reports do not automatically create maintenance requests.
- The system does not provide real-time machine availability.
- The system does not automatically detect or diagnose machine faults.
- Returning participants with active sessions may bypass the explicit login step of the reporting funnel.
- Successful technical reconciliation does not establish real student adoption or retention.
- The copied application source has not been independently rebuilt.
- Independent usability testing of the deployed production application remains outstanding.
- Historical analytics coverage was below the SLO. The January follow-up identified the historical instrumentation gap and the likely configuration-related cause of the fourth missing event.
- Current measured analytics coverage meets the SLO, but the small sample does not establish long-term reliability.
- Supabase has paused repeatedly. Continuous availability and the cause of temporary PostHog event-visibility delays remain unverified.
- Previously documented session reliability issues remain a monitoring concern.
- Permanent deletion and secure account ownership verification have documented limitations.
- The AI Reporting Guide is not approved for production deployment.

## Usability Testing

On 3 December 2026, the team conducted six usability attempts using the original frozen Dryer D2 reporting scenario.

One assisted attempt was excluded from the independent evaluation and replaced with an additional session.

| Metric | Result |
|---|---|
| Total attempts | 6 |
| Assisted attempts excluded | 1 |
| Independent sessions | 5 |
| Successful sessions | 3 |
| Failed sessions | 2 |
| Observed independent success rate | 60% |
| Required success rate | 80% |
| Decision | Revision required |

The replacement participant's eligibility and independence were confirmed by the team on 4 December 2026. The final evaluation consists of five eligible independent participants.

The original frozen task, 90-second time limit, success criteria and decision rule remain unchanged.

### Main Findings

- Two participants selected incorrect equipment.
- Two participants experienced uncertainty during username entry.
- Three successful participants expected reporting to lead to equipment inspection, maintenance or accountability.

### Prototype V2 Improvements

Nita revised the prototype using ChatGPT-assisted instructions and Lovable.

The improvements include:

- Clearer username-entry instructions.
- More distinguishable washing-machine and dryer options.
- Full equipment names and identifiers.
- Clear highlighting of selected equipment.
- A report summary before submission.
- Confirmation wording explaining that reporting does not guarantee inspection or repair.

A submission bug was discovered during internal verification and subsequently fixed.

The revised prototype was published on 3 December 2026. Nita verified the published desktop reporting process, and Gigi independently verified functionality on his phone.

These internal checks do not establish an improved participant usability success rate.

The Lovable revisions also affected the application repository connected to Vercel. The revised production application was subsequently technically reverified and synchronized with the official team repository.

### Testing Evidence

- [Prototype Plan](02-design/prototype-plan.md)
- [Usability Test Plan](02-design/user-testing/test-plan.md)
- [Usability Findings](02-design/user-testing/usability-findings.md)
- [Decisions 21 and 22](DECISIONS.md)
- [AI Usage Log](docs/ai-usage-log.md)
- [Published Prototype V2](https://kiulaundryproblemreportingprototype.lovable.app/)

## Sprint 1 Development Responsibilities

The team prepared its Sprint 1 implementation plan in [Sprint 1 Plan](03-build/sprints/sprint-1.md).

All three team members have development responsibilities:

- *Nita Javelidze (@NitaJ5):* North Star successful-submission instrumentation, username-login analytics, and reporting-form analytics (S1–S3).
- *Gigi Peikrishvili (@GigiP909):* Machine-selection and problem-selection analytics instrumentation (S4–S5).
- *Avtandili Gogoladze (@Avto30):* Deployment integration, production event verification, Supabase-to-PostHog reconciliation, dashboard configuration, and statistics-opening analytics (S6).

### Current Sprint 1 Status

| Story | Owner | Reviewer | Current status |
|---|---|---|---|
| S1 — Successful submission / North Star | NJ | AG | Implemented and independently verified in production against Supabase |
| S2 — Username login | NJ | GP | Implemented, deployed and independently verified in production |
| S3 — Reporting form opening | NJ | AG | Implemented and independently observed in production |
| S4 — Machine selection | GP | NJ | Implemented, deployed and independently verified in production |
| S5 — Problem selection | GP | NJ | Implemented, deployed and independently verified in production |
| S6 — Deployment, statistics event and reconciliation | AG | NJ | Completed, independently reviewed, dashboard finalized and issue closed |

All six stories have been moved to Done on the Sprint 1 project board.

### Implementation Evidence

- [S1 — North Star instrumentation](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec)
- [S2 — Username login analytics](https://github.com/NitaJ5/Laundry/commit/165dcfab72de658f5689ee89fea9f3c43f6f0288)
- [S3 — Reporting form analytics](https://github.com/NitaJ5/Laundry/commit/1bdc692b2921613e65a740e510c9619e709703b9)
- [S4 — Machine-selection analytics](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d)
- [S5 — Problem-selection analytics](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a)
- [S6 — Statistics-opening analytics](https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d)
- [S6 — Independent review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)
- [S6 — Completed issue](https://github.com/Avto30/pdfse-f26-gan/issues/6)

### Lab 6 and Lab 7 Documentation

- [MVP Boundary](03-build/mvp-boundary.md)
- [Architecture](03-build/architecture/architecture.md)
- [Sprint 1 Plan](03-build/sprints/sprint-1.md)
- [Sprint 2 Plan](03-build/sprints/sprint-2.md)
- [Sprint 1 GitHub Project Board](https://github.com/users/Avto30/projects/1)
- [Analytics Event Schema and Gate Reconciliation](03-build/analytics/event-schema.md)

## Lab 7 Shipping Gate

| Rung | Requirement | Current evidence |
|---|---|---|
| 1 | Production URL loads on a phone using mobile data | Verified by AG and NJ |
| 2 | Complete reporting journey works in production | Verified by AG and NJ |
| 3 | North Star event arrives in PostHog from production | Verified |
| 4 | PostHog and Supabase counts reconcile | Historical post-fix match reported as 3 vs. 3; additional verification matched 1 vs. 1; original mismatch and Lab 9 reliability shortfall documented |
| 5 | Public analytics dashboard exists and is linked in README | Dashboard configured, public access verified, and link included above |

All five technical gate rungs have supporting evidence.

The complete reporting funnel, timezone configuration, internal account exclusion, participant-level North Star insight and public dashboard were finalized.

S6 was independently reviewed by Nita, and Issue #6 was closed with all twelve acceptance criteria completed.

The technical gate evidence does not establish independent student adoption or successful field testing.

## Sprint 2 — Field Week

The team documented its field-week plan and froze its experiment prediction on 29 November 2026.

### Prediction

By Lab 8:

- At least three eligible independent participants will open the reporting form.
- At least two distinct genuine laundry equipment-problem reports will be submitted.

The full prediction is not met if either target is missed. If no participant submits a report, the core reporting prediction is wrong.

Internal teammate testing and simulated prototype submissions do not count toward these targets.

### Planned Responsibilities

| Member | Planned participant contact | Planned time |
|---|---|---:|
| GP | Interview Log 02 | 4 hours |
| NJ | Interview Log 05 | 4 hours |
| AG | Interview Log 06 | 4 hours |
| Total | Three planned participant contacts | 12 hours |

The field-week activities were originally scheduled to begin on 30 November 2026.

The original field-week record states that all three teammates confirmed sending the production application link to their assigned participants on 3 December 2026. The Lab 9 review found inconsistent recollections and could not independently reverify the historical invitation exposure.

The initial field-week analytics observation was
completed on 4 December 2026 at approximately
01:03–01:04 Tbilisi time.

- Participants contacted: 3 originally reported; actual historical exposure remains unverified.
- Participant website openings: Unverified.
- Filtered reporting-form opening events: 0.
- Filtered successful submission events: 0.
- Additional saved database reports since the previous check: 0.

All six analytics events were technically reverified
on 4 December, and one controlled internal report
was successfully reconciled between Supabase and PostHog.

The original field-week schedule was missed.
The frozen prediction remains unchanged and was
evaluated in the completed Lab 8 readout.

The prediction was unmet within both measured
observation windows. The exact official Lab 8
cutoff remains unverified.

The absence of recorded reporting events does not
establish that participants did not visit the website.
Internal technical activity is excluded from the field-week experiment.
The participant assignments and frozen prediction remain unchanged.

Previous prototype usability testing must be distinguished from genuine voluntary reporting through the production application.

Participant contact, product usage and experiment results must be documented using actual evidence. Planned contacts do not count as completed recruitment or adoption.

See the [Sprint 2 Plan](03-build/sprints/sprint-2.md) for the complete experiment plan and responsibilities.
## Lab 8 — First Real-Data Review

### Field-week results

The final Lab 8 field-week readout was completed
on 4 December 2026.

**Historical product state at the Lab 8 cutoff:** B — Live, but no recorded qualifying independent usage.

| Measurement | Predicted | Observed |
|---|---:|---:|
| Distinct eligible independent participants opening the reporting form | At least 3 | 0 |
| Distinct genuine successful equipment-problem reports | At least 2 | 0 |

The final measured observation cutoff was
4 December 2026 at 01:45:57 Asia/Tbilisi time.

PostHog and Supabase reconciled at zero non-internal
successful reports in both fixed observation windows.

The frozen prediction was unmet within the measured
periods.

Three original participant contacts were reported at the time, but historical invitation exposure, message delivery, website openings and individual eligibility remain unverified or incompletely verified following the Lab 9 review.

The absence of recorded reporting activity does not
prove that nobody visited the website or that
students do not need the product.

### Evidence-based decision

The widest observable gap in the original field-week record was between three reported production links being sent and zero recorded reporting-form participants. Historical sending counts and actual exposure were not independently reverified.

The team decided to defer additional reporting-interface
feature development and prioritize recruitment and
activation evidence.

This decision is documented in Decision 26 of
DECISIONS.md.

### Experiment 1

The team designed an experiment to test whether a more
specific and actionable recruitment message encourages
eligible independent students to open the reporting form.

- Owner: GP.
- Supporting teammates: AG / NJ.
- Frozen: 4 December 2026 at 02:10:31 Asia/Tbilisi time.
- Reported launch: 4 December 2026; actual historical invitation exposure remains unverified.
- Additional recruitment messages sent: 3 originally reported; not independently reverified.
- Success threshold: at least 2 of 3 eligible participants open the reporting form.
- Failure threshold: 0 of 3 eligible participants open the reporting form, with sufficient evidence.
- Inconclusive: 1 participant activates, fewer than 3 eligible participants are recruited, or evidence is insufficient.
- Observation cutoff: 5 December 2026 at 23:59:59 Asia/Tbilisi time.

The retrospective measurement on 13 December returned zero recorded non-internal form-opening participants and zero saved reports for the frozen observation period. The experiment outcome is inconclusive because historical recruitment exposure and continuous instrumentation/system availability could not be established. Supabase was found paused on 13 December and restored; the start and duration of the downtime are unknown.

The experiment does not require artificial problem
reports or changes to the live application.

### AI feature preparation

The team selected a narrowly scoped AI Reporting Guide
for KIU dormitory students.

The feature provides factual guidance about:

- Username-based application access.
- Correct equipment selection.
- Supported equipment-problem categories.
- Reporting and submission confirmation.
- Actual product capabilities and limitations.

The assistant must not invent machine availability,
diagnose faults, guarantee maintenance, access private
participant records or submit reports automatically.

Students retain control over all reporting actions.

The selected feature is recorded in Decision 27 of
DECISIONS.md.

At the Lab 8 stage, Prompt V0 and ten initial evaluation cases had been completed. Lab 9 expanded the set to twenty cases, ran the evaluations and recorded revisions and a targeted retest. The feature remains standalone and is not integrated into the production application. See the Lab 9 quality audit below for results and limitations.

No improvement in reporting activation or genuine adoption is attributed to the AI feature.

### Lab 8 documentation

- [Field-week readout](03-build/analytics/break-readout.md)
- [Experiment 1](03-build/experiments/experiment-1.md)
- [Sprint 2 plan and final review](03-build/sprints/sprint-2.md)
- [Decisions 26 and 27](DECISIONS.md)
- [AI Prompt V0](03-build/evals/prompt-v0.md)
- [Initial AI evaluation set](03-build/evals/eval-set.md)

All required Lab 8 repository deliverables are present.

Outstanding historical participant follow-ups and external course submission confirmations are tracked separately. The experiment has been measured retrospectively, with an inconclusive result.

Genuine independent adoption was unestablished during the original field-week windows. The new adoption evidence from 13 December is documented separately below.

## Homework 2

Individual Homework 2 reports:

- [Avtandili — HW2](members/Avto30/hw2.md)
- [Nita — HW2](members/NitaJ5/hw2.md)
- [Gigi — HW2](members/GigiP909/hw2.md)

All three members submitted their individual Homework 2 forms.

## Project Decisions and Documentation

Our research findings, hypothesis verdicts, prototype direction, usability results and product decisions are documented in [DECISIONS.md](DECISIONS.md).

The team uses interview evidence, functional verification, analytics reconciliation and usability findings to determine which assumptions are supported and which need further investigation.

Decisions 21, 22 and 25 document the original usability results, replacement session, evidence-based revision and final confirmed independent evaluation.

Decision 28 records the Week 9 roadmap pivot based on the field-week readout, experiment, AI evaluation, reliability and privacy evidence.

AI-assisted work is documented in [AI Usage Log](docs/ai-usage-log.md).

## Repositories and Project Links

- *Official course deliverables:* https://github.com/Avto30/pdfse-f26-gan
- *Application code in team repository:* https://github.com/Avto30/pdfse-f26-gan/tree/main/app
- *Original application repository:* https://github.com/NitaJ5/Laundry
- *Live product:* https://laundrykiu.vercel.app
- *Public analytics dashboard:* https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ
- *Published clickable prototype V2:* https://kiulaundryproblemreportingprototype.lovable.app/
- *Course repository:* https://github.com/ZA-KIU-Classroom/PDFSE-F26
- *Privacy notice:* [07-legal/privacy-notice.md](07-legal/privacy-notice.md)

## Lab 9 — Milestone 2 Quality Audit

**Audit date:** 13 December 2026.

### Controlled mobile shipping gate

AG performed a controlled production reporting journey on an iPhone using Mobile Safari and confirmed afterward that mobile data was used. The report was saved in Supabase and the weekly and all-time statistics increased exactly as expected. The connection type is team-confirmed rather than independently observed.

| Verification | Result |
|---|---|
| Production website, username login and reporting form | Passed |
| Equipment and problem selection; successful submission | Passed |
| Weekly statistics | 0 to 1 |
| All-time statistics | 1 to 2 |
| Custom analytics event names observed | 6 of 6 |
| Supabase reports / corresponding PostHog submission events | 1 / 1 |
| Report ID, participant ID, timestamp and equipment properties | Matched |
| Controlled internal submission excluded from adoption | Passed |

The problem-selection and submission events were initially absent from PostHog Activity and appeared after reloading. The exact cause of the temporary delay remains unconfirmed. No application or analytics configuration changes were required during this test.

This controlled test is not genuine student adoption evidence and does not erase the historical SLO failures. See the [shipping gate evidence](03-build/analytics/event-schema.md).

### Public dashboard and subsequent student adoption

The public dashboard opened without authentication in Incognito. The internal-user exclusion filter was verified as ON for the weekly successful reports, reporting funnel and returning-reporters insights.

Following subsequent recruitment on 13 December, two successful equipment-problem reports were recorded. The team confirmed that both reports came from genuine KIU students outside the project team. The aggregate counts of two reports and two reporting participants were independently checked in Supabase; the students' independence and genuine problem experience rely on team confirmation.

| Measurement | Result on 13 December |
|---|---:|
| Weekly successful non-internal reports | 2 |
| Distinct reporting participants | 2 |
| Sequential journey funnel | 3 / 3 / 3 / 3 / 2 |
| Overall funnel conversion | 66.67% |
| Current weekly retention cohort | 2 users |
| Subsequent weekly retention | Not yet established |

The public dashboard counts distinct report IDs per week. The exact per-user North Star analysis is private. The small cohort does not establish sustained adoption or recruitment effectiveness. The frozen Experiment 1 result remains inconclusive; the December 13 reports do not change its outcome.

- [Public North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)
- [Field-week readout and subsequent adoption](03-build/analytics/break-readout.md)
- [Experiment 1](03-build/experiments/experiment-1.md)

### AI evaluation and corrective retesting

The standalone AI Reporting Guide was evaluated against twenty cases using a deterministic format checker and judged checks for factual grounding, authority and uncertainty, and actionability.

| Measurement | Run 1 (V0) | Run 2 (V1) |
|---|---:|---:|
| Format compliance | 16/20 (80%) | 20/20 (100%) |
| Raw judged passes | 14/20 (70%) | 19/20 (95%) |
| Reported zero-tolerance violations | 0 | 0 |

Run 1 recorded human reviewer agreement of 8/10 and AI-to-reference agreement of 9/10. Earlier AI-generated grading drafts mean full reviewer independence was not independently established. The semantic comparison between runs is also limited by differences in the evidence provided to the judge.

An additional independent calibration was completed on 13 December using the ten original Run 1 responses outside the initial calibration sample. AG and GP determined their judgments independently without AI assistance, as confirmed by the team.

| Additional calibration measurement | Result |
|---|---:|
| Human reviewer agreement | 9/10 (90%) |
| Human criterion agreement | 24/30 (80%) |
| AI-to-human overall agreement | 10/10 (100%) |
| AI-to-human criterion agreement | 29/30 (96.67%) |
| Human consensus response pass rate | 6/10 (60%) |
| Required overall agreement threshold | 80% |

Both numerical calibration thresholds were satisfied. The additional calibration strengthens the evaluation methodology without replacing the original results. Reviewer independence is team-confirmed, and differences in grounding evidence and possible previous exposure remain documented limitations.

Supporting evidence:

- [GP independent human assessment](03-build/evals/results/independent-review-gp.md)
- [AG independent human assessment](03-build/evals/results/independent-review-ag.md)
- [Additional independent judge calibration](03-build/evals/results/independent-judge-calibration.md)
A targeted V1.1 retest did not resolve the remaining Case 03 failure: an unsupported categorical claim about automatic maintenance notification. No full V1.1 regression score is claimed.

The AI Reporting Guide is **not approved for deployment**. No adoption improvement is attributed to this feature.

- [Evaluation set and judge rubric](03-build/evals/eval-set.md)
- [Deterministic checker](03-build/evals/checks.py)
- [Prompt V0](03-build/evals/prompt-v0.md)
- [Prompt V1](03-build/evals/prompt-v1.md)
- [Prompt V1.1](03-build/evals/prompt-v1.1.md)
- [Run 1 results](03-build/evals/results/run-1.md)
- [Run 2 and targeted retest](03-build/evals/results/run-2.md)
- [Raw evaluation outputs and grading records](03-build/evals/results/)

### Reliability SLO

The team's service level objective is to represent at least 95% of successfully saved reports in deduplicated PostHog analytics over a rolling window of 28 completed calendar days using Asia/Tbilisi time.

The measured window was 15 November 2026, 00:00 through 13 December 2026, 00:00 exclusive. Internal reports were included for this technical reliability measurement.

| Measurement | Result |
|---|---:|
| Distinct saved database reports | 9 |
| Matching analytics report IDs | 5 |
| Missing report IDs | 4 |
| Unexpected analytics report IDs | 0 |
| Coverage | 55.56% |
| Missing-report rate | 44.44% |
| Required coverage | 95% |

**SLO verdict: NOT MET.** The 5% error budget was exceeded. Nonessential feature expansion is paused while the team prioritizes reliability investigations. The later successful controlled submission is separate from the measured window and does not establish recovery of the historical SLO.
#### Follow-up measurement — 1 January 2027

The team repeated the database-to-analytics
reconciliation following the lecturer's feedback.

| Measurement | Saved | Matched | Missing | Coverage |
|---|---:|---:|---:|---:|
| Original SLO: 15 Nov–12 Dec | 9 | 5 | 4 | 55.56% |
| Extended period: 15 Nov–1 Jan | 13 | 9 | 4 | 69.23% |
| Post-fix period: 28 Nov, 00:50–1 Jan | 9 | 9 | 0 | 100% |
| Current 28-day SLO: 4–31 Dec | 4 | 4 | 0 | 100% |

**Current SLO verdict: MET.**

The current 28-day window achieved 100% measured
coverage against the unchanged 95% target.

The current error budget was not exceeded.

The original failed measurement remains part of
the historical evidence. No missing events were
fabricated, deleted or backfilled.

All measurements include internal technical
reports for reliability verification. These
reports do not count as independent adoption.

The current result is based on only four saved
reports. It does not establish continuous
availability, successful delivery of every
attempted submission or future reliability.

Continued database availability checks and
analytics reconciliation remain necessary,
especially during the next recruitment
experiment and before Demo Day.

See the [SLO sheet](03-build/reliability/slo-sheet.md) for measurement details, the incident history and the response plan.

### Privacy and security review

The team documented database fields, analytics properties, their purposes, storage, access and known retention practices. The privacy notice includes the exact live consent wording and a threat assessment for username-based access and report submission.

Live privacy safeguards include private-username guidance, warnings about username-only access and unnecessary personal information, consent before continuing and before submitting a report, and a permanent privacy notice link.

Outstanding limitations include weak account ownership verification, permanent-deletion limitations, session reliability and analytics delivery. The audit does not establish full security or legal compliance.

- [Privacy notice and threat assessment](07-legal/privacy-notice.md)
- [Database privacy audit](07-legal/database-privacy-audit.md)
- [Analytics privacy audit](07-legal/analytics-privacy-audit.md)
- [Security audit](07-legal/security-audit.md)

### Final product decision

**Pivot the roadmap.** Retain the existing equipment-problem reporting product and North Star metric. Prioritize database availability, session reliability, accurate analytics delivery, privacy safeguards and verified recruitment of independent students. Keep the AI Reporting Guide out of production until its remaining grounding failure is resolved and corrective evaluation is completed.

See Decision 28 in [DECISIONS.md](DECISIONS.md).

The technical audit and supporting documentation are available for final rubric verification. The milestone tag and individual submission forms remain pending.

## Next Steps

### Field evidence and Lab 8 closure

- Verify original field-week participant eligibility and website-opening status.
- Conduct and document the follow-up conversations identified in the Lab 8 readout.
- Confirm Experiment 1 participant eligibility and actual invitation times.
- Confirm outstanding course watch-checks and classroom requirements.

### Lab 9 — Milestone 2

- Complete final repository cleanup and AI usage disclosure.
- Read every Milestone 2 rubric row as a team and verify the linked evidence.
- Confirm the lecturer has access to the required repository and public links.
- Push the m2-quality tag and submit the individual M2 forms posted on Teams.

### Continuing product responsibilities

- Evaluate prototype improvements through future independent usability testing.
- Monitor genuine independent participant activity and conduct follow-up research.
- Maintain the 95% analytics reliability target, reconcile new reports against PostHog and investigate any recurring discrepancies.
- Verify Supabase availability before and during independent student recruitment and before Demo Day.
- Address documented session, account ownership and data-deletion risks.
- Resolve the remaining AI grounding failure and rerun the evaluation before any deployment approval.
- Maintain synchronized application source and project documentation.

Prototype usability testing and internal technical
verification do not establish genuine student adoption
or retention.

No artificial reporting activity will be counted as
genuine adoption.

*Last updated: 1 January 2027.*
