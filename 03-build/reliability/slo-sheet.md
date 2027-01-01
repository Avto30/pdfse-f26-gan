# SLO Sheet — KIU Laundry

**Team:** GAN
**Owner:** AG
**Original measurement:** 13 December 2026
**Last updated:** 1 January 2027
**Status:** Current 28-day SLO met — 100% (4/4); historical failure preserved; continued monitoring required.

## Service level objective

| Requirement | Definition |
|---|---|
| The promise, in our user's words | When I successfully report a laundry problem, I want my report to be counted once in the campus study, without being lost or double-counted. |
| Indicator | Percentage of distinct saved database report IDs represented in PostHog through the student_submitted_problem_report event and its report_id property. |
| Target and window | At least 95% of saved reports represented in deduplicated analytics over a rolling window of 28 completed calendar days, using Asia/Tbilisi time. |
| Error budget | At most 5% of saved reports may be missing from analytics. This permits five misses per 100 saved reports. |
| What we do when the budget is spent | Pause nonessential feature expansion and prioritize reliability investigations and corrections. AG coordinates the decision with NJ and GP. Security and privacy corrections remain permitted. |
| Today, with honest numbers | Original measurement: 5/9 (55.56%), target not met. Follow-up measurement on 1 January 2027: 4/4 (100%) over the latest 28 completed calendar days, target met. Both samples are small. |
| Known risk | Successful database submissions may not produce corresponding analytics events because of configuration problems, blocked requests, network interruptions or instrumentation failures. |

## User evidence

The promise is proposed user-centered wording,
not a verbatim interview quotation.

- [Interview 05](../../01-discovery/interview-logs/real/05-student-campus.md):
  the student expressed a need for a way to
  communicate laundry equipment problems.
- [Interview 03](../../01-discovery/interview-logs/real/03-student-campus.md):
  equipment problems caused frustration and wasted time.
- [Prototype usability findings](../../02-design/user-testing/usability-findings.md):
  participants expected their reports to accomplish
  something meaningful.

The product promises reliable recording and counting
of experienced problems, not maintenance or repair.

## Measurement method

Authoritative source: Supabase public.laundry_reports.

Analytics source: PostHog.

Event: student_submitted_problem_report.

Primary property: report_id.

See [event schema](../analytics/event-schema.md).

The indicator is calculated as:

Matched distinct report IDs / distinct saved database
report IDs × 100.

Repeated analytics events for the same report ID are
deduplicated. Unexpected analytics report IDs are
investigated separately.

If no reports were saved during the observation window,
the indicator is undefined rather than automatically
100%.

## Actual measurement — 13 December 2026

Observation window:

- Start: 15 November 2026, 00:00 Asia/Tbilisi.
- End: 13 December 2026, 00:00 Asia/Tbilisi, exclusive.
- Duration: 28 completed calendar days.

Internal technical test reports are included because
this measurement concerns technical reliability,
not independent student adoption.

### PostHog configuration

- Event: student_submitted_problem_report.
- SQL expression: uniqExact(properties.report_id).
- Grouping: day.
- Breakdown: report_id.
- Internal-user filter: OFF.
- Custom range: 15 November, 00:00 through
  12 December, 23:59.

The PostHog date selector provides minute-level
precision. The database query uses an exclusive
timestamp boundary.

The exported CSV contained five distinct report IDs.

| Date | Distinct report IDs |
|---|---:|
| 28 November | 3 |
| 29 November | 1 |
| 4 December | 1 |
| Total | 5 |

### Supabase verification

The following read-only query returned nine saved
reports:

```sql
SELECT COUNT(DISTINCT id) AS total_saved_reports
FROM public.laundry_reports
WHERE created_at >= '2026-11-15 00:00:00+04'
  AND created_at < '2026-12-13 00:00:00+04';
```

The five exported PostHog report IDs were then
compared against the database using a read-only
FULL OUTER JOIN on report ID.

### Reconciliation results

| Measurement | Count |
|---|---:|
| Distinct saved database reports | 9 |
| Distinct PostHog report IDs | 5 |
| Matching report IDs | 5 |
| Missing from PostHog export | 4 |
| Unexpected PostHog report IDs | 0 |

Measured coverage: 5 / 9 = 55.56%.

Missing-report rate: 4 / 9 = 44.44%.

Target: 95%.

Maximum permitted misses for nine measurements: 0.

Observed misses: 4.

Error budget: EXCEEDED.

SLO verdict: NOT MET.

### Worst observed result

Four individual saved reports had no matching
report ID in the analytics export.

For each of those reports, analytics coverage
was zero.

Nine measurements are sufficient to identify
the observed discrepancy but insufficient to
establish stable long-term reliability.

## Reliability incidents and risks

The earlier Lab 7 reconciliation identified
one missing analytics event associated with
incorrect PostHog configuration.

The configuration was corrected, and subsequent
controlled verification returned matching database
and analytics records.

Today's broader measurement reveals four missing
report IDs. The precise causes of all four missing
records have not been established.

On 13 December 2026, the Supabase project was
discovered to be paused.

NJ resumed the project at approximately 13:14
Georgian time and confirmed reporting-form access.

The beginning and duration of the downtime are
unknown.

The Supabase incident is a separate reliability
concern and is not established as the cause of
the four missing analytics records.

## Response to the exceeded error budget

AG will coordinate the reliability review.

NJ will investigate the submission instrumentation,
database availability and analytics configuration.

GP will assist with independent verification.

The team will prioritize:

1. Investigating missing report IDs privately.
2. Checking event delivery and configuration.
3. Verifying controlled production submissions.
4. Repeating the database-to-analytics reconciliation.
5. Monitoring the indicator in subsequent windows.

Nonessential feature expansion remains paused
until reliability has been reviewed.

Historical analytics events must not be fabricated,
deleted or silently backfilled to improve the score.

## Measurement limitations

- This indicator measures analytics coverage of
  successfully saved reports.
- It does not measure the success rate of all
  attempted submissions, submission latency or uptime.
- The current reconciliation verifies report ID
  correspondence, not every participant and timestamp
  property.
- Deduplicated counts do not establish the absence
  of repeated raw event delivery.
- Internal test activity is not evidence of
  independent student adoption.
- The sample is small and does not establish
  future reliability.
- No repair or maintenance outcome is measured.

## Evidence

- [Event schema and historical reconciliation](../analytics/event-schema.md)
- [Experiment and database incident](../experiments/experiment-1.md)
- [Private PostHog reconciliation insight](https://eu.posthog.com/project/371831/insights/nCZCXBjm)
- PostHog CSV export, 13 December 2026.
- Supabase read-only reconciliation, 13 December 2026.

Only aggregate results are published here.
Raw report IDs and private records are not
included in the repository.

## Post-Milestone 2 reliability follow-up — 1 January 2027

**Coordinator:** AG  
**Technical verification:** NJ  
**Independent production testing:** GP

### Purpose

Investigate the four missing analytics report IDs
identified during Milestone 2, following the lecturer's
feedback, and verify the current production integration
before further independent student recruitment.

The original SLO measurement and its failed verdict
remain unchanged.

### Database availability incident

On 1 January 2027, at approximately 21:40 Asia/Tbilisi
time, NJ discovered that the Supabase production
project was paused again.

NJ resumed the project. A read-only database query
completed successfully at 21:46:22 and returned:

| Measurement | Count |
|---|---:|
| Participant accounts | 7 |
| Session records | 38 |
| Saved reports | 12 |

These are aggregate database counts, including
internal technical activity.

The beginning and duration of the downtime remain
unknown. Successful database recovery does not
establish continuous application availability.

Vercel production deployment 8b2ee3c was verified
as Ready and Current.

### Historical reconciliation and root cause investigation

AG retrieved the existing PostHog submission events
with internal-user filtering disabled.

NJ compared the distinct report IDs against
Supabase using read-only SQL.

Before the new controlled submission, the results were:

| Date (Asia/Tbilisi) | Saved | Matched | Missing |
|---|---:|---:|---:|
| 22 November 2026 | 3 | 0 | 3 |
| 28 November 2026 | 4 | 3 | 1 |
| 29 November 2026 | 1 | 1 | 0 |
| 4 December 2026 | 1 | 1 | 0 |
| 13 December 2026 | 3 | 3 | 0 |
| Total | 12 | 8 | 4 |

No unexpected PostHog report IDs were identified
in this reconciliation.

The four missing records were investigated using
their database timestamps and application commit history.

| Missing report timestamp (Asia/Tbilisi) | Finding |
|---|---|
| 22 Nov 2026, 00:41:36 | Predates North Star instrumentation |
| 22 Nov 2026, 00:49:37 | Predates North Star instrumentation |
| 22 Nov 2026, 01:15:22 | Predates North Star instrumentation |
| 28 Nov 2026, 00:44:11 | Matches the previously documented incorrect-token incident |

The first three reports predate the introduction
of PostHog submission instrumentation.

The PostHog SDK was introduced on 28 November
at approximately 00:34 Asia/Tbilisi time.

The North Star submission event was added at
approximately 00:41.

Evidence:

- [PostHog SDK integration](https://github.com/NitaJ5/Laundry/commit/de4b5b5136de623200cb21bd586c97e84e6f8250)
- [North Star event implementation](https://github.com/NitaJ5/Laundry/commit/92888833ec5f309a6a9784df2d0fb677b2f69cec)
- [Historical event schema and reconciliation](../analytics/event-schema.md)

The fourth missing report's timestamp matches the
earlier configuration incident documented in the
event schema.

Incorrect PostHog token configuration is the
best-supported explanation for this record.
Independent evidence of the original failed
network request is unavailable.

No evidence establishes that Supabase pausing
caused these four historical missing events.

### Independent controlled submission

GP completed a controlled production submission
on 1 January 2027 at 22:14:59 Asia/Tbilisi time.

The submission was explicitly labelled as an
internal reliability test, not a genuine equipment fault.

NJ verified that one corresponding database
record existed.

AG verified that PostHog received the submission
event and that its report ID and relevant event
properties matched the database record.

The event was initially absent from the Activity
results but became visible approximately four
minutes after submission.

The exact cause of the temporary visibility delay
remains unconfirmed.

All six planned custom analytics event types
were observed across the day's internal tests.

GP also verified the reporting statistics,
which displayed one weekly report and one
all-time report.

AG added the new confirmed internal test account
to the existing participant exclusion rules.

With internal-user filtering enabled, the
extended-period submission count remained two.
With filtering disabled, it increased to nine.

The controlled submission is included in technical
reliability measurements but excluded from
independent student adoption analytics.

### Final reconciliation

Measurement date: 1 January 2027.

Timezone: Asia/Tbilisi (UTC+4).

Method: compare distinct saved Supabase report IDs
against distinct PostHog submission report IDs.
Internal test activity is included.

| Measurement | Saved | Matched | Missing | Coverage |
|---|---:|---:|---:|---:|
| Original SLO: 15 Nov–12 Dec | 9 | 5 | 4 | 55.56% |
| Extended period: 15 Nov–1 Jan | 13 | 9 | 4 | 69.23% |
| Post-fix period: 28 Nov, 00:50–1 Jan | 9 | 9 | 0 | 100% |
| Current 28 completed days: 4–31 Dec | 4 | 4 | 0 | 100% |

The extended and post-fix measurements include
activity through the verification on 1 January.
They are not separate rolling SLO measurements.

The current official SLO window is:

- Start: 4 December 2026, 00:00 Asia/Tbilisi.
- End: 1 January 2027, 00:00 Asia/Tbilisi, exclusive.
- Duration: 28 completed calendar days.

### Current error budget

| Measurement | Result |
|---|---|
| SLO target | 95% |
| Current measured coverage | 100% |
| Saved reports in current window | 4 |
| Missing reports | 0 |
| Missing-report rate | 0% |
| Maximum permitted misses | 0 |
| Error budget | Not exceeded |
| Current SLO verdict | MET |

The current sample meets the numerical target
but is too small to establish stable long-term
reliability.

### Corrective action and follow-up

The investigation found no new unmatched saved
report after the historical configuration correction.

No new application code changes or redeployment
were required during this follow-up.

The Supabase project was resumed, and the new
confirmed internal test account was excluded
from adoption analytics.

One additional historical account has unverified
internal-user status. Its classification remains
unchanged pending confirmation. This introduces
uncertainty into historical activation and funnel
measurements.

The team will:

- Check production database availability before
  inviting independent students.
- Check availability during the next recruitment
  experiment and before Demo Day.
- Reconcile new saved reports with PostHog events.
- Investigate repeated event-visibility delays
  if they affect experiment measurement.
- Retain the existing 95% SLO and 28-day window.

Supabase availability remains a separate
operational risk. Analytics coverage measures
successfully saved reports, not uptime or the
success rate of all attempted submissions.

Historical failures have not been removed,
fabricated or backfilled.

### Follow-up evidence

- Supabase recovery and aggregate database query,
  1 January 2027.
- Vercel production deployment verification.
- Historical application commit inspection.
- PostHog Activity and event-property verification.
- GP controlled production submission.
- Supabase read-only report ID reconciliation.
- [Production application](https://laundrykiu.vercel.app)
- [Production source commit](https://github.com/NitaJ5/Laundry/commit/8b2ee3c9bccdb0dea71e58c2611093cb51928f8e)
- [Event schema](../analytics/event-schema.md)

Raw participant identifiers, report IDs and private
records are intentionally omitted from this public
document.
