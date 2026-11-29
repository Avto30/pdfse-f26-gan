# Homework 2 · Gigi (@GigiP909) · GAN

**Project:** KIU Laundry — Campus Laundry Problem Reporting  
**Production:** https://laundrykiu.vercel.app  
**Analytics dashboard:** [KIU Laundry — North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)

## 1. Ship report

| What I shipped | Story or rung | Commit link(s), from my account | Live at the production URL? | Walked or checked by |
|---|---|---|---|---|
| Implemented machine-selection analytics with validation of building, equipment type and machine identifier. | S4 | [52092e3](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d) | Yes | NJ — independent code review and iPhone verification |
| Implemented problem-selection analytics, distinguishing predefined and custom problems without capturing description text. | S5 | [639dc7d](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a) | Yes | NJ — independent code review and iPhone verification |
| Independently verified explicit username login, session restoration, event properties and empty username validation. | S2 — reviewer | [9f4e0e8](https://github.com/Avto30/pdfse-f26-gan/commit/9f4e0e80bb1d13e21272aeb40a8e0fccc972bdc4) | Yes | GP — [independent review](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526) |
| Updated sprint execution outcomes, analytics verification and the team decision log. | Shared documentation | [9f4e0e8](https://github.com/Avto30/pdfse-f26-gan/commit/9f4e0e80bb1d13e21272aeb40a8e0fccc972bdc4), [46a6f80](https://github.com/Avto30/pdfse-f26-gan/commit/46a6f80e67efd0516a75a9991415a02222dcca2f), [5946c25](https://github.com/Avto30/pdfse-f26-gan/commit/5946c25e8b4bc244ad442d480df2143337dbe3d0) | N/A | GitHub commit history |

Both implementations passed TypeScript checks, production builds and all 24 existing automated tests. Independent production verification is documented in [S4](https://github.com/Avto30/pdfse-f26-gan/issues/4) and [S5](https://github.com/Avto30/pdfse-f26-gan/issues/5). One unexpected S4 event was not reproduced during controlled retesting; its cause remains unconfirmed.

**The piece I am least sure works for a real person, and how I will know by Lab 8:** The transition from problem selection to successful submission, particularly when a custom description is required. I will privately compare `student_selected_problem_type` with `student_submitted_problem_report` for my field-week participant. If they select a problem but submit zero reports, I will follow up to distinguish interface friction from a decision not to report. Internal technical tests will not count as student adoption.

**One thing I did that was not my assigned story:** I updated the shared analytics schema to distinguish completed verification from outstanding work. The previous schema still described S4 and S5 as unimplemented. My update provides the team with accurate event statuses and evidence for expanding the journey funnel. Evidence: [46a6f80](https://github.com/Avto30/pdfse-f26-gan/commit/46a6f80e67efd0516a75a9991415a02222dcca2f).

## 2. Pattern journal, Weeks 5 to 7

These journal entries were written retrospectively during Homework 2 preparation.

### Week 5 · One metric that matters

I contributed to choosing successfully submitted laundry equipment-problem reports per week per user as our North Star metric. The discovery interview I conducted with Log-02 revealed unreliable dryers and repeated interruptions to students' laundry routines, giving the team behavioral evidence beyond general complaints. I learned that website visits and form openings indicate interest or attempts, but not completed reporting activity. Looking back, the existing interview evidence gave us a faster way to assess the relevance of our proposed metric, although it could not establish whether students would voluntarily submit reports. I did not document a separate Week 5 testing shortcut at the time.

Evidence: [Interview 02](../../01-discovery/interview-logs/real/02-student-campus.md) and [DECISIONS.md](../../DECISIONS.md), Decisions 8 and 10.

### Week 6 · The smallest complete journey

I contributed to discussions about prototype requirements and tested the reporting interface on my phone. Rather than expanding the project into real-time availability or automatic fault detection, I supported a complete journey from identifying equipment to submitting a specific problem report. Testing the existing clickable prototype on a phone was a faster way to examine the interface without waiting for production instrumentation. This internal check was useful for development but did not replace independent student usability testing.

Evidence: [Prototype plan](../../02-design/prototype-plan.md), [MVP boundary](../../03-build/mvp-boundary.md) and DECISIONS.md, Decisions 9, 11 and 12.

### Week 7 · Ship to learn

I implemented S4 and S5 using the existing reporting controls instead of rebuilding the interface. To test faster, I generated controlled selection events in PostHog without creating unnecessary database reports, checking invalid selections, repeated selections and predefined/custom classifications. An unexpected extra S4 event demonstrated why passing automated tests alone does not guarantee correct production analytics; subsequent controlled tests did not reproduce it. Beyond my assigned implementation stories, I independently verified S2 and updated the shared analytics documentation. I now distinguish technical shipping evidence from evidence that real students find the product useful.

Evidence: [S4 implementation](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d), [S5 implementation](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a), [S2 review](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526) and [Event schema](../../03-build/analytics/event-schema.md).

## 3. My DECISIONS.md lines

The following entries are reproduced from the team's [DECISIONS.md](../../DECISIONS.md), where I share ownership or contributed supporting evidence.

> 8. Wk5 · Selected student reporting of washing-machine and dryer problems as our first prototype direction. Although our strongest discovery pattern concerned unattended laundry, interviews also revealed recurring equipment failures and unreliable dryers (Patterns 4 and 5). We chose to test a reporting interaction because we cannot reliably determine machine functionality or availability automatically. Our first prototype will test whether students can independently submit a specific equipment-problem report. Viewing reports, validating their accuracy, and investigating voluntary reporting behavior remain possible later experiments, not features validated by this prototype. · evidence: 01-discovery/synthesis/patterns-analysis.md; 01-discovery/problem-statement.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/interview-logs/real/05-student-campus.md; 02-design/prototype-plan.md · owner: Team

My discovery interview with Log-02 provided evidence of unreliable dryers and helped support the equipment-problem reporting direction.

> 9. Wk6 · Completed the first clickable prototype for student reporting of washing-machine and dryer problems. Before formal usability testing, the team refined the interface to include building selection, clearer simulated machine identifiers, additional machine options, and custom problem descriptions. The core prototype remains focused on independently submitting a simulated machine-problem report. Live machine availability, automatic problem verification, and real maintenance requests remain outside its scope. Internal technical checks do not count as formal usability testing. · evidence: 02-design/prototype-plan.md; published Lovable prototype · owner: Team

I contributed to requirements discussions and internal phone testing of the prototype.

> 10. Wk5 · North star: Successfully submitted laundry equipment-problem reports per week per user; rejected website visits (measures presence rather than completed reporting value) and report form starts (measures attempts rather than successfully submitted reports) · evidence: README.md; 02-design/prototype-plan.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/synthesis/patterns-analysis.md · owner: AG/NJ/GP

My interview evidence contributed to the metric discussion, and my later analytics implementation measured the steps leading toward successful reporting.

> 11. Wk6 · MVP boundary: 5-step journey (student opens reporting and signs in to saved problem report confirmation); cut real-time machine availability, automatic fault detection, and automatic maintenance workflows · evidence: 03-build/mvp-boundary.md, 01-discovery/interview-logs/real/02-student-campus.md, 01-discovery/interview-logs/real/03-student-campus.md, 01-discovery/interview-logs/real/05-student-campus.md, 02-design/prototype-plan.md · owner: AG/NJ/GP

I supported preserving the complete reporting journey, and my S4 and S5 implementations subsequently instrumented two of its intermediate steps.

> 12. Wk6 · Prototype track: B — published Lovable clickable prototype exists, but fewer than three independent usability sessions are documented; preserve the frozen Dryer D2 reporting task and complete at least three real sessions before the Week 7 lab · evidence: 02-design/prototype-plan.md, 02-design/user-testing/test-plan.md, 03-build/sprints/sprint-1.md · owner: AG/NJ/GP

My internal mobile testing contributed technical feedback but did not qualify as an independent student usability session.

> 16. Wk7 · Completed S4 and S5 analytics instrumentation while retaining the existing reporting interface. GP implemented machine-selection and problem-selection events with pseudonymous participant identifiers, validated selections, and privacy-conscious event properties. Custom problem descriptions are excluded from analytics. Both implementations passed TypeScript checks, production builds, all 24 existing automated tests, and independent NJ phone verification. The journey funnel can now be expanded to include both events. · evidence: 03-build/analytics/event-schema.md; 03-build/sprints/sprint-1.md; https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d; https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a · owner: GP/NJ

I authored both implementation commits and documented the independently verified production results in the event schema and sprint report.

> 17. Wk7 · Retained the distinction between explicit username login and session restoration following independent GP verification of S2. Successful explicit login generated the expected analytics event, while session restoration and empty username validation generated no additional successful-login events. S2, S4 and S5 acceptance criteria and independent reviews are documented in their closed GitHub issues. Internal technical testing remains separate from independent student adoption evidence. · evidence: https://github.com/Avto30/pdfse-f26-gan/issues/2; https://github.com/Avto30/pdfse-f26-gan/issues/4; https://github.com/Avto30/pdfse-f26-gan/issues/5; 03-build/analytics/event-schema.md · owner: GP/NJ

> 19. Wk7 · Confirmed and froze the field-week prediction on 29 November 2026: by Lab 8, at least three eligible independent participants will open the reporting form and at least two distinct genuine equipment-problem reports will be successfully submitted. We are wrong if none of the recruited participants submits a genuine report, and the full prediction is unmet if either target is missed. GP is responsible for Log-02, NJ for Log-05, and AG for Log-06. Participant contact is planned for 30 November 2026. Each teammate confirmed four hours of remaining availability on that date. The mid-week analytics review is provisionally scheduled for 2 December, subject to the Lab 8 schedule. Internal technical activity will not count as independent student adoption. · evidence: 03-build/sprints/sprint-2.md; 03-build/analytics/event-schema.md · owner: AG/NJ/GP

I confirmed my remaining availability, accepted responsibility for recruiting Log-02 and agreed to the frozen field-week prediction documented in the Sprint 2 plan.

My independent phone walkthrough and code review established the expected login-event behavior, with server-side failure handling reviewed in code rather than tested directly.

## 4. My person this week

**The field-week person I am responsible for:** Log-02 — a KIU Computer Science student, Building F dormitory resident and regular user of the shared laundry facilities. I personally interviewed this participant during discovery. He is available for testing and is not enrolled in the PDFSE course.

**How and when the link reaches them:** I will contact Log-02 through a private direct message on 30 November 2026, following the team's confirmation and freezing of the field-week prediction on 29 November 2026. I will share the production URL (https://laundrykiu.vercel.app) and explain the voluntary reporting task, clarifying that submitted reports do not guarantee maintenance or repair.

I will follow up before Lab 8, record whether he opened the website and examine his reporting activity against our agreed prediction. I will not encourage invented problem reports.

**Evidence:** [Interview 02](../../01-discovery/interview-logs/real/02-student-campus.md) and [Sprint 2 field-week plan](../../03-build/sprints/sprint-2.md).

**Recruitment status:** Availability and eligibility confirmed; invitation and website activity pending.
