# Experiment 1

**Team:** GAN
**Product:** KIU Laundry
**Owner:** GP
**Supporting teammates:** AG / NJ
**Status:** Designed; awaiting launch.

The commit that creates this document is the experiment freeze. After the freeze, only the run log and result sections may change.

## The observed drop

**The drop this is about:** Between production links being sent and the first recorded reporting-form action: 3 to 0.

Evidence: `03-build/analytics/break-readout.md`.

The exact cause of this gap is unknown. Message delivery, website openings, participant understanding and the presence of genuine equipment problems remain incompletely verified.

## Baseline, measured before any change

Three production links were sent to previously recruited participants on 3 December 2026 at approximately 23:57 Asia/Tbilisi time.

The delayed recruitment observation window was:

- Start: 3 December 2026, 23:55:00.
- End: 4 December 2026, 01:45:57.
- Timezone: Asia/Tbilisi (UTC+4).

Observed baseline:

| Measurement | Count |
|---|---:|
| Participants contacted | 3 |
| Production links sent | 3 |
| Confirmed deliveries | Unknown |
| Confirmed website openings | Unknown |
| Distinct non-internal reporting-form participants | 0 |
| Distinct non-internal successful reports | 0 |

PostHog reporting-form event:
`student_opened_problem_form`.

Aggregation:
`uniqExact(properties.participant_id)`.

Internal-user filtering was enabled.

Successful report counts were reconciled against Supabase.

Evidence:
- `03-build/analytics/break-readout.md`
- `03-build/sprints/sprint-2.md`
- https://eu.posthog.com/project/371831/insights/ixBBURXm

The baseline rests on three invitations and approximately one hour and 49 minutes of observation after contact.

The baseline is small and has a shorter observation period than the proposed experiment. The experiment is therefore an exploratory activation test, not a controlled demonstration that message wording causes improved adoption.

## The bet

| Part | Ours |
|---|---|
| Hypothesis | A recruitment message containing a specific request to open the reporting form by a stated deadline will encourage more eligible students to reach the first reporting-form action. |
| Change | Replace the previous general invitation with one more actionable private message asking the recipient to open the reporting form by 5 December. No application feature is changed as part of the experiment. |
| Metric | Number of distinct eligible participants from the new recruitment cohort generating `student_opened_problem_form` during the experiment after receiving their invitation. |
| Success threshold | At least 2 of the 3 eligible invited participants generate the reporting-form event. |
| Failure threshold | 0 of the 3 eligible invited participants generate the reporting-form event, with sufficient evidence to establish the count. |
| Minimum cases | 3 eligible independent participants, with invitations sent on 4 December and sufficient observation time before the cutoff. |
| Decision rule | On success, retain the more actionable invitation for a larger recruitment round. On failure, stop treating message wording as the next priority and investigate delivery, relevance and access barriers. If only 1 participant activates, fewer than 3 eligible participants are recruited, or missing attribution or instrumentation prevents a reliable decision, record the result as inconclusive and gather more evidence. |

## Recruitment and measurement

Recruit three additional independent participants, one per teammate.

Eligibility requirements:

- KIU dormitory resident.
- Uses the shared campus laundry facilities.
- Not enrolled in PDFSE.
- Not a member of Team GAN.
- Not previously recruited into the original field-week cohort.

Participation is voluntary.

The recruitment message will be sent privately and will contain a specific request to open the reporting form by the experiment deadline.

Recipients will be informed that reporting activity is recorded for the university project.

Participants should only submit a report if they have experienced a genuine equipment problem.

Opening the form without submitting a report is acceptable and is sufficient for the experiment's primary metric.

### Measurement method

Use the private PostHog Trends insight:

https://eu.posthog.com/project/371831/insights/ixBBURXm

Temporarily configure:

- Event: student_opened_problem_form
- Aggregation: uniqExact(properties.participant_id)
- Internal-user filter: enabled
- Date range: fixed experiment observation window
- Breakdown: participant_id when checking cohort attribution

Count each eligible experiment participant at most once, regardless of repeated form openings.

Only events occurring after that participant's invitation was sent count toward the experiment.

Where necessary, confirm participant-to-account attribution privately and voluntarily. Participant UUIDs and usernames must not be published in the repository.

Activity from the original recruitment cohort, internal test accounts and unrelated users must not be attributed to the new experiment cohort.

If the filtered aggregate count is zero and instrumentation remains operational, the experiment cohort also has zero recorded form-opening events.

If positive events cannot be reliably attributed to the experiment cohort, record the result as inconclusive rather than assume those events belong to recruited participants.

### Secondary observation

Track genuine successful equipment-problem reports using:

- Event: student_submitted_problem_report
- Aggregation: uniqExact(properties.report_id)
- Internal-user filter: enabled
- Matching Supabase records

Successful reports remain our North Star metric but are not required for Experiment 1 success.

The original North Star metric and frozen Sprint 2 prediction remain unchanged.

## Schedule and responsibilities

**Who runs it:** GP

**Supporting teammates:** AG / NJ

**Starts:** 4 December 2026, when the first experiment invitation is sent after the freeze.

**Ends:** 5 December 2026, 23:59:59 Asia/Tbilisi time.

All three invitations must be sent on 4 December so that each participant has at least approximately 24 hours of observation opportunity.

The exact launch timestamp and actual invitation times will be recorded in the run log.

| Responsibility | Owner |
|---|---|
| Freeze the experiment | GP |
| Recruit one eligible participant | GP |
| Recruit one eligible participant | NJ |
| Recruit one eligible participant | AG |
| Monitor PostHog and reconcile reports | AG / NJ |
| Maintain the experiment run log | GP |
| Evaluate the frozen thresholds | GP / AG / NJ |

## What we will not change while it runs

- Production application URL.
- Reporting interface and reporting journey.
- Username-based access flow.
- Equipment options and problem categories.
- Analytics event definitions.
- North Star metric.
- Internal-user exclusion rules, except necessary corrections that must be documented.
- Private direct-message recruitment channel.
- Experiment thresholds and decision rules.

No additional experimental prompts or incentives will be introduced during the observation window.

Necessary security or reliability fixes must not be delayed for the experiment. If such a change occurs, it will be documented as a deviation and considered when interpreting the results.

Follow-up conversations with the original field-week participants will be recorded separately.

## Run log

Actual observations only. Add one entry for each day of the experiment.

### 4 December 2026 — Launch

- Experiment 1 was frozen before recruitment in commit `399e4f2379abf0f42afeec93fd3c6a2b70b904bc`, at 02:10:31 Asia/Tbilisi time.
- All three teammates subsequently confirmed sending their assigned recruitment messages.
- The experiment was launched on 4 December 2026.
- Exact invitation and launch timestamps remain unverified.

| Participant | Sender | Invitation sent | Eligibility | Exact invitation time |
|---|---|---|---|---|
| Exp1-01 | AG | Yes | Confirmed | Unknown |
| Exp1-02 | GP | Yes | Confirmed | Unknown |
| Exp1-03 | NJ | Yes | Confirmed | Unknown |

All three teammates confirmed that their assigned
participants meet the frozen eligibility requirements:

- KIU dormitory resident.
- Uses shared campus laundry facilities.
- Not enrolled in PDFSE.
- Not a member of Team GAN.
- Not part of the original field-week recruitment cohort.

Based on the reported recruitment and documentation
sequence, invitations were sent after the experiment
freeze and before the recruitment documentation
commit on 4 December 2026.

This is an inferred timeline, not independently
verified message timestamps.

**Launch observations:**

- Recruitment messages sent: 3.
- Confirmed eligible participants: 3.
- Production links sent: 3.
- Confirmed message deliveries: unknown.
- Confirmed website openings: unknown.
- Distinct eligible reporting-form participants: pending measurement.
- Successful genuine reports: pending measurement.

Recruitment evidence and invitation wording are
documented in Section 8 of
`03-build/analytics/break-readout.md`.

The frozen experiment design, thresholds and
decision rules remain unchanged.

No experiment outcome is claimed at launch.

### 5 December 2026 — Observation window closed

The frozen experiment observation period ended on
5 December 2026 at 23:59:59 Asia/Tbilisi time.

No contemporaneous final measurement was recorded
on that date.

The historical observation window was subsequently
examined on 13 December 2026 during the Lab 9
quality audit.

### 13 December 2026 — Retrospective measurement

**Measured by:** AG / NJ

**Reviewed and documented by:** GP

The original experiment thresholds, observation deadline
and decision rules remain unchanged.

#### PostHog verification

The following measurements were retrieved using the
private PostHog Trends insight:

https://eu.posthog.com/project/371831/insights/ixBBURXm

The experiment query covered 4 December 2026,
02:10 AM, through 5 December 2026, 11:59 PM,
using Asia/Tbilisi time.

The PostHog date selector provided minute-level
precision. The database reconciliation used explicit
timestamp boundaries.

The beginning of this query represents the approximate
experiment freeze time, not a verified invitation time.

| Measurement | Aggregation | Internal filter | Recorded result |
|---|---|---|---:|
| Reporting-form participants during experiment | uniqExact(properties.participant_id) | Enabled | 0 |
| Successful reports during experiment | uniqExact(properties.report_id) | Enabled | 0 |
| Reporting-form participants during experiment | uniqExact(properties.participant_id) | Disabled | 0 |
| Successful reports after experiment, through the 13 December measurement | uniqExact(properties.report_id) | Enabled | 0 |

Historical verification with internal-user filtering
disabled confirmed that both reporting-form opening
events and successful submission events had previously
been captured by PostHog.

However, continuous instrumentation availability
throughout the experiment could not be established.

Temporary insight changes were not saved over
the existing North Star configuration.

#### Supabase reconciliation

NJ retrieved the historical database counts using
a read-only SQL query against public.laundry_reports
and public.participants.

The database windows were:

- Experiment: 4 December 2026, 02:10:31 inclusive,
  through 6 December 2026, 00:00:00 exclusive.
- Post-experiment: 6 December 2026, 00:00:00 inclusive,
  through 13 December 2026, 13:08:00 exclusive.
- Timezone: Asia/Tbilisi (UTC+4).

Reports were counted using distinct database report IDs.

The four previously documented internal test accounts
were classified separately.

| Period | Total saved reports | Known internal reports | Other reports |
|---|---:|---:|---:|
| Experiment 1 | 0 | 0 | 0 |
| Post-experiment | 0 | 0 | 0 |

PostHog and Supabase agree numerically on zero
successful reports in the corresponding measured
periods, subject to their timestamp precision.

This does not establish that the application or
analytics remained operational throughout those periods.

#### Reliability incident

During the database verification on 13 December,
the team discovered that the Supabase project
was paused.

NJ resumed the project and successfully restored
database access at approximately 13:14 Georgian time.

NJ subsequently confirmed that the production
application allowed access to the reporting form.

The exact beginning and duration of the database
downtime remain unknown.

It cannot be established whether the project was
paused during Experiment 1 or whether downtime
prevented any participant from accessing the product.

The incident will be considered in the Lab 9
reliability audit.

#### Recruitment evidence correction

The original run log recorded three sent invitations
and three eligible participants based on earlier
team confirmations.

During the Lab 9 review, the team's recollection
of subsequent recruitment was inconsistent with
those earlier confirmations.

Previous prototype usability participation is
confirmed separately from production recruitment.

The historical invitation messages and delivery
timestamps have not been independently reverified.

Consequently, the earlier recruitment counts must
be treated as unverified historical claims rather
than confirmed participant exposure.

This qualification also applies to the recruitment
claims in the original field-week readout.

The original experiment design is retained for
historical accountability.

#### Subsequent recruitment

On 13 December 2026, following restoration of
Supabase and verification of reporting-form access,
the team sent new private invitations to students.

The invitations included the production URL,
reporting instructions, voluntary participation
information and a request to report only genuine
experienced equipment problems.

The exact number of recipients, individual
eligibility and subsequent reporting outcomes
remain to be verified.

This recruitment is separate from Experiment 1.

No activity occurring after the frozen experiment
deadline will be included in its result.

## Result

**The metric:** Zero recorded non-internal
reporting-form participants during the historical
experiment observation window.

The measured aggregate is zero, but the true
number of eligible participants exposed to a
working reporting journey cannot be established.

**Number of eligible invited participants:**
Three originally reported; actual historical
invitation exposure remains unverified.

**Which threshold it met:** Inconclusive.

Although the recorded activation count is
numerically equal to the frozen failure threshold,
the conditions necessary for a reliable failure
classification have not been established.

The frozen decision rule explicitly requires an
inconclusive outcome when missing attribution
or instrumentation prevents a reliable decision.

**Secondary North Star observation:**

- PostHog: 0 recorded non-internal successful
  reports during the experiment.
- Supabase: 0 saved reports during the experiment.
- Post-experiment measurements through the
  13 December cutoff also returned zero reports.

**Limitations and deviations:**

- Historical recruitment exposure remains unverified.
- Exact invitation timestamps are unavailable.
- Message delivery and website openings are unverified.
- Continuous instrumentation was not established.
- Supabase was found paused on 13 December.
- The beginning and duration of database downtime
  remain unknown.
- Final measurement was retrospective rather than
  recorded at the original experiment deadline.
- The original baseline and experiment observation
  periods differ in duration.
- The small intended sample does not support
  causal conclusions.

**What we did, per the decision rule:**

We retained the inconclusive classification,
restored database availability, verified access
to the production reporting form and began
collecting additional genuine student evidence.

We will separately evaluate the new recruitment
activity without modifying the historical experiment
thresholds or retrospectively attributing new reports
to Experiment 1.

We cannot conclude that invitation wording improved
or reduced student activation.

We also cannot conclude that students do not
need the product.

**DECISIONS.md reference:**

The final Week 9 pivot-or-persevere decision will
be recorded after the formal AI evaluation and
reliability review are completed.

It will reference this experiment, the field-week
readout and the first AI evaluation results.

**Evidence:**

- `03-build/analytics/break-readout.md`
- `03-build/analytics/event-schema.md`
- `03-build/sprints/sprint-2.md`
- Private PostHog measurements retrieved by AG
  on 13 December 2026.
- Read-only Supabase reconciliation performed by NJ
  on 13 December 2026.
- Supabase project restoration confirmation.
- Production reporting-form access verification.

No participant identifiers or private recruitment
messages are published in this result.
