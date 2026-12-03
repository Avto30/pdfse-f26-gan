# Sprint 1

**Project:** KIU Laundry — Campus Laundry Problem Reporting  
**Team repository:** https://github.com/Avto30/pdfse-f26-gan  
**Application repository:** https://github.com/NitaJ5/Laundry  
**Production:** https://laundrykiu.vercel.app  
**Boundary:** `03-build/mvp-boundary.md`  
**Architecture:** `03-build/architecture/architecture.md`  
**Schema:** `03-build/analytics/event-schema.md`

Sprint 1 covers the Week 6 planning checkpoint through the Week 7 lab (exact date/time from the course announcement). The app already supports reporting, Supabase persistence, participant login, and personal statistics. The sprint implements and verifies analytics; it does not rebuild the existing app.

## Definition of done

A story is done when the owner implements and commits it (or retains accurate authorship in a reviewed pull request), the change is merged to the application repository's `main` branch, production is deployed, a **different teammate** independently walks the feature on a phone, and the exact event and properties are visible in PostHog Activity. The North Star story also requires the saved Supabase `report_id` and participant UUID to agree with PostHog. A committed draft or functioning form without captured events does not meet this definition.

The Week 7 shipping ladder is: (1) public URL works on mobile data; (2) full reporting journey works; (3) production North Star event is in PostHog; (4) PostHog and Supabase report counts reconcile for a declared window; (5) linked North Star dashboard exists. Complete evidence, not intention, is required.

## Real hours before the Week 7 lab

The team confirmed the original Sprint 1 planned
capacity of 16.5 person-hours on 4 December 2026:
14.5 hours for development and 2 hours for
independent reviews.

| Initials | Development | Independent review | Total planned |
|---|---:|---:|---:|
| NJ | 6 h | 0.5 h | 6.5 h |
| GP | 3.5 h | 0.5 h | 4 h |
| AG | 5 h | 1 h | 6 h |
| **Total** | **14.5 h** | **2 h** | **16.5 h** |

The team estimates that the actual effort may have
exceeded the original planned capacity.

Exact individual working hours and working windows
were not recorded, so no precise retrospective
actual-hour totals are claimed.

All six Sprint 1 stories were completed and
independently reviewed.

### Story estimates

| Story | Owner | Estimated hours |
|---|---|---:|
| S1 — Successful submission / North Star (step 5) | NJ | 3.5 h |
| S2 — Username-login event (step 1) | NJ | 1.5 h |
| S3 — Reporting-form-open event (step 2) | NJ | 1 h |
| S4 — Machine-selection event (step 3) | GP | 1.5 h |
| S5 — Problem-selection event (step 4) | GP | 2 h |
| S6 — Deployment, optional statistics event, and reconciliation | AG | 5 h |
| **Total implementation** | | **14.5 h** |

The implementation estimates fit the team's planned development allocation. An additional 2 person-hours are reserved for independent reviews.

If work exceeds its estimate, the team will update the sprint board, revise the remaining estimates, and apply the documented slip rule.

## The board

**Project board:** [GAN — Sprint 1](https://github.com/users/Avto30/projects/1)  
**Repository:** https://github.com/Avto30/pdfse-f26-gan

The Sprint 1 board contains six GitHub Issues (S1–S6), each with a designated developer, independent reviewer, estimated hours, and acceptance criteria.

Four columns: `next`, `doing`, `review`, `done`. Maintain S1–S6 cards containing owner, distinct reviewer, acceptance criteria, estimate, commit/PR, production test and PostHog evidence. Merge reviewed work to `main` on each day changes are completed. A card moves to `done` only after the definition of done passes.

**Development and commit responsibilities:** Nita owns S1–S3; **Gigi owns, develops, and commits S4–S5**; Avto owns S6. Gigi's earlier inability to commit is no longer a constraint. Because the *application* lives in a different repository from the course repo, each contributor must still confirm they can write to `NitaJ5/Laundry`; otherwise submit a fork/branch PR retaining their actual authorship. Do not credit implementation to another teammate just because that teammate merges it.

## Stories

North Star is listed first, and deploy last, as required by the lecturer. **Start the S6 environment/PostHog setup immediately**, before waiting for all S1–S5 events, so changes can be tested in production as they merge.

### S1 · Journey step 5 — Save the problem report and capture the North Star · owner NJ · reviewer AG · 3.5 h

**As** Luka, a KIU dormitory resident, **I** submit a specific equipment problem and see saved-report confirmation **so that** the problem is documented in the campus study.

**Acceptance criteria:**
- Given a valid authenticated form, when Luka submits, then confirmation shows building, machine, selected issue and submission time; one corresponding report is saved in `public.laundry_reports`.
- After successful persistence, `student_submitted_problem_report` is captured with `participant_id`, `report_id`, `building`, `machine_type`, `machine_id`, `submitted_at`.
- The event `participant_id` matches database `user_id`; `report_id` matches database `id`.
- Invalid validation or failed database writes do **not** fire the North Star event.
- Duplicate deliveries do not inflate counts (distinct `report_id` is counted once); custom problem text, username and session tokens never appear in PostHog.
- Avto independently verifies the saved row and event on the public phone site.

**Smallest demo that proves it:** Submit one controlled production report, show the confirmation and row, then display its matching PostHog event.

**At planning:** Report save and confirmation exist; PostHog capture and reconciliation are unverified.

### S2 · Journey step 1 — Username login · owner NJ · reviewer GP · 1.5 h

**As** Luka, **I** sign in with a username **so that** later reports remain associated with my participant account.

**Acceptance criteria:**
- Given no valid session, selecting **Report a Problem** opens username sign-in; valid login opens the reporting form.
- A successful *explicit* username login fires `student_completed_username_login` with `participant_id`, `login_success: true`; invalid usernames or failed login do not.
- Restoring an already valid session is not counted as a new explicit login.
- Event properties contain no username, session cookie or session hash.
- Gigi independently tests the deployed login flow and observed event.

**Smallest demo:** Sign in from a fresh browser session, open the form and show PostHog Activity.

**At planning:** Login implemented; event unverified.

### S3 · Journey step 2 — Open report form · owner NJ · reviewer AG · 1 h

**As** Luka, **I** access the form after login or session restoration **so that** I can describe the equipment problem.

**Acceptance criteria:**
- Given valid participant authentication, the form displays building, machine type, machine ID and issue controls.
- Opening the form fires `student_opened_problem_form` with the matching `participant_id`.
- Background refetches and React rerenders do not inflate one form-open action into multiple events.
- Avto independently verifies on the production phone URL.

**Smallest demo:** Open the report form and inspect its PostHog event.

**At planning:** Form exists; event unverified.

### S4 · Journey step 3 — Select affected machine · owner GP · reviewer NJ · 1.5 h

**As** Luka, **I** choose the building, equipment type and specific machine **so that** my report identifies the affected equipment.

**Acceptance criteria:**
- Buildings F/E/G and relevant Washer/Dryer machine IDs are selectable; changing type clears incompatible earlier machine choice.
- Choosing a valid machine fires `student_selected_laundry_machine` with `participant_id`, `building`, `machine_type`, `machine_id` matching the UI; selecting an empty/invalid machine does not count as a valid choice.
- No personal identifiers or custom issue description are sent as event properties.
- Gigi authors and commits the implementation, and Nita independently reviews the diff and performs the production phone check.

**Smallest demo:** Choose **Building F → Dryer → D2(R)**; show selected machine and matching PostHog event.

**At planning:** Selection exists; Gigi's planned analytics code is not yet verified.

### S5 · Journey step 4 — Select problem type · owner GP · reviewer NJ · 2 h

**As** Luka, **I** identify the experienced symptom or describe another problem **so that** my report contains meaningful issue information.

**Acceptance criteria:**
- For a dryer, **Clothes remained wet**, **Stopped unexpectedly**, and **Other problem** can be selected.
- Selecting **Other problem** reveals the custom description; empty custom text prevents report submission.
- Selecting the problem fires `student_selected_problem_type` with `participant_id`, `machine_type`, `selection_kind` equal to `predefined` or `custom` as appropriate.
- No custom description text is sent to PostHog.
- Gigi authors and commits this event, and Nita independently reviews the code and checks the production result.

**Smallest demo:** Switch from a predefined dryer problem to the custom option, show validation, and inspect both privacy-safe PostHog events.

**At planning:** UI and validation exist; Gigi's planned event unverified.

### S6 · Deploy and verify the instrumented journey · owner AG · reviewer NJ · 5 h

**As** the team, **we** deploy and reconcile the journey **so that** completed student reports can be independently measured instead of inferred from clicks.

**Do deployment setup first**, even though this is listed as the last story.

**Acceptance criteria:**
- `https://laundrykiu.vercel.app` loads on mobile data and completes login → machine/issue selection → saved report → confirmation.
- The deployment uses the existing TanStack Start/Vercel/Supabase app and server-only environment secrets; `.env` protections are already committed to the app repository.
- All five journey events are visible **from production** in PostHog with the exact names and safe properties in the schema.
- The sixth schema event, `student_opened_reporting_statistics`, fires **only when the optional statistics panel is explicitly opened** and contains `participant_id`. This event is included in S6, not counted as an extra MVP journey step.
- For a specified time window and participant set, count distinct saved `report_id` values in PostHog and corresponding saved Supabase reports; record the actual window, numbers, exclusions, mismatches and outcome in the event-schema reconciliation section.
- Internal test participants are excluded from conclusions about independent student adoption.
- Nita independently verifies the deployed flow; Gigi may assist with the phone walk and event-property checks.
- README public-app and dashboard links are updated **when** each is available. Lecturer approval for the separate app repo or an `app/` copy in the team repo is obtained and documented; existing separation alone does not establish course approval.

**Smallest demo:** Open production on a phone, save a controlled report, show the event Activity stream and reconciled database count, and share the dashboard when actually created.

**At planning:** App deployed and reporting works; PostHog events, reconciliation, dashboard and code-location approval not verified.

## Execution order

1. **Avto** confirms production deployment and PostHog account access, and starts S6 setup.
2. **Nita** instruments North Star S1; **Avto** checks it against the database.
3. **Nita** instruments S2 and S3; **Gigi** reviews S2, **Avto** reviews S3.
4. **Gigi** writes and commits S4 and S5; **Nita** reviews and tests the two events.
5. **Avto** integrates production PostHog, adds the optional statistics-open event within S6, and reconciles the metric; **Nita** reviews the production gate.
6. All three document actual test outcomes and move board cards only when acceptance criteria pass.

## Slip rule

**Checkpoint:** 20:00 Asia/Tbilisi on the evening before the actual Week 7 lab.

If instrumentation runs late, **do not remove or weaken the completed reporting journey**. Prioritize the production `student_submitted_problem_report` event, correct attribution and database reconciliation. Defer optional statistics-panel analytics or presentation only with an explicit unfinished status and Sprint 2 owner; do not label unobserved events `Live`. Any blocked journey event remains an unresolved Week 7 requirement, not silently dropped. Do not substitute visits or form starts for the North Star. If capacity is short, revise estimates and redistribute reviews without making a story's implementer its own sole reviewer.

## Prototype track and pending user evidence

The Lovable clickable prototype exists: https://kiulaundryproblemreportingprototype.lovable.app. Its frozen task is in `02-design/user-testing/test-plan.md`. No formal external usability results have been documented in `02-design/user-testing/usability-findings.md` at planning time, so the repository supports **Track B (prototype exists, fewer than three documented independent sessions)**. This is not a claim that no one has been contacted offline. The lecturer requires at least three genuine usability sessions before Week 7; teammate functional tests cannot be relabeled as student sessions.

The existing test-plan recruitment and moderation assignments remain intact. Gigi can contribute to development **and** testing; now that he can commit, he may commit his own documentation and implementation changes.

## Sprint evidence and review

| Evidence | Source | Planning status |
|---|---|---|
| Public application | https://laundrykiu.vercel.app | Deployed; new production walk pending |
| Application source | https://github.com/NitaJ5/Laundry | Exists; Gigi development contributions planned |
| MVP boundary | `03-build/mvp-boundary.md` | Committed |
| Architecture | `03-build/architecture/architecture.md` | Committed; correct outdated `.gitignore` sentence |
| Schema | `03-build/analytics/event-schema.md` | Six planned events, owner adjustments proposed |
| Production PostHog Activity | PostHog project | Unverified |
| North Star count reconciliation | Event schema | Pending |
| Public analytics dashboard | README dashboard row | Pending |
| Usability findings | `02-design/user-testing/usability-findings.md` | Not documented |
| Hours, specific work windows, board link | This file | Team confirmation needed |

## DECISIONS.md line

The MVP boundary is Decision 11. Add Decision 12 to record the prototype track:

`Wk6 · Prototype track: B — published Lovable clickable prototype exists, but fewer than three independent usability sessions are documented; preserve the frozen Dryer D2 test and document at least three real sessions before Week 7 · evidence: 02-design/prototype-plan.md, 02-design/user-testing/test-plan.md, 03-build/sprints/sprint-1.md · owner: AG/NJ/GP`

**Planning integrity:** Assignments are agreed drafting intentions based on current team information, not claims that any unfinished event has been built. Fill actual hours and outcomes only from the team's real work.


## Sprint 1 execution update — 29 November 2026

### GP implementation and independent verification

| Story | Implementation owner | Independent reviewer | Execution status | Evidence |
|---|---|---|---|---|
| S2 — Username login | NJ | GP | Completed and independently verified | [Issue #2](https://github.com/Avto30/pdfse-f26-gan/issues/2) |
| S4 — Machine selection | GP | NJ | Completed, deployed and independently verified | [Commit 52092e3](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d), [Issue #4](https://github.com/Avto30/pdfse-f26-gan/issues/4) |
| S5 — Problem selection | GP | NJ | Completed, deployed and independently verified | [Commit 639dc7d](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a), [Issue #5](https://github.com/Avto30/pdfse-f26-gan/issues/5) |

### S4 implementation outcome

GP implemented student_selected_laundry_machine with participant_id, building, machine_type and machine_id.

Incomplete and invalid selections are excluded from the event. Unchanged machine selections are guarded against.

TypeScript, production build and all 24 existing automated tests passed. NJ independently reviewed the implementation and verified the deployed event on an iPhone using mobile data.

One unexpected extra event occurred during desktop testing. Two subsequent controlled tests produced exactly one event each. The original cause remains unconfirmed and is documented in Issue #4.

### S5 implementation outcome

GP implemented student_selected_problem_type with participant_id, machine_type and selection_kind.

Both predefined and custom problem selections produced the expected PostHog events. Empty custom descriptions prevented submission. Typing custom descriptions and selecting the already-selected option produced no additional problem-selection events during testing.

Custom problem description text is excluded from the event payload.

TypeScript, production build and all 24 existing automated tests passed. NJ independently reviewed the implementation and verified the deployed event on an iPhone using mobile data.

A minor cosmetic indentation issue remains. A successful custom-description submission was not tested during this session.

### S2 independent review outcome

GP independently tested the production username-login flow on a mobile phone. Successful explicit login generated the expected PostHog event. Session restoration and empty username validation generated no additional successful-login events.

GP reviewed the login callback, input validation and analytics configuration. Mobile interface screenshots were not captured. Server-side login failure handling was reviewed in code rather than tested directly.

### Completion and remaining dependencies

- S2: 7/7 acceptance criteria completed.
- S4: 10/10 acceptance criteria completed.
- S5: 9/9 acceptance criteria completed.
- All three issues are closed and contain independent review evidence.
- GP's two application implementation commits are deployed to production.
- The complete five-event journey funnel has been configured and verified, including S4 and S5.
- - Internal technical testing does not constitute independent student usability or field-week adoption evidence.

The original sprint planning information is retained above. Actual working hours and external participant outcomes must be documented separately using genuine evidence.

## Final Sprint 1 completion update — 29 November 2026

All six Sprint 1 stories have been implemented, deployed and independently reviewed.

| Story | Owner | Reviewer | Acceptance criteria | Issue status |
|---|---|---|---|---|
| S1 — Successful submission | NJ | AG | 9/9 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/1) |
| S2 — Username login | NJ | GP | 7/7 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/2) |
| S3 — Reporting form opening | NJ | AG | 6/6 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/3) |
| S4 — Machine selection | GP | NJ | 10/10 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/4) |
| S5 — Problem selection | GP | NJ | 9/9 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/5) |
| S6 — Deployment and analytics verification | AG | NJ | 12/12 | [Closed](https://github.com/Avto30/pdfse-f26-gan/issues/6) |
| **Total** | | | **53/53** | **6/6 closed** |

### Final outcomes

- All six stories moved to Done on the GitHub project board.
- All six analytics events implemented and observed in production.
- All five technical shipping-gate rungs passed.
- Complete five-event reporting funnel configured.
- Public analytics dashboard verified and linked in the README.
- Post-fix reconciliation returned three matching reports and analytics events.
- Additional independent reconciliation returned one matching report and analytics event.
- Application source included under app/ in the official team repository.
- Field-week prediction and participant responsibilities documented.

### Evidence

- [Sprint 2 plan](sprint-2.md)
- [Event schema and reconciliation](../analytics/event-schema.md)
- [Project README](../../README.md)
- [DECISIONS.md](../../DECISIONS.md)
- [GitHub project board](https://github.com/users/Avto30/projects/1)

### Limitations

Certain failure scenarios and duplicate-protection behavior were verified through source-code inspection rather than direct production testing.

The application source snapshot does not retroactively establish daily merges into the official team repository.

## Sprint 1 closure confirmation — 4 December 2026

- Original planned capacity: 16.5 person-hours.
- Completed stories: 6/6.
- Closed GitHub issues: 6/6.
- Documented acceptance criteria completed: 53/53.
- Production analytics events verified: 6/6.
- Technical shipping-gate rungs passed: 5/5.
- MVP boundary: Unchanged.
- Application source: Synchronized with the official team repository.
- Formal prototype usability evaluation: Completed with five eligible independent participants.
- Evidence-based prototype revision: Implemented and internally verified.

The team confirmed the original sprint capacity.
Exact actual working hours remain unrecorded.

The original sprint planning history and documented
technical limitations are retained.

Sprint 1 is closed. Subsequent product evaluation
and field-week activities belong to Sprint 2.

### Evidence

- [MVP boundary](../mvp-boundary.md)
- [Architecture](../architecture/architecture.md)
- [Analytics event schema](../analytics/event-schema.md)
- [Usability findings](../../02-design/user-testing/usability-findings.md)
- [Sprint 2](sprint-2.md)
Internal technical verification does not establish independent student adoption or replace formal usability testing.

This final update supersedes earlier implementation-status statements while preserving the original sprint planning history.

