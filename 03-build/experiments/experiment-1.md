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

Total confirmed eligible participants: 3.

Exact invitation timestamps remain unavailable.

Based on the reported sequence of recruitment and
documentation, the invitations were sent after the
experiment freeze and before the recruitment
documentation commit on 4 December 2026.

This is a timeline inferred from the reported sequence,
not independently verified message timestamps.

The experiment design, thresholds and observation
deadline remain unchanged.
### 4 December 2026 — Launch

- Experiment 1 was frozen before recruitment in commit `399e4f2379abf0f42afeec93fd3c6a2b70b904bc`, at 02:10:31 Asia/Tbilisi time.
- All three teammates subsequently confirmed sending their assigned recruitment messages.
- The experiment was launched on 4 December 2026.
- Exact invitation and launch timestamps remain unverified.

| Participant | Sender | Invitation sent | Eligibility |
|---|---|---|---|
| Exp1-01 | AG | Yes | Pending final confirmation |
| Exp1-02 | GP | Yes | Pending final confirmation |
| Exp1-03 | NJ | Yes | Pending final confirmation |

**Launch observations:**

- Recruitment messages sent: 3.
- Confirmed eligible participants: 3.
- Production links sent: 3.
- Confirmed message deliveries: unknown.
- Confirmed website openings: unknown.
- Distinct eligible reporting-form participants: pending measurement.
- Successful genuine reports: pending measurement.

Recruitment evidence and the invitation wording are documented in Section 8 of `03-build/analytics/break-readout.md`.

The frozen experiment design, thresholds and decision rules remain unchanged.

No experiment outcome is claimed at launch.

### 5 December 2026 — Observation and final measurement

Pending actual observations.

The experiment ends on 5 December 2026 at 23:59:59 Asia/Tbilisi time.

## Result

To be completed after the experiment ends.

**The metric:** Pending.

**Number of eligible invited participants:** Pending.

**Which threshold it met:** Pending.

**Secondary North Star observation:** Pending.

**Limitations and deviations:** Pending.

**What we did, per the decision rule:** Pending.

**DECISIONS.md reference:** Pending.
