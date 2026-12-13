# SLO Sheet — KIU Laundry

**Team:** GAN
**Owner:** AG
**Date:** 13 December 2026
**Status:** Measured — target not met.

## Service level objective

| Requirement | Definition |
|---|---|
| The promise, in our user's words | When I successfully report a laundry problem, I want my report to be counted once in the campus study, without being lost or double-counted. |
| Indicator | Percentage of distinct saved database report IDs represented in PostHog through the student_submitted_problem_report event and its report_id property. |
| Target and window | At least 95% of saved reports represented in deduplicated analytics over a rolling window of 28 completed calendar days, using Asia/Tbilisi time. |
| Error budget | At most 5% of saved reports may be missing from analytics. This permits five misses per 100 saved reports. |
| What we do when the budget is spent | Pause nonessential feature expansion and prioritize reliability investigations and corrections. AG coordinates the decision with NJ and GP. Security and privacy corrections remain permitted. |
| Today, with honest numbers | Nine saved reports measured. Five matched and four were missing from the analytics export. Coverage is 55.56%. The target was not achieved. |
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
