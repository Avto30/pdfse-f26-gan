# Event Schema

*North star:* Successfully submitted laundry equipment-problem reports per week per user.

*North star event:* student_submitted_problem_report

*How the north star is computed from events:*

Count unique successfully submitted laundry equipment-problem reports for each participant during each ISO week, using the Asia/Tbilisi time zone and Monday as the beginning of the week.

Group successful submission events by participant_id, ISO year, and ISO week. Deduplicate by report_id so repeated event delivery does not count one saved report multiple times.

The metric measures successful reporting activity, not equipment repairs or verified machine faults.

## Events

PostHog instrumentation has been implemented for all six planned events, and all six have been observed in production. Independent technical reviews have been completed for S1–S6. On 29 November 2026, NJ completed and documented the independent S6 phone verification and reconciled a successful production submission against Supabase. These checks represent internal technical testing, not independent student adoption.

| Step | Event (actor_verb_object) | Fired by | Properties (never a name, phone, email, or message text) | Owner | Live |
|---|---|---|---|---|---|
| Acquisition / access | student_completed_username_login | Student, after successful explicit username login | participant_id, login_success: true | Nita | Yes — GP independently verified |
| Activation (precursor) | student_opened_problem_form | Student, when the reporting form becomes available after authentication | participant_id | Nita | Yes |
| Activation (precursor) | student_selected_laundry_machine | Student, when a valid equipment selection is completed or changed | participant_id, building, machine_type, machine_id | Gigi | Yes — NJ independently verified |
| Activation (precursor) | student_selected_problem_type | Student, when selecting a predefined problem or the custom problem option | participant_id, machine_type, selection_kind (predefined or custom) | Gigi | Yes — NJ independently verified |
| Activation (north star) ★ | student_submitted_problem_report | Student, after the server confirms that the report was successfully saved in Supabase | participant_id, report_id, building, machine_type, machine_id, submitted_at | Nita | Yes |
| Retention / engagement precursor | student_opened_reporting_statistics | Student, when explicitly opening the statistics panel from the reporting form | participant_id | Avto | Yes — [NJ independently verified](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134) |

## Rules we are following

- Each event uses one consistent lowercase actor_verb_object name with underscores.
- Every custom event includes the application's persistent, pseudonymous participant_id.
- PostHog should use the same participant UUID consistently for event attribution.
- We do not intentionally send usernames, real names, phone numbers, email addresses, custom problem descriptions, or session tokens to PostHog.
- report_id is the unique database identifier of a saved report, not a participant identifier.
- Events containing equipment information must refer to the actual selected building, machine type, and machine identifier.
- The North Star event fires only after successful database persistence, never merely when the Submit button is clicked.
- Failed form validation and failed database submissions must not fire the North Star event.
- Multiple clicks, retries, or repeated event delivery must not increase the count for the same saved report.
- Viewing statistics is an engagement action, not proof of long-term retention.
- Existing Supabase records alone do not prove that PostHog events were captured. Production analytics must be independently verified and reconciled against database records.
- Internal test activity must not be interpreted as independent student adoption.
- Public dashboards must not expose individual participant identifiers.

## Reconcile plan

Before trusting the analytics dashboard, we compare PostHog events against the authoritative reports stored in Supabase.

*Event most likely to fail silently:* student_submitted_problem_report

*How it would fail:*

A student may successfully save a report to Supabase, but the PostHog event might not be delivered because of a network interruption, blocked analytics request, or missing instrumentation.

Alternatively, an analytics retry could deliver the same event twice, inflating the reported submission count.

*The check that would catch it:*

1. Select one completed ISO week using the Asia/Tbilisi time zone.
2. Count saved reports in public.laundry_reports, grouped by participant UUID.
3. Count distinct PostHog student_submitted_problem_report events by report_id, grouped by the same participant UUID and week.
4. Compare the PostHog result with the corresponding Supabase counts.
5. Investigate any missing, duplicated, or mismatched events.
6. Confirm that the North Star event is emitted only for a successfully persisted report.

For the initial technical shipping gate, a shorter, explicitly defined production testing window is used.

Supabase remains the authoritative source of saved reports.

*Who runs the check in Week 7:* Avto, with Nita assisting with database verification and independently reviewing S6. Gigi assists with application event verification.

*Current verification status:* All six planned analytics events have been implemented and observed in production. Independent S6 phone verification was completed by NJ on 29 November 2026. The original post-fix reconciliation returned three distinct Supabase reports and three matching PostHog submission events. A subsequent independent NJ production test returned one matching Supabase record and one corresponding PostHog event, with identical report IDs, participant IDs and submission timestamps.

The complete five-event journey funnel is configured. PostHog uses the Asia/Tbilisi timezone and Monday–Sunday weekly boundaries. All four known internal test accounts have explicit exclusion rules. Functional filtering verification returned four submission events with filtering disabled and zero with filtering enabled.

The original reconciliation discrepancy remains documented below. All verification described here represents internal technical testing rather than genuine student adoption.

## Gate reconcile (Lab 7)

*Date:* 28 November 2026

*Production URL walked:* https://laundrykiu.vercel.app

*Walked by:* AG

*On a phone, mobile data:* Yes (LTE).

### Reconciliation results

| Source | Count | Window (UTC) | Exactly how it was counted |
|---|---:|---|---|
| PostHog | 3 | 27 November 2026, 20:50–21:50 | Trends insight, total count of student_submitted_problem_report. All three report IDs were distinct and matched Supabase records. |
| Supabase | 3 | 27 November 2026, 20:50–21:50 | Count of distinct saved report IDs using the SQL query below. |

*Database query:*

SELECT COUNT(DISTINCT id) AS saved_reports
FROM public.laundry_reports
WHERE created_at >= '2026-11-27 20:50:00+00'
  AND created_at < '2026-11-27 21:50:00+00';

*Match:* Yes, for the post-fix testing window.

The corresponding local testing window was 28 November 2026, 00:50–01:50 Asia/Tbilisi.

Internal test events were included in both sources for this technical reconciliation.

### Original discrepancy

The original reconciliation window (27 November 2026, 20:40–21:35 UTC) contained four saved Supabase reports but only three PostHog submission events.

| Source | Original count | Post-fix count |
|---|---:|---:|
| Supabase | 4 | 3 |
| PostHog | 3 | 3 |
| Difference | 1 | 0 |

The missing report was submitted at 20:44:11 UTC. The discrepancy was consistent with the earlier incorrect PostHog project token configuration.

The production environment variable was corrected in Vercel and the application was redeployed.

The subsequent reconciliation used a separately declared post-fix window and returned three saved reports and three PostHog events, with matching report IDs, participant IDs, and submission timestamps.

The original missing event was not deleted, fabricated, or backfilled. The historical discrepancy remains part of the verification record.

*Analytics implementation:* [North Star instrumentation commit](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec).

*Reconciliation evidence:* [Saved PostHog insight](https://eu.posthog.com/project/371831/insights/nCZCXBjm).

### Silent failure predicted in Lab 5

*Event most likely to fail silently:* student_submitted_problem_report.

*Predicted failure:* A student may successfully save a report to Supabase, but the PostHog event might not be delivered because of a network interruption, blocked analytics request, or missing instrumentation.

*Did it happen?* Yes. One report was successfully persisted in Supabase without a corresponding PostHog event during initial configuration testing. Comparing the database records against PostHog revealed the discrepancy.

### Privacy and internal testing

AG configured and verified the following PostHog privacy and analytics settings:

- Discard client IP data was enabled.
- GeoIP enrichment was paused.
- A subsequent production submission contained no populated IP or GeoIP event properties.
- Internal test participant IDs were excluded using participant_id does not equal filters.
- Internal test filtering is enabled by default for new insights.
- The reconciliation insight retains internal test events as technical verification evidence.
- Individual participant breakdowns are maintained privately.
- The public dashboard displays aggregated results without individual participant identifiers.


*Internal filter set in PostHog — verified on 29 November 2026:*

- User not in Internal / Test users cohort.
- Explicit participant_id exclusion for teststudent01.
- Explicit participant_id exclusion for teststudent02.
- Explicit participant_id exclusion for hw2_test_nj.
- Explicit participant_id exclusion for hw2_test_ag.

All four known internal test accounts were identified in the Supabase participants table. Their exclusion rules were verified in PostHog project settings.

| Filtering verification | Submission events |
|---|---:|
| Internal test-user filtering disabled | 4 |
| Internal test-user filtering enabled | 0 |

Both queries used the same seven-day date range and the student_submitted_problem_report event.

All four observed submission events were successfully excluded. The other two test accounts had no submission events in the selected period, so their exclusion rules were verified through configuration rather than individual submission tests.

Internal filtering remains enabled for adoption analytics. The private reconciliation insight retains test activity for technical verification.

Any newly created internal test accounts must be excluded before field-week analysis. Full participant UUIDs are intentionally omitted from public documentation.
  

### Dashboard

*Public dashboard:* [KIU Laundry — North Star Dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)

*Private North Star insight:* [Weekly Reports per User](https://eu.posthog.com/project/371831/insights/ixBBURXm)

*Last verified:* 29 November 2026.

| Tile | Configuration | Status |
|---|---|---|
| North Star — Weekly Successful Reports | Weekly distinct report_id count without participant breakdown | Configured |
| Journey Funnel — Report Submission | Complete five-event sequential reporting journey | Configured |
| Weekly Retention — Returning Reporters | Successful submission followed by subsequent successful submissions, tracked over four weeks | Configured |

#### Journey funnel

The complete funnel contains the following events in sequential order:

1. student_completed_username_login
2. student_opened_problem_form
3. student_selected_laundry_machine
4. student_selected_problem_type
5. student_submitted_problem_report

The funnel aggregates unique users, uses a 14-day conversion window and calculates overall conversion. Internal test-user filtering is enabled.

Returning participants with an existing authenticated session may bypass explicit login. The optional statistics-opening event is tracked separately.

#### Metric configuration

- Timezone: Asia/Tbilisi (UTC+04:00).
- Weekly boundaries: Monday to Sunday.
- Aggregation: uniqExact(properties.report_id).
- Time grouping: Weekly.
- North Star and funnel date range: Last 30 days.
- All four known internal test accounts have explicit exclusion rules.

#### Public and private analytics

The public dashboard displays aggregate weekly counts without participant identifiers.

The separate private North Star insight uses a participant_id breakdown to measure distinct successful reports per week per participant. Its current breakdown limit is 25, which is sufficient for the planned field-week cohort but may require adjustment as participation grows.

The private participant-level insight is not attached to the public dashboard.

Public dashboard access was verified in an Incognito browser window without authentication. All three intended tiles were visible, with no individual participant identifiers displayed.

The retention chart confirmed Monday–Sunday weekly boundaries after the project settings were updated.

#### Current data limitations

No qualifying independent student activity was visible during final dashboard verification. Internal test submissions were excluded successfully.

Empty charts and zero-sized retention cohorts do not establish student adoption, conversion or retention. These outcomes must be evaluated using genuine field-week activity.


### S6 statistics event

AG implemented student_opened_reporting_statistics, which fires when the optional statistics panel is explicitly opened from the reporting form.

*Properties:*

- participant_id

The event does not fire when the statistics panel is closed.

*Technical verification:*

| Check | Result |
|---|---|
| TypeScript check | Passed |
| Production build | Passed |
| Automated test files | 3/3 passed |
| Existing automated tests | 24/24 passed |
| GitHub commit attribution | Avto30 |
| Production deployment | Ready |
| Production analytics event | Observed |


*Independent production verification — 29 November 2026:*

NJ independently tested the deployed statistics feature on an iPhone using Mobile Safari, mobile data and an existing internal test account.

| Action | Total observed statistics events | New events | Result |
|---|---:|---:|---|
| Initial baseline | 4 | — | Confirmed |
| Open statistics | 5 | 1 | Passed |
| Hide statistics | 5 | 0 | Passed |
| Reopen statistics | 6 | 1 | Passed |

The inspected event contained the expected pseudonymous participant_id. No username, email, password or custom problem description was observed in the inspected properties.

NJ also reviewed the implementation in src/routes/index.tsx and confirmed that the event is captured only when the statistics panel is explicitly opened.

### Additional independent submission reconciliation

After completing the statistics-opening test, NJ performed a separate controlled production submission on 29 November 2026.

| Verification | Result |
|---|---|
| Production report submission | Successful |
| Corresponding PostHog event | Observed |
| Matching Supabase records | 1 |
| Report ID match | Passed |
| Participant ID match | Passed |
| Submission timestamp match | Passed |

The independent reconciliation returned one saved database record and one corresponding analytics event.

This additional check does not replace or erase the original reconciliation discrepancy.

All activity was internal technical testing, not independent student adoption.

*Implementation:* [S6 commit by Avto30](https://github.com/NitaJ5/Laundry/commit/04fcffe4694f3ab1ea09aa59bfed2ef51e18289d).

*Independent reviewer evidence:* [NJ verification — Issue #6](https://github.com/Avto30/pdfse-f26-gan/issues/6#issuecomment-7246656134).

*Reviewer verdict:* PASS for controlled statistics-opening behavior and production submission reconciliation.



### Review and remaining work

*Checked by:* AG, NJ and GP.

*Last verification date:* 29 November 2026.

| Task | Status |
|---|---|
| Implementation of all six analytics events | Completed |
| Independent S6 phone verification | Passed |
| Five-event journey funnel | Configured and verified |
| Exclusion of all four known internal test accounts | Configured and verified |
| Asia/Tbilisi timezone | Verified |
| Monday–Sunday weekly boundaries | Verified |
| Public aggregate dashboard | Verified without authentication |
| Private participant-level North Star insight | Configured |
| Post-fix database and analytics reconciliation | Passed |
| Additional independent submission reconciliation | Passed |

### Known limitations and follow-up

- The original reconciliation discrepancy of four Supabase reports and three PostHog events remains documented.
- Two internal test accounts had no submission events during filtering verification. Their exclusion rules were verified through configuration.
- Returning authenticated participants may bypass the explicit login step in the funnel.
- The private participant-level insight currently has a breakdown limit of 25.
- Independent S1 and S3 reviewer comments have been documented, and both issues are closed. S1 database failure handling and S3 duplicate protection were reviewed through source-code inspection rather than full production stress testing.
  - [S1 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247822200)
  - [S1 negative-path verification](https://github.com/Avto30/pdfse-f26-gan/issues/1#issuecomment-7247866812)
  - [S3 independent review](https://github.com/Avto30/pdfse-f26-gan/issues/3#issuecomment-7247881557)
- Newly created internal test accounts must be excluded from adoption analytics.
- Genuine student adoption, conversion and retention remain to be evaluated during field-week testing.
- Future completed weeks should be reconciled against Supabase using consistent participant IDs, report IDs and ISO-week boundaries.

Internal technical verification must not be interpreted as independent student adoption or usability evidence.



## Additional event verification — 29 November 2026

| Event | Implementation evidence | Independent review |
|---|---|---|
| student_completed_username_login | NJ implementation | [GP review — Issue #2](https://github.com/Avto30/pdfse-f26-gan/issues/2#issuecomment-7245321526) |
| student_selected_laundry_machine | [GP commit 52092e3](https://github.com/NitaJ5/Laundry/commit/52092e3ce5b7d57da1dfd08b22c49a03b592282d) | [NJ review — Issue #4](https://github.com/Avto30/pdfse-f26-gan/issues/4#issuecomment-7244771129) |
| student_selected_problem_type | [GP commit 639dc7d](https://github.com/NitaJ5/Laundry/commit/639dc7df70b26c8b20fae0f25a36df4473e2791a) | [NJ review — Issue #5](https://github.com/Avto30/pdfse-f26-gan/issues/5#issuecomment-7245177844) |

Both GP implementation commits passed TypeScript checks, production builds and all 24 existing automated tests.

Production testing confirmed the required event properties and predefined/custom problem classification. Invalid selections and empty custom descriptions were tested.

S4 produced one unexpected extra event during desktop testing. Subsequent controlled tests did not reproduce it.

S5 retains a minor cosmetic indentation issue. Successful custom-description submission was not tested during this session.

S2 server-side login failure handling was reviewed in code rather than tested directly.

All testing described here used internal test activity and must not be counted as independent student adoption evidence.

## Production analytics recheck — 4 December 2026

During field-week preparation, AG investigated an apparent
absence of recent production analytics events.

Historical analytics events remained accessible. Source-code
inspection confirmed that automatic pageview and general
interaction tracking were intentionally disabled.

Controlled testing was performed using an existing internal
test account in Chrome and Chrome Incognito.

| Verification | Result |
|---|---|
| Username login event | Passed |
| Reporting-form opening event | Passed |
| Machine-selection event | Passed |
| Problem-selection event | Passed |
| PostHog network requests | HTTP 200 |
| Internal-user exclusion for tested custom events | Passed |

Machine-selection and problem-selection events were initially
not visible in PostHog Activity.

PostHog debug mode subsequently confirmed that both events
were generated by the application. Both events later appeared
in PostHog Activity.

The precise reason for the initial absence remains unconfirmed.
Delayed event delivery or processing is a possible explanation.

A PostHog warning concerning memory persistence and repeated
participant identification was observed. This remains a
potential reliability concern, not a confirmed cause.

No analytics configuration or application code was changed
during this investigation.

No reports were submitted during these controlled checks.

Successful report submission and statistics-opening behavior
have not yet been independently reverified following the
latest application changes.

All controlled activity is excluded from independent
field-week adoption analysis.

## Production submission and statistics recheck — 4 December 2026

NJ performed a controlled production verification following
the recent application changes.

An existing internal test account was used.

### Submission and database verification

| Verification | Result |
|---|---|
| Database report count before submission | 8 |
| Database report count after submission | 9 |
| New matching database records | 1 |
| Successful submission confirmation | Passed |
| Custom problem description persistence | Passed |
| PostHog successful submission events | 1 |
| Report ID match | Passed |
| Participant ID match | Passed |
| Submission timestamp match | Passed |
| Equipment properties match | Passed |
| Internal-user exclusion | Passed |

The controlled report was submitted on 4 December 2026
at 00:15:44 Georgian time.

The database timestamp was
2026-12-03 20:15:44.116201 UTC.

The report concerned Building E, Dryer D4(R), with an
explicitly labelled internal test description.

The custom description was stored in Supabase but was
not present in the inspected PostHog custom event properties.

The reconciliation returned one saved database record and
one corresponding PostHog successful submission event.

With internal-user filtering enabled, the last-hour
submission count decreased from one to zero.

### Statistics verification

During an initial attempt, the statistics button and
participant account controls disappeared from the interface.

NJ repeated the test in a fresh Chrome Incognito session.

The issue was not reproduced during the fresh-session test.
The exact cause remains unconfirmed.

| Verification | Result |
|---|---|
| Open statistics panel | Passed |
| Display weekly statistics | Passed |
| Display all-time statistics | Passed |
| Hide statistics panel | Passed |
| Reopen statistics panel | Passed |
| Statistics-opening analytics event | Observed |
| Required participant_id property | Present |

Four recent statistics-opening events were visible in
PostHog, including earlier attempts and the fresh-session
test.

### Conclusion

All six planned custom analytics events have now been
observed in production following the recent application
changes.

Successful report submission, database persistence and
the North Star event were reconciled successfully.

The production confirmation wording initially described
reports as simulated.

NJ subsequently corrected the wording to confirm that
reports are successfully saved for the campus study,
without guaranteeing equipment inspection or repair.

The corrected production deployment was verified as
Ready and Current in Vercel.

Evidence:
- [Production correction commit](https://github.com/NitaJ5/Laundry/commit/9cf3254de0d7e042bfe5e999e581ccaef2c4b2f7)
- [Official team repository synchronization](https://github.com/Avto30/pdfse-f26-gan/commit/3038cb2fd8ce266f5e3f0d48f7f625495b16e49c)

The corrected wording was verified in the source code
and deployment status. A separate end-to-end submission
test of this wording was not recorded.

The earlier session issue and PostHog memory-persistence
warning remain documented limitations.

All activity described here was controlled internal
technical testing and must not count toward independent
student adoption or the frozen field-week prediction.
## Milestone 2 shipping gate — 13 December 2026

**Responsible:** AG / NJ
**Application:** https://laundrykiu.vercel.app
**Device:** iPhone, Mobile Safari
**Connection:** Mobile data, confirmed by AG following the test on 13 December 2026
**Account:** Existing internal test account
**Result:** PASS — controlled end-to-end test

### Reporting journey

| Verification | Result |
|---|---|
| Production website access | PASS |
| Username login | PASS |
| Reporting form access | PASS |
| Equipment selection | PASS |
| Problem selection | PASS |
| Successful report submission | PASS |
| Reporting statistics | PASS |
| Database persistence | PASS |

The controlled submission was made on 13 December
2026 at 19:23:06 Asia/Tbilisi time.

Selected equipment:

- Building F
- Washing machine W2(L)
- Did not drain/spin correctly

### Reporting statistics

| Statistic | Before | After |
|---|---:|---:|
| This week's reports | 0 | 1 |
| All-time reports | 1 | 2 |

The displayed statistics matched the database counts.

### Production analytics verification

| Event | Observed |
|---|---|
| student_completed_username_login | Yes |
| student_opened_problem_form | Yes |
| student_opened_reporting_statistics | Yes |
| student_selected_laundry_machine | Yes |
| student_selected_problem_type | Yes |
| student_submitted_problem_report | Yes |

All six custom events were observed for the same
internal participant.

The problem-selection and submission events were
initially absent from PostHog Activity but appeared
after reloading the event list.

The exact cause of the temporary delay remains
unconfirmed. No code or analytics configuration
changes were required.

### Database-to-analytics reconciliation

| Verification | Result |
|---|---|
| Matching Supabase records | 1 |
| Corresponding PostHog submission events | 1 |
| Exact report ID match | PASS |
| Participant ID match | PASS |
| Equipment properties match | PASS |
| Submission timestamp match | PASS |

### Internal-user exclusion

| PostHog submission events, last 24 hours | Count |
|---|---:|
| Internal-user filter OFF | 3 |
| Internal-user filter ON | 2 |
| Controlled test submission excluded | 1 |

The internal test submission was successfully
excluded from adoption measurements.

The remaining two submissions require separate
verification as genuine independent student activity.

### Conclusion

The controlled production reporting journey passed.

The application successfully stored the report,
updated reporting statistics and produced all six
planned analytics events.

This successful test does not erase the historical
SLO failures or establish long-term reliability.

The controlled submission is not independent
student adoption evidence.

### Evidence

- Production mobile test performed by the team.
- PostHog Activity and event property screenshots.
- Read-only Supabase reconciliation.
- [Production application](https://laundrykiu.vercel.app)
- [Production source commit](https://github.com/NitaJ5/Laundry/commit/8b2ee3c9bccdb0dea71e58c2611093cb51928f8e)
- [Reliability audit](../reliability/slo-sheet.md)

Private participant and report identifiers are
intentionally omitted from this public document.

## Post-Milestone 2 production verification — 1 January 2027

**Independent tester:** GP
**Database verification:** NJ
**Analytics verification:** AG
**Environment:** Production
**Application:** https://laundrykiu.vercel.app
**Browser:** Chrome Incognito
**Result:** PASS — controlled internal reporting test

### Purpose

Verify the production reporting journey and analytics
integration following the lecturer's reliability feedback
and the recovery of the paused Supabase project.

This is an internal technical verification, not an
independent student adoption or formal usability test.

### Initial production smoke test

GP independently checked the application after NJ
resumed the Supabase production project.

| Verification | Result |
|---|---|
| Production website access | PASS |
| Report a Problem button | PASS |
| Privacy notice accessibility | PASS |
| Username login | PASS |
| Building selection | PASS |
| Machine type selection | PASS |
| Machine identifier selection | PASS |
| Problem category selection | PASS |
| Reporting statistics access | PASS |
| Session persistence after refresh | PASS |
| Logout | PASS |

A new internal test account was created during
the initial smoke test.

AG subsequently added its participant identifier
to the existing PostHog internal-user exclusion
rules before the controlled report submission.

### Controlled report submission

GP submitted one explicitly labelled internal
test report on 1 January 2027 at 22:14:59
Asia/Tbilisi time.

| Property | Value |
|---|---|
| Building | Building F |
| Machine type | Dryer |
| Machine identifier | D2(R) |
| Problem category | Other problem |
| Description classification | Internal reliability test |
| Submission confirmation | PASS |

The description explicitly stated that the report
did not represent a genuine equipment fault.

The confirmation screen correctly stated that
the report had been saved for the campus study,
without guaranteeing inspection or repair.

### Database and analytics verification

NJ verified database persistence using read-only SQL.

AG independently inspected the corresponding
PostHog submission event.

| Verification | Result |
|---|---|
| Matching saved database records | 1 |
| Corresponding submission events | 1 |
| Exact report ID match | PASS |
| Participant attribution | PASS |
| Building property | PASS |
| Machine type property | PASS |
| Machine identifier property | PASS |
| Submission timestamp | PASS |

The submission event was initially absent from
the PostHog Activity results.

It became visible approximately four minutes
after submission.

The exact cause of the temporary visibility
delay remains unconfirmed.

No application code change or redeployment
was required to obtain the matching event.

### Custom analytics event verification

All six planned custom event types were observed
across the day's internal testing activity.

| Event | Observed |
|---|---|
| student_completed_username_login | Yes |
| student_opened_problem_form | Yes |
| student_selected_laundry_machine | Yes |
| student_selected_problem_type | Yes |
| student_submitted_problem_report | Yes |
| student_opened_reporting_statistics | Yes |

The existing event names and North Star
metric definition remain unchanged.

### Reporting statistics verification

Following the controlled submission, GP reopened
the reporting statistics panel.

| Statistic | Observed result |
|---|---:|
| This week's reports | 1 |
| All-time reports | 1 |

Both displayed counts were consistent with
the controlled test account's reporting activity.

### Internal-user exclusion verification

AG verified the updated internal-user filters.

The PostHog configuration contained five explicit
participant_id exclusion rules and the existing
internal/test-user cohort exclusion.

| Submission events, 15 Nov 2026–1 Jan 2027 | Count |
|---|---:|
| Before controlled test, filter OFF | 8 |
| Before controlled test, filter ON | 2 |
| After controlled test, filter OFF | 9 |
| After controlled test, filter ON | 2 |

The controlled submission was successfully
excluded from student adoption analytics.

The new test account's custom events were
excluded when internal-user filtering was enabled.

Three system-generated Identify events remained
visible. These are not North Star submission
events and do not contribute to the custom
reporting funnel.

The internal-user status of one additional
historical account remains unconfirmed.
Its classification was not changed.

This may affect historical activation and
funnel measurements.

### Conclusion

The controlled production reporting journey
passed successfully.

The application saved the report, displayed
accurate reporting statistics and produced
the corresponding North Star analytics event.

The current integration was verified without
requiring a new code change or deployment.

This result does not erase historical analytics
failures, establish continuous availability
or guarantee future event delivery.

The new report is internal testing evidence
and must not count toward genuine student
adoption or recruitment experiment outcomes.

### Evidence

- GP production smoke test and submission
  confirmation, 1 January 2027.
- GP reporting statistics verification.
- NJ read-only Supabase record verification.
- AG PostHog Activity and event property inspection.
- AG internal-user exclusion verification.
- [Production application](https://laundrykiu.vercel.app)
- [Production source commit](https://github.com/NitaJ5/Laundry/commit/8b2ee3c9bccdb0dea71e58c2611093cb51928f8e)
- [Reliability investigation and SLO results](../reliability/slo-sheet.md)

Raw report IDs, participant identifiers and
private account details are intentionally omitted
from this public documentation.
