
# Homework 2 · Nita Javelidze (@NitaJ5) · GAN

**Project:** KIU Laundry — Campus Laundry Problem Reporting

**Production URL:** https://laundrykiu.vercel.app


## 1. Ship report

| What I shipped | Story or rung | Commit link(s), from my account | Live at the production URL? | Walked or checked by |
|---|---|---|---|---|
| Installed PostHog SDK and created the shared analytics integration | Foundation / Rung 3 | [Commit](https://github.com/NitaJ5/Laundry/commit/de4b5b5136de623200cb21bd586c97e84e6f8250) | Yes | NJ |
| Implemented North Star tracking after successful database persistence | S1 | [Commit](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec) | Yes | NJ; AG, as recorded in [Sprint 2](../../03-build/sprints/sprint-2.md) |
| Implemented successful username login tracking | S2 | [Commit](https://github.com/NitaJ5/Laundry/commit/165dcfab72de658f5689ee89fea9f3c43f6f0288) | Yes | [GP review](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526) |
| Implemented reporting-form opening tracking with duplicate protection | S3 | [Commit](https://github.com/NitaJ5/Laundry/commit/1bdc692b2921613e65a740e510c9619e709703b9) | Yes | NJ; AG, as recorded in [Sprint 2](../../03-build/sprints/sprint-2.md) |
| Reduced unnecessary automatic analytics collection | Privacy | [Commit](https://github.com/NitaJ5/Laundry/commit/ea9d662b6873a22c10a1c5113252e75c7ee47400) | Yes | NJ |
| Fixed an accidental reference causing a production page crash | Bug fix | [Commit](https://github.com/NitaJ5/Laundry/commit/5d369f8c9a6a22caf5f8f123cf6447adbe7beea1) | Yes | NJ |
| Independently reviewed machine-selection analytics | S4, reviewer | [README evidence](https://github.com/Avto30/pdfse-f26-gan/commit/aa50b8df4a333d98a593c6b6ad8e954f6ab7a846) | Yes | NJ; [review findings](https://github.com/Avto30/pdfse-f26-gan/issues/4#issuecomment-7244771129) |
| Independently reviewed problem-selection analytics | S5, reviewer | [README evidence](https://github.com/Avto30/pdfse-f26-gan/commit/aa50b8df4a333d98a593c6b6ad8e954f6ab7a846) | Yes | NJ; [review findings](https://github.com/Avto30/pdfse-f26-gan/issues/5#issuecomment-7245177844) |
| Independently verified statistics analytics and reconciled a production submission | S6, reviewer / Rung 4 | This homework records my review; [GitHub reviewer evidence](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134) | Yes | NJ |
| Updated implementation statuses, verification limitations and public dashboard links | Documentation / Rung 5 | [Commit](https://github.com/Avto30/pdfse-f26-gan/commit/aa50b8df4a333d98a593c6b6ad8e954f6ab7a846) | N/A | NJ |

### Verification results

- S1: All 24 existing automated tests passed; all six required event properties were observed.
- S2: Two explicit logins generated two events.
- S3: Form-opening events increased from two to three without additional login or submission events.
- S4: Mobile verification passed; an earlier unexpected extra event was not reproduced.
- S5: Predefined-problem verification passed; successful custom-description submission was not independently tested.
- S6: Opening, closing and reopening statistics produced event counts of 4 → 5 → 5 → 6. My independent production submission produced one matching Supabase record and one corresponding PostHog event, with matching identifiers and timestamps.

AG's earlier reconciliation improved from four saved reports versus three events to three versus three after the configuration correction. Both results remain documented in the [event schema](../../03-build/analytics/event-schema.md).

All these checks represent internal technical testing, not independent student adoption.

**Current shipping gate:** Rung 5.

**Public analytics dashboard:** https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ

Full funnel configuration, dashboard time grouping and the application repository requirement remain outstanding.

**The piece I am least sure works for a real person, and how I will know by Lab 8:** Whether students remember their usernames and can retrieve previous reports independently. I will observe one eligible student who has previously submitted a genuine report. My success criterion is 1/1 participants logging back in and locating their report without assistance. If no genuine report is available, I will record insufficient evidence.

**One thing I did that was not my assigned story:** I noticed unnecessary automatic analytics collection during production testing and reduced it to better protect student privacy.

Evidence: [Privacy improvement commit](https://github.com/NitaJ5/Laundry/commit/ea9d662b6873a22c10a1c5113252e75c7ee47400).



## 2. Pattern journal, Weeks 5 to 7

These entries were written retrospectively on 29 November 2026, using my previous work, GitHub commits and technical verification evidence.

### Week 5 · One metric that matters

I helped define our North Star as successfully submitted laundry equipment-problem reports per week per user, prioritizing completed reporting activity over website visits or form openings. This allowed me to distinguish actual reporting value from simple engagement. Beyond selecting the metric, I documented its corresponding analytics event schema so that we would know exactly what needed to be measured. My shortcut was to focus the initial prototype on one measurable reporting interaction rather than attempting to build a complete laundry management system.

Evidence:
- [North Star metric decision](https://github.com/Avto30/pdfse-f26-gan/commit/a40c4e08f6889218664ac1a9efb6f755e3a9d9b8)
- [North Star analytics event schema](https://github.com/Avto30/pdfse-f26-gan/commit/3af9e03478ffd7bb8d8580ff9eaf271227a3bae0)

### Week 6 · The smallest complete journey

I created the first clickable prototype using Lovable, focusing on the journey from opening the reporting interface to receiving submission confirmation. I refined the interface by adding building selection, clearer machine identifiers and custom problem descriptions. Beyond creating the prototype, I helped define the MVP boundary and organize the Sprint 1 development plan. My shortcut was to use simulated machine identifiers and a clickable prototype to check the reporting interaction before implementing the full production system. These internal checks helped refine the interface but did not replace formal independent usability testing.

Evidence:
- [Prototype creation and improvements](https://github.com/Avto30/pdfse-f26-gan/commit/86bef8fd8dbfeb8ef88ef94ffa9631b7f07f44d0)
- [MVP boundary](https://github.com/Avto30/pdfse-f26-gan/commit/27b12bc6d40b41a392a8fe973b79a0b5a2d7b40c)
- [Sprint 1 plan](https://github.com/Avto30/pdfse-f26-gan/commit/c931c12293ab1df7923ef78c15e617226fa759e7)

### Week 7 · Ship to learn

I integrated PostHog into our production application and implemented the successful-submission, username-login and reporting-form opening events. Production testing revealed that saving a report successfully did not necessarily mean its analytics event had arrived, which made reconciliation against Supabase necessary. Beyond my assigned stories, I reduced unnecessary automatic analytics collection, fixed a production crash and independently reviewed my teammates' S4–S6 implementations. My shortcut was to use an internal test account and PostHog Activity for immediate controlled verification instead of waiting for the completed dashboard. On 29 November, I verified statistics-opening event counts of 4, 5, 5 and 6 and independently confirmed that one submitted report matched one saved Supabase record.

Evidence:
- S1–S3, privacy improvement and production bug-fix commits in Section 1.
- [S4 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/4#issuecomment-7244771129)
- [S5 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/5#issuecomment-7245177844)
- [S6 independent review and reconciliation](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)




## 3. My DECISIONS.md lines

### Decision 8

> 8. Wk5 · Selected student reporting of washing-machine and dryer problems as our first prototype direction. Although our strongest discovery pattern concerned unattended laundry, interviews also revealed recurring equipment failures and unreliable dryers (Patterns 4 and 5). We chose to test a reporting interaction because we cannot reliably determine machine functionality or availability automatically. Our first prototype will test whether students can independently submit a specific equipment-problem report. Viewing reports, validating their accuracy, and investigating voluntary reporting behavior remain possible later experiments, not features validated by this prototype. · evidence: 01-discovery/synthesis/patterns-analysis.md; 01-discovery/problem-statement.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/interview-logs/real/05-student-campus.md; 02-design/prototype-plan.md · owner: Team

Evidence: I helped translate the discovery findings into the reporting interaction documented in our [prototype plan](../../02-design/prototype-plan.md).

### Decision 9

> 9. Wk6 · Completed the first clickable prototype for student reporting of washing-machine and dryer problems. Before formal usability testing, the team refined the interface to include building selection, clearer simulated machine identifiers, additional machine options, and custom problem descriptions. The core prototype remains focused on independently submitting a simulated machine-problem report. Live machine availability, automatic problem verification, and real maintenance requests remain outside its scope. Internal technical checks do not count as formal usability testing. · evidence: 02-design/prototype-plan.md; published Lovable prototype · owner: Team

Evidence: My prototype creation and subsequent interface improvements are documented in the [prototype plan](../../02-design/prototype-plan.md).

### Decision 10

> 10. Wk5 · North star: Successfully submitted laundry equipment-problem reports per week per user; rejected website visits (measures presence rather than completed reporting value) and report form starts (measures attempts rather than successfully submitted reports) · evidence: README.md; 02-design/prototype-plan.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/synthesis/patterns-analysis.md · owner: AG/NJ/GP

Evidence: I helped define the metric and documented its corresponding [North Star event schema](../../03-build/analytics/event-schema.md).

### Decision 11

> 11. Wk6 · MVP boundary: 5-step journey (student opens reporting and signs in to saved problem report confirmation); cut real-time machine availability, automatic fault detection, and automatic maintenance workflows · evidence: 03-build/mvp-boundary.md, 01-discovery/interview-logs/real/02-student-campus.md, 01-discovery/interview-logs/real/03-student-campus.md, 01-discovery/interview-logs/real/05-student-campus.md, 02-design/prototype-plan.md · owner: AG/NJ/GP

Evidence: I helped define the reporting journey and excluded features documented in the [MVP boundary](../../03-build/mvp-boundary.md).

### Decision 12

> 12. Wk6 · Prototype track: B — published Lovable clickable prototype exists, but fewer than three independent usability sessions are documented; preserve the frozen Dryer D2 reporting task and complete at least three real sessions before the Week 7 lab · evidence: 02-design/prototype-plan.md, 02-design/user-testing/test-plan.md, 03-build/sprints/sprint-1.md · owner: AG/NJ/GP

Evidence: The [Sprint 1 plan](../../03-build/sprints/sprint-1.md) and [usability test plan](../../02-design/user-testing/test-plan.md) preserve the frozen prototype task and distinguish internal checks from independent usability testing.

### Decision 13

> 13. Wk7 · Gate passed: live at https://laundrykiu.vercel.app, north star event firing from production, PostHog 3 = database 3 in the post-fix reconciliation window of 27 November 2026, 20:50–21:50 UTC. The original reconciliation returned PostHog 3 versus database 4; the missing event remains documented. AG independently completed the reporting journey on a phone using mobile data. The public analytics dashboard was created, tested without authentication, and linked in the README. · evidence: README.md; 03-build/analytics/event-schema.md; https://eu.posthog.com/project/371831/insights/nCZCXBjm · owner: AG/NJ

Evidence: I implemented the [North Star event](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec) and contributed to production verification, with the original discrepancy and post-fix reconciliation preserved in the [event schema](../../03-build/analytics/event-schema.md).

### Decision 14

> 14. Wk7 · Configured privacy-conscious analytics by reducing unnecessary automatic event collection, disabling client IP storage, pausing GeoIP enrichment, and excluding internal test participants from student adoption analytics. Participant-level North Star analysis remains private, while the public dashboard displays aggregated results. Internal technical testing is not evidence of independent student adoption. · evidence: 03-build/analytics/event-schema.md; README.md; https://github.com/NitaJ5/Laundry/commit/ea9d662b6873a22c10a1c5113252e75c7ee47400 · owner: AG/NJ

Evidence: My [privacy improvement commit](https://github.com/NitaJ5/Laundry/commit/ea9d662b6873a22c10a1c5113252e75c7ee47400) reduced unnecessary automatic analytics collection, while AG configured additional project-level privacy settings.

### Decision 15

> 15. Wk7 · Retained the existing reporting journey while completing analytics instrumentation incrementally. NJ implemented S1–S3, and AG implemented the optional statistics-opening event within S6. Production verification confirmed that opening, closing, and reopening the statistics panel generated exactly two statistics-opening events. S4 and S5 remain assigned to GP, and the temporary three-event journey funnel will be expanded after their implementation. Remaining independent reviews, metric timezone verification, Sprint 2 planning, and field-week participant testing are not yet complete. · evidence: 03-build/sprints/sprint-1.md; 03-build/analytics/event-schema.md; https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d · owner: AG/NJ

Evidence: My S1–S3 implementation commits appear in Section 1, and my subsequent [S6 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134) confirms the controlled statistics-opening behavior and submission reconciliation.

### Decision 16

> 16. Wk7 · Completed S4 and S5 analytics instrumentation while retaining the existing reporting interface. GP implemented machine-selection and problem-selection events with pseudonymous participant identifiers, validated selections, and privacy-conscious event properties. Custom problem descriptions are excluded from analytics. Both implementations passed TypeScript checks, production builds, all 24 existing automated tests, and independent NJ phone verification. The journey funnel can now be expanded to include both events. · evidence: 03-build/analytics/event-schema.md; 03-build/sprints/sprint-1.md; https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d; https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a · owner: GP/NJ

Evidence: I independently reviewed GP's implementations and documented the mobile verification results and testing limitations in [Issue #4](https://github.com/Avto30/pdfse-f26-gan/issues/4#issuecomment-7244771129) and [Issue #5](https://github.com/Avto30/pdfse-f26-gan/issues/5#issuecomment-7245177844).

### Decision 17

> 17. Wk7 · Retained the distinction between explicit username login and session restoration following independent GP verification of S2. Successful explicit login generated the expected analytics event, while session restoration and empty username validation generated no additional successful-login events. S2, S4 and S5 acceptance criteria and independent reviews are documented in their closed GitHub issues. Internal technical testing remains separate from independent student adoption evidence. · evidence: https://github.com/Avto30/pdfse-f26-gan/issues/2; https://github.com/Avto30/pdfse-f26-gan/issues/4; https://github.com/Avto30/pdfse-f26-gan/issues/5; 03-build/analytics/event-schema.md · owner: GP/NJ

Evidence: I implemented the explicit-login event, and [GP's independent S2 review](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526) confirmed the expected production behavior.


## 4. My person this week

**The field-week person I am responsible for:** Log-05 — Building G resident and regular campus laundry user, previously interviewed during our discovery phase. The participant is a university coursemate who is not enrolled in PDFSE. Eligibility and availability were confirmed on 29 November 2026.

**How and when the link reaches them:** I plan to send the production link through a private direct message on 29 November 2026, after the team confirms and freezes its field-week prediction.

Participation will be voluntary. I will record whether the participant opens the website and independently uses it when experiencing a genuine laundry equipment problem.

Evidence: [Discovery Interview 05](../../01-discovery/interview-logs/real/05-student-campus.md) and [Sprint 2 participant assignment](../../03-build/sprints/sprint-2.md).
