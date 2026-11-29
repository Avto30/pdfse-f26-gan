
# Homework 2 · Avtandili Gogoladze (@Avto30) · GAN

**Project:** KIU Laundry — Campus Laundry Problem Reporting

**Production URL:** https://laundrykiu.vercel.app

**Public analytics dashboard:** https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ

**Application source:** https://github.com/Avto30/pdfse-f26-gan/tree/main/app

## 1. Ship report

| What I shipped | Story or rung | Commit link(s), from my account | Live at the production URL? | Walked or checked by |
|---|---|---|---|---|
| Implemented statistics-opening analytics | S6 | [Implementation](https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d) | Yes | [NJ independent review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134) |
| Independently tested production reporting and reconciled Supabase against PostHog | S6, rungs 1–4 | [Verification documentation](https://github.com/Avto30/pdfse-f26-gan/commit/8eb5de3bb2839304d38a270f63af01382b58546a) | Yes | AG, NJ |
| Configured PostHog privacy and internal test-user filtering | S6 | [Final analytics documentation](https://github.com/Avto30/pdfse-f26-gan/commit/82b1e9333f7360bbde76c60d8de4ac3c59a2b033) | Yes | AG, NJ |
| Created and published the three-tile analytics dashboard | Rung 5 | [README update](https://github.com/Avto30/pdfse-f26-gan/commit/68fdbafd525e5f169d583c59c10c2b02f8be864a) | Yes | AG, NJ |
| Completed dashboard configuration, timezone verification and internal participant exclusions | S6 | [Final analytics schema](https://github.com/Avto30/pdfse-f26-gan/commit/82b1e9333f7360bbde76c60d8de4ac3c59a2b033) | Yes | AG, NJ |
| Finalized the Sprint 2 field-week plan | Lab 7 | [Sprint 2 commit](https://github.com/Avto30/pdfse-f26-gan/commit/581b198f095c8d9d12be3d1eb57c3a8a1b316502) | N/A — documentation | Team GAN |
| Documented final analytics verification and the frozen field-week prediction | Lab 7 | [Decisions commit](https://github.com/Avto30/pdfse-f26-gan/commit/630292a158e64bfae552772f7125077706ea7f97) | N/A — documentation | Team GAN |

### Additional completion evidence

Following the final technical verification, the team included the application source under `app/` in the official team repository.

I documented the repository resolution in Issue #6, completed the final acceptance-criteria review, closed the issue and moved S6 to Done on the GitHub project board.

- [Application source](../../app/)
- [Repository resolution comment](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)
- [Completed Issue #6](https://github.com/Avto30/pdfse-f26-gan/issues/6)
- [GitHub project board](https://github.com/users/Avto30/projects/1)

### Verification results

- Production reporting journey successfully tested on a phone using mobile data.
- Original reconciliation: four Supabase reports versus three PostHog events.
- Post-fix reconciliation: three Supabase reports versus three matching PostHog events.
- The original missing event remains documented.
- Statistics-opening instrumentation passed TypeScript checks, the production build and all 24 existing automated tests.
- NJ independently verified statistics-opening behavior on an iPhone using Mobile Safari and mobile data.
- Opening, closing and reopening statistics changed event counts from 4 to 5, then 5, then 6.
- NJ independently reconciled one additional production report against one matching Supabase record and PostHog event.
- All six planned analytics events are implemented and observed in production.
- The complete five-event reporting funnel is configured.
- Asia/Tbilisi timezone and Monday–Sunday weekly boundaries are verified.
- All four known internal test accounts have explicit exclusion rules.
- Filtering verification returned four submission events without filtering and zero with filtering.
- The public dashboard was verified without authentication.
- Individual participant-level North Star analysis is maintained separately in a private insight.
- Application source code was included in the official team repository and compared against the original repository.
- All twelve S6 acceptance criteria were completed.
- Issue #6 was closed and S6 was moved to Done.

**Current shipping gate:** Rung 5 — all five technical gate requirements have supporting evidence.

**S6 status:** Completed and independently reviewed. All 12/12 acceptance criteria are checked, Issue #6 is closed, and the project board has been updated.

Evidence:

- [Final event schema](../../03-build/analytics/event-schema.md)
- [Independent NJ review](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)
- [My final S6 verification comment](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247403459)
- [Application repository resolution](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)
- [Public dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)

All these checks represent internal technical testing, not independent student adoption.

**The piece I am least sure works for a real person, and how I will know by Lab 8:**

I am least certain whether students will voluntarily submit reports when they experience equipment problems. By Lab 8, I will compare the number of eligible independent participants opening the reporting form with the number of distinct successful reports. Our frozen team prediction is at least three independent reporting-form users and two distinct genuine successful reports. If nobody submits a genuine report, our falsification condition is met. If either target is missed, the full prediction will be considered unmet.

**One thing I did that was not my assigned story:**

I independently reviewed Nita's S1 and S3 analytics events and checked whether they corresponded to actual production actions. This helped verify the reporting journey beyond my assigned statistics-event implementation.

Evidence: [Event schema](../../03-build/analytics/event-schema.md) and [Sprint 2 review](../../03-build/sprints/sprint-2.md).

Both independent reviews were documented on 29 November 2026. All acceptance criteria were completed, and both issues were closed.

- [S1 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247822200)
- [S1 negative-path verification](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247866812)
- [S3 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/3#issuecomment-7247881557)

Database failure handling and form-opening duplicate protection were verified through source-code inspection.

## 2. Pattern journal, Weeks 5 to 7

These entries were written retrospectively on 29 November 2026 using previous project work, GitHub commits and technical verification evidence.

### Week 5 · One metric that matters

I participated in selecting successfully submitted laundry equipment-problem reports per week per user as our North Star. I supported measuring completed reporting actions instead of website visits or unfinished attempts. This helped distinguish useful reporting activity from general engagement. My shortcut was to prioritize one measurable reporting interaction instead of attempting to measure the success of an entire laundry-management system.

Evidence: Decision 10 in [DECISIONS.md](../../DECISIONS.md).

### Week 6 · The smallest complete journey

I focused on keeping the product centered on reporting a specific equipment problem rather than building a complete laundry-management system. I contributed to planning verification responsibilities and separating essential reporting functionality from optional features. The existing clickable prototype allowed the team to examine the reporting interaction before completing production instrumentation. My shortcut was to use the existing prototype and a clearly defined reporting journey to plan verification instead of expanding the product scope. Internal checks were useful for preparation but did not replace independent usability testing.

Evidence:

- [MVP boundary](../../03-build/mvp-boundary.md)
- [Sprint 1 plan](../../03-build/sprints/sprint-1.md)
- Decisions 11 and 12 in DECISIONS.md.

### Week 7 · Ship to learn

I independently tested production reporting using mobile data and compared PostHog events against Supabase records. The initial discrepancy of three analytics events versus four database records revealed that successful database persistence did not guarantee analytics delivery. My shortcut was to use a clearly defined post-fix testing window and controlled internal test reports to verify instrumentation without waiting for independent field-week activity. Beyond my statistics-event implementation, I reviewed S1 and S3, configured analytics privacy settings, verified the dashboard and documented the reconciliation results.

The final dashboard separates internal testing from genuine student activity and provides a measurable basis for field-week learning. I also documented the application repository resolution and completed the final S6 issue and project board updates.

Evidence:

- [S6 implementation](https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d)
- [Final analytics documentation](https://github.com/Avto30/pdfse-f26-gan/commit/82b1e9333f7360bbde76c60d8de4ac3c59a2b033)
- [Independent NJ verification](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134)
- [Sprint 2 field-week plan](../../03-build/sprints/sprint-2.md)
- [Repository resolution](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531)
- [Completed S6 issue](https://github.com/Avto30/pdfse-f26-gan/issues/6)

## 3. My DECISIONS.md lines

The following entries are reproduced from the team's DECISIONS.md. Earlier entries preserve the state of the project when each decision was made; later decisions document subsequent progress.

8. Wk5 · Selected student reporting of washing-machine and dryer problems as our first prototype direction. Although our strongest discovery pattern concerned unattended laundry, interviews also revealed recurring equipment failures and unreliable dryers (Patterns 4 and 5). We chose to test a reporting interaction because we cannot reliably determine machine functionality or availability automatically. Our first prototype will test whether students can independently submit a specific equipment-problem report. Viewing reports, validating their accuracy, and investigating voluntary reporting behavior remain possible later experiments, not features validated by this prototype. · evidence: 01-discovery/synthesis/patterns-analysis.md; 01-discovery/problem-statement.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/interview-logs/real/05-student-campus.md; 02-design/prototype-plan.md · owner: Team

The discovery patterns supported testing equipment-problem reporting.

9. Wk6 · Completed the first clickable prototype for student reporting of washing-machine and dryer problems. Before formal usability testing, the team refined the interface to include building selection, clearer simulated machine identifiers, additional machine options, and custom problem descriptions. The core prototype remains focused on independently submitting a simulated machine-problem report. Live machine availability, automatic problem verification, and real maintenance requests remain outside its scope. Internal technical checks do not count as formal usability testing. · evidence: 02-design/prototype-plan.md; published Lovable prototype · owner: Team

The prototype demonstrated the reporting interaction without establishing independent usability.

10. Wk5 · North star: Successfully submitted laundry equipment-problem reports per week per user; rejected website visits (measures presence rather than completed reporting value) and report form starts (measures attempts rather than successfully submitted reports) · evidence: README.md; 02-design/prototype-plan.md; 01-discovery/interview-logs/real/02-student-campus.md; 01-discovery/interview-logs/real/03-student-campus.md; 01-discovery/synthesis/patterns-analysis.md · owner: AG/NJ/GP

I supported selecting a metric based on completed reporting activity.

11. Wk6 · MVP boundary: 5-step journey (student opens reporting and signs in to saved problem report confirmation); cut real-time machine availability, automatic fault detection, and automatic maintenance workflows · evidence: 03-build/mvp-boundary.md, 01-discovery/interview-logs/real/02-student-campus.md, 01-discovery/interview-logs/real/03-student-campus.md, 01-discovery/interview-logs/real/05-student-campus.md, 02-design/prototype-plan.md · owner: AG/NJ/GP

The MVP boundary defined the journey I subsequently tested in production.

12. Wk6 · Prototype track: B — published Lovable clickable prototype exists, but fewer than three independent usability sessions are documented; preserve the frozen Dryer D2 reporting task and complete at least three real sessions before the Week 7 lab · evidence: 02-design/prototype-plan.md, 02-design/user-testing/test-plan.md, 03-build/sprints/sprint-1.md · owner: AG/NJ/GP

The test plan distinguishes formal participant sessions from teammate checks.

13. Wk7 · Gate passed: live at https://laundrykiu.vercel.app, north star event firing from production, PostHog 3 = database 3 in the post-fix reconciliation window of 27 November 2026, 20:50–21:50 UTC. The original reconciliation returned PostHog 3 versus database 4; the missing event remains documented. AG independently completed the reporting journey on a phone using mobile data. The public analytics dashboard was created, tested without authentication, and linked in the README. · evidence: README.md; 03-build/analytics/event-schema.md; https://eu.posthog.com/project/371831/insights/nCZCXBjm · owner: AG/NJ

I performed the production walkthrough and compared analytics events with saved database reports.

14. Wk7 · Configured privacy-conscious analytics by reducing unnecessary automatic event collection, disabling client IP storage, pausing GeoIP enrichment, and excluding internal test participants from student adoption analytics. Participant-level North Star analysis remains private, while the public dashboard displays aggregated results. Internal technical testing is not evidence of independent student adoption. · evidence: 03-build/analytics/event-schema.md; README.md; https://github.com/NitaJ5/Laundry/commit/ea9d662b6873a22c10a1c5113252e75c7ee47400 · owner: AG/NJ

I configured and checked the PostHog privacy settings and internal participant filters.

15. Wk7 · Retained the existing reporting journey while completing analytics instrumentation incrementally. NJ implemented S1–S3, and AG implemented the optional statistics-opening event within S6. Production verification confirmed that opening, closing, and reopening the statistics panel generated exactly two statistics-opening events. S4 and S5 remain assigned to GP, and the temporary three-event journey funnel will be expanded after their implementation. Remaining independent reviews, metric timezone verification, Sprint 2 planning, and field-week participant testing are not yet complete. · evidence: 03-build/sprints/sprint-1.md; 03-build/analytics/event-schema.md; https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d · owner: AG/NJ

My implementation commit and Nita's independent production verification support this decision.

18. Wk7 · Completed the final production analytics configuration and independent S6 verification. NJ verified statistics-opening behavior on a phone and reconciled one successful production report against one matching Supabase record. AG and NJ completed the five-event journey funnel, verified the Asia/Tbilisi timezone and Monday–Sunday weekly boundaries, and configured exclusions for all four known internal test accounts. The public dashboard displays aggregate results, while the exact per-user North Star analysis is maintained privately. The original reconciliation discrepancy remains documented. S6 closure remains pending resolution of the separate application repository requirement. · evidence: 03-build/analytics/event-schema.md; https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134; https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ · owner: AG/NJ

I completed the final PostHog project settings, participant exclusions and analytics documentation, with NJ contributing to funnel configuration and independent production verification.

19. Wk7 · Confirmed and froze the field-week prediction on 29 November 2026: by Lab 8, at least three eligible independent participants will open the reporting form and at least two distinct genuine equipment-problem reports will be successfully submitted. We are wrong if none of the recruited participants submits a genuine report, and the full prediction is unmet if either target is missed. GP is responsible for Log-02, NJ for Log-05, and AG for Log-06. Participant contact is planned for 30 November 2026. Each teammate confirmed four hours of remaining availability on that date. The mid-week analytics review is provisionally scheduled for 2 December, subject to the Lab 8 schedule. Internal technical activity will not count as independent student adoption. · evidence: 03-build/sprints/sprint-2.md; 03-build/analytics/event-schema.md · owner: AG/NJ/GP

I finalized the Sprint 2 documentation, confirmed my participant assignment and agreed to monitor and reconcile genuine field-week activity.

20. Wk7 · Resolved the application code-location requirement on 29 November 2026 by including the application source under app/ in the official team repository. The copied source corresponds to original application commit 639dc7df70b26c8b20fae0f25a36df4473e2791a. Application files were compared against the original repository, environment files were intentionally excluded, and hidden configuration files were restored. The existing Vercel deployment remains unchanged. Future application changes must be synchronized with the team repository. Following independent NJ verification, all twelve S6 acceptance criteria were completed, Issue #6 was closed, and S6 was moved to Done. The source snapshot does not retroactively establish daily merges into the official team repository. · evidence: README.md; app/; https://github.com/Avto30/pdfse-f26-gan/issues/6; https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7247632531 · owner: AG/NJ

I documented the application repository resolution, completed the S6 acceptance-criteria review, closed Issue #6 and updated the GitHub project board.

## 4. My person this week

**Participant:** Log-06 — KIU dormitory resident and shared laundry user, previously interviewed during discovery.

**Eligibility:** Confirmed on 29 November 2026. The participant lives on campus, uses shared laundry facilities and is not enrolled in the PDFSE course.

**How and when the link reaches them:** I will send the production URL through a private direct message on 30 November 2026.

**Production link:** https://laundrykiu.vercel.app

**What I will tell them:**

We are testing a student laundry-problem reporting website for our university project. If you experience a genuine washing-machine or dryer problem, you can use the website to report it. Participation is voluntary, and submitting a report does not guarantee maintenance or repair. The website records completed reports and pseudonymous usage events, while the public dashboard displays aggregate results.

I will not ask the participant to submit an invented report to increase our metric.

**Current status:** Participant selected, eligibility confirmed and contact date agreed. Actual link delivery and opening have not yet been verified.

**My field-week responsibility:** I will monitor independent reporting activity in PostHog and reconcile genuine successful reports against Supabase with support from NJ.

The mid-week analytics review is provisionally scheduled for 2 December 2026, subject to the Lab 8 schedule.

**Evidence:** [Sprint 2 field-week plan](../../03-build/sprints/sprint-2.md).

## Remaining work and limitations

### Completed work

- [x] Implement statistics-opening analytics.
- [x] Complete independent S6 phone verification.
- [x] Complete the five-event reporting funnel.
- [x] Verify timezone and weekly boundaries.
- [x] Configure exclusions for all four known internal test accounts.
- [x] Verify public dashboard accessibility.
- [x] Capture final dashboard verification evidence.
- [x] Finalize analytics documentation.
- [x] Finalize the Sprint 2 plan.
- [x] Document Decisions 18, 19 and 20.
- [x] Confirm my Log-06 participant and planned contact date.
- [x] Submit the individual HW2 Google form.
- [x] Include the application source in the official team repository.
- [x] Document the application repository resolution.
- [x] Complete all twelve S6 acceptance criteria.
- [x] Close Issue #6.
- [x] Complete the GitHub project board updates.
- [x] Update the README with the completed technical work.

### Outstanding work

- [x] Document standalone S1 and S3 issue-level reviewer evidence.
- [ ] Confirm the mid-week review date against the Lab 8 schedule.
- [ ] Send the production link to Log-06 and record actual delivery.
- [ ] Record whether the participant opens the production link.
- [ ] Complete the mid-week analytics review.
- [ ] Reconcile genuine independent reports against Supabase.
- [ ] Evaluate genuine independent student adoption by Lab 8.
- [ ] Record an evidence-based decision about the next product iteration.

### Limitations

The original analytics reconciliation discrepancy remains documented.

The application source was included in the official team repository on 29 November 2026. The copied application was compared against the original source but was not independently rebuilt. The original repository retains the development history and remains connected to Vercel.

Including the source snapshot does not retroactively establish daily merges into the official team repository.

Passing the technical shipping gate does not establish independent student adoption, usability or retention.

Formal usability testing and additional discovery interviews remain separate outstanding course requirements.

*Last updated: 29 November 2026.*
