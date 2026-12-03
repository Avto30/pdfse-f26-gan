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
| Live product | [KIU Laundry](https://laundrykiu.vercel.app) — Deployed and independently tested |
| Application source code | Included in the official team repository under [app/](app/) |
| North Star metric | Implemented and verified against Supabase records |
| Analytics dashboard | [Public North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ) — Configured and publicly accessible |
| Sprint 1 | All six stories moved to Done on the project board |
| Sprint 2 | Field-week readout completed; prediction unmet within the measured windows; State B |
| Lab 8 field-week review | Completed; PostHog and Supabase reconciled at zero non-internal successful reports |
| Experiment 1 | Frozen and launched on 4 December 2026; three additional recruitment messages sent; results pending |
| AI feature | AI Reporting Guide selected; standalone evaluation planned |
| AI Prompt V0 | Completed and committed |
| AI evaluation set | 10 initial cases completed; expansion and formal evaluation planned for Lab 9 |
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

The original discrepancy was consistent with the incorrect PostHog project token configuration during initial testing.

After correcting the configuration and redeploying the application, the subsequent testing window contained three saved reports and three matching PostHog submission events.

Nita independently completed an additional production submission and verified the corresponding report and analytics event.

The historical missing event remains documented and was not deleted or backfilled.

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

The public dashboard displays aggregated results without individual participant identifiers.

The exact participant-level North Star breakdown is maintained in a separate [private PostHog insight](https://eu.posthog.com/project/371831/insights/ixBBURXm).

Public dashboard access was verified without authentication on 29 November 2026.

No qualifying independent student adoption activity had been established at the time of final technical verification.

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
| 4 | PostHog and Supabase counts reconcile | Post-fix window matched 3 vs. 3; additional independent verification matched 1 vs. 1; original mismatch documented |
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

All three teammates confirmed sending the production application link to their assigned participants on 3 December 2026.

The initial field-week analytics observation was
completed on 4 December 2026 at approximately
01:03–01:04 Tbilisi time.

- Participants contacted: 3.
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

**Product state:** B — Live, but no recorded qualifying
independent usage.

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

Three original participants were contacted, but
message delivery, website openings and individual
eligibility remain incompletely verified.

The absence of recorded reporting activity does not
prove that nobody visited the website or that
students do not need the product.

### Evidence-based decision

The widest observable gap was between three production
links being sent and zero recorded reporting-form
participants.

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
- Launched: 4 December 2026.
- Additional recruitment messages sent: 3.
- Success threshold: at least 2 of 3 eligible participants open the reporting form.
- Failure threshold: 0 of 3 eligible participants open the reporting form, with sufficient evidence.
- Inconclusive: 1 participant activates, fewer than 3 eligible participants are recruited, or evidence is insufficient.
- Observation cutoff: 5 December 2026 at 23:59:59 Asia/Tbilisi time.

Individual eligibility, exact invitation times and
experiment outcomes remain pending verification.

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

Prompt V0 and ten initial evaluation cases have been
completed. The feature is not integrated into the
production application.

Formal evaluation and expansion to at least twenty
cases are planned for Lab 9.

No improvement in AI accuracy, reporting activation
or genuine adoption is claimed before evaluation.

### Lab 8 documentation

- [Field-week readout](03-build/analytics/break-readout.md)
- [Experiment 1](03-build/experiments/experiment-1.md)
- [Sprint 2 plan and final review](03-build/sprints/sprint-2.md)
- [Decisions 26 and 27](DECISIONS.md)
- [AI Prompt V0](03-build/evals/prompt-v0.md)
- [Initial AI evaluation set](03-build/evals/eval-set.md)

All required Lab 8 repository deliverables are present.

Outstanding participant follow-ups, experiment measurement
and external course submission confirmations are tracked
separately.

Genuine independent adoption remains unestablished.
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

AI-assisted work is documented in [AI Usage Log](docs/ai-usage-log.md).

## Repositories and Project Links

- *Official course deliverables:* https://github.com/Avto30/pdfse-f26-gan
- *Application code in team repository:* https://github.com/Avto30/pdfse-f26-gan/tree/main/app
- *Original application repository:* https://github.com/NitaJ5/Laundry
- *Live product:* https://laundrykiu.vercel.app
- *Public analytics dashboard:* https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ
- *Published clickable prototype V2:* https://kiulaundryproblemreportingprototype.lovable.app/
- *Course repository:* https://github.com/ZA-KIU-Classroom/PDFSE-F26

## Next Steps

### Field evidence and Lab 8 closure

- Verify original field-week participant eligibility and website-opening status.
- Conduct and document the follow-up conversations identified in the Lab 8 readout.
- Confirm Experiment 1 participant eligibility and actual invitation times.
- Confirm outstanding course watch-checks and classroom requirements.

### Lab 9 — Milestone 2

- Monitor genuine independent participant activity.
- Complete Experiment 1 measurement after its frozen observation period.
- Expand the AI evaluation set to at least twenty cases.
- Finalize AI authority boundaries, code checks and judge rubric.
- Run the evaluation cases and record actual outputs.
- Conduct independent human grading and AI judge calibration.
- Analyze and document evaluation failures.
- Define a measurable service-level objective.
- Prepare the privacy notice and add the required live consent wording.
- Record an evidence-based pivot-or-persevere decision.
- Complete the Milestone 2 quality audit.
- Push the m2-quality tag and submit the required Teams form.

### Continuing product responsibilities

- Evaluate prototype improvements through future independent usability testing.
- Monitor documented session and analytics reliability concerns.
- Maintain synchronized application source and project documentation.

Prototype usability testing and internal technical
verification do not establish genuine student adoption
or retention.

No artificial reporting activity will be counted as
genuine adoption.

*Last updated: 4 December 2026.*
