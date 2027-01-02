# Experiment 2 — Verified Recruitment

**Team:** GAN
**Product:** KIU Laundry
**Owner:** GP
**Supporting teammates:** NJ / AG
**Design date:** 1 January 2027
**Status:** Designed; awaiting launch.

The commit creating this document is the experiment
freeze. After the freeze, only the run log and result
sections may change.

## 1. Background

Experiment 1 recorded zero reporting-form participants
and zero successful reports within its observation
window.

However, the result was inconclusive because invitation
delivery, participant exposure and continuous system
availability could not be established.

Following the lecturer's feedback, the team investigated
historical analytics discrepancies and verified the
production reporting journey on 1 January 2027.

The current 28-day analytics reliability measurement
returned 100% coverage (4/4) against the 95% target.
Recurring Supabase pauses remain an operational risk.

Experiment 2 repeats the recruitment approach with
stronger delivery, attribution and availability evidence.

### Supporting evidence

- [Experiment 1](experiment-1.md)
- [Field-week readout](../analytics/break-readout.md)
- [Reliability SLO](../reliability/slo-sheet.md)
- [Production verification](../analytics/event-schema.md)
- [Decision 29](../../DECISIONS.md)

## 2. Hypothesis

A specific, actionable invitation with a clear deadline
will encourage eligible KIU dormitory students to open
the production reporting form.

We expect at least two of three eligible participants
with verified invitation delivery to open the form
during the experiment window.

This is an exploratory activation experiment,
not a controlled causal comparison.

## 3. Experimental design

| Parameter | Definition |
|---|---|
| Intervention | Specific private recruitment message |
| Sample size | 3 eligible independent students |
| Recruitment channel | Private direct message |
| Primary metric | Distinct eligible participants opening the reporting form |
| Secondary metric | Distinct genuine successful equipment-problem reports |
| Success threshold | At least 2 of 3 participants activate |
| Failure threshold | 0 of 3 participants activate, with sufficient supporting evidence |
| Inconclusive threshold | 1 of 3 participants activate, or insufficient evidence |
| Invitation date | 2 January 2027 |
| Deadline | 3 January 2027, 23:59:59 |
| Timezone | Asia/Tbilisi (UTC+4) |

The original Experiment 1 result and thresholds
remain unchanged.

## 4. Participant eligibility

Each team member recruits one eligible participant.

Participants must:

- Be KIU dormitory residents.
- Use the shared campus laundry facilities.
- Not be enrolled in PDFSE.
- Not be members of Team GAN.
- Not have participated in previous production
  recruitment rounds.
- Participate voluntarily.

Participant codes:

| Participant code | Recruiter |
|---|---|
| Exp2-01 | AG |
| Exp2-02 | GP |
| Exp2-03 | NJ |

Personal names, usernames, participant UUIDs and
private conversation screenshots must not be published
in the repository.

## 5. Frozen recruitment message

All three participants receive the same message.
Only the greeting may be personalized.

### Georgian invitation

გამარჯობა! უნივერსიტეტის პროექტისთვის ვიკვლევთ
KIU-ის საერთო სამრეცხაოში სარეცხი და საშრობი
მანქანების პრობლემებს.

შეგიძლია 3 იანვრის ჩათვლით გახსნა ჩვენი ვებგვერდი,
შეიყვანო შენ მიერ არჩეული პირადი username და
გადახვიდე Report a Problem ფორმაზე?

https://laundrykiu.vercel.app

თუ რეალურად შეგხვედრია სარეცხი ან საშრობი მანქანის
პრობლემა, შეგიძლია გაგზავნო რეპორტი. წინააღმდეგ
შემთხვევაში მხოლოდ ფორმის გახსნაც საკმარისია.

მონაწილეობა ნებაყოფლობითია. აქტივობა აღირიცხება
უნივერსიტეტის კვლევითი პროექტისთვის. რეპორტის
გაგზავნა არ ნიშნავს, რომ მოწყობილობა აუცილებლად
შემოწმდება ან შეკეთდება.

გთხოვ, დამიდასტურო შეტყობინების მიღება. მადლობა!

## 6. Recruitment evidence

For each invitation, the recruiter will privately
record:

- Participant eligibility.
- Exact invitation timestamp.
- Delivery or receipt confirmation.
- Receipt confirmation timestamp, where available.
- Reported access difficulties, if any.
- Voluntary account attribution for measurement.

A sent message alone is not sufficient evidence
of participant exposure.

All invitations should be sent and receipt confirmed
on 2 January to allow approximately 24 hours or
more for participation before the deadline.

Private supporting evidence will be retained securely.
Only pseudonymous participant codes and relevant
observations will appear in public documentation.

## 7. Production availability

NJ will verify:

- Supabase production project is active.
- Database access is operational.
- Vercel production deployment is Ready.
- The production website and reporting form are accessible.

Availability will be checked before recruitment,
during both observation days and at the experiment
deadline.

AG will inspect PostHog for analytics activity
and investigate any observed delivery problems.

Manual availability checks establish availability
at the checked times, not continuous uptime.

Any outage, analytics failure or corrective action
will be documented in the run log.

## 8. Measurement method

### Primary metric

PostHog event:

student_opened_problem_form

Aggregation:

uniqExact(properties.participant_id)

Internal-user filter: ON.

Count each eligible Experiment 2 participant
at most once.

Only activity occurring after the participant's
invitation and within the experiment window counts.

Positive events must be attributed to the correct
participant privately and voluntarily.

Internal accounts, previous recruitment participants
and unrelated users must not be counted.

### Secondary metric

PostHog event:

student_submitted_problem_report

Aggregation:

uniqExact(properties.report_id)

Internal-user filter: ON.

NJ and AG will reconcile relevant successful
reports against saved Supabase records.

Only genuine equipment-problem reports from
eligible Experiment 2 participants count.

Participants are not required to submit a report
to satisfy the primary activation metric.

## 9. Decision rules

### Success

At least two of three eligible participants open
the reporting form, with verified recruitment
delivery and reliable event attribution.

Retain the actionable recruitment approach
for a future recruitment round.

### Failure

Zero of three eligible participants open the
reporting form, provided invitation exposure,
measurement reliability and relevant access
conditions are sufficiently verified.

Investigate participant relevance, motivation
and access barriers before prioritizing further
message changes.

### Inconclusive

Record an inconclusive result if:

- Only one participant activates.
- Fewer than three eligible participants are recruited.
- Invitation exposure cannot be adequately verified.
- Participant activity cannot be reliably attributed.
- Availability or instrumentation problems prevent
  a reliable interpretation of the result.

Do not interpret inconclusive evidence as proof
that students do not need the product.

## 10. Responsibilities

| Responsibility | Owner |
|---|---|
| Freeze experimental design | GP |
| Recruit Exp2-01 | AG |
| Recruit Exp2-02 | GP |
| Recruit Exp2-03 | NJ |
| Production and database availability | NJ |
| PostHog monitoring | AG |
| Report reconciliation | NJ / AG |
| Maintain experiment run log | GP |
| Evaluate final results | GP / AG / NJ |

## 11. Schedule

| Date | Activity |
|---|---|
| 1 January 2027 | Design and freeze |
| 2 January 2027 | Availability check and verified recruitment |
| 2–3 January 2027 | Observation and monitoring |
| 3 January 2027, 23:59:59 | Observation window closes |
| 4 January 2027 | Final reconciliation and documentation |

All times use Asia/Tbilisi.

The actual launch time will be recorded when
the first invitation is sent after the freeze.

## 12. What remains unchanged

During the experiment, retain:

- Production application URL.
- Reporting interface and access flow.
- Equipment options and problem categories.
- Analytics event definitions.
- North Star metric.
- Recruitment message and channel.
- Success thresholds and decision rules.

Do not introduce additional experimental prompts,
incentives or artificial student reports.

Necessary security or reliability corrections
must be documented as deviations.


## 13. Run log

**Launch date:** 2 January 2027
**Launch time:** 08:00
**Timezone:** Asia/Tbilisi (UTC+4)
**Observation status:** In progress.

### Recruitment record

| Participant | Eligible | Invitation sent at | Receipt confirmed | Confirmation time |
|---|---|---|---|---|
| Exp2-01 | Yes | 2 Jan, 08:00 | Yes | 08:25 |
| Exp2-02 | Yes | 2 Jan, approx. 08:10 | Yes | 08:17 |
| Exp2-03 | Yes | 2 Jan, 08:10 | Yes | 08:25 |

All three participants confirmed receipt of their
invitations. Eligibility and participant attribution
were confirmed by the team.

### Availability record

| Timestamp | Check | Result | Owner |
|---|---|---|---|
| 1 Jan, 23:31–23:32 | Supabase, Vercel and reporting form | Passed; 13 saved reports | NJ |
| 2 Jan, before 08:00 | Pre-recruitment availability check | Passed, as confirmed by the team; exact time not recorded | NJ |
| 2 Jan, 08:33:51 | Supabase database | Operational; 16 saved reports | NJ |
| 2 Jan, approx. 08:34–08:35 | PostHog events | 3 form openings and 3 submissions observed | AG |

### Daily observations

#### 2 January 2027 — Morning

All three recruited participants confirmed invitation
receipt and opened the production reporting form.

PostHog recorded three form-opening events and three
successful report-submission events, associated with
the same three distinct persons.

The internal-user filter was enabled.

Supabase contained 16 reports, compared with 13
during the previous evening's availability check.

| Participant | Form opened | Report submitted at |
|---|---|---|
| Exp2-01 | Yes | 08:28:18 |
| Exp2-02 | Yes | 08:30:37 |
| Exp2-03 | Yes | 08:31:46 |

The team confirmed participant attribution, genuine
report content and matching report IDs across PostHog
and Supabase.

Exact form-opening timestamps and information about
individual access difficulties were not recorded here.

The primary success threshold was reached on the
morning of 2 January, earlier than expected.

The original observation deadline remains unchanged
to preserve the frozen experimental design.

#### 3 January 2027

Pending further observation.

## 14. Result

**Status:** Preliminary; observation window remains open.

| Measurement | Preliminary result |
|---|---|
| Eligible participants recruited | 3 |
| Invitations sent | 3 |
| Confirmed invitation receipts | 3/3 (100%) |
| Distinct eligible activated participants | 3/3 (100%) |
| Genuine successful reports | 3 |
| Experiment verdict | Success threshold reached; final verification pending |

**Decision:** Pending final reconciliation.

**Limitations:** Small sample size, no control group,
and manual availability checks rather than continuous
uptime monitoring. The findings do not establish
causality or wider student adoption.

**Evidence:** Private invitation confirmations,
Supabase SQL results, PostHog activity records and
team-confirmed participant and report reconciliation.

Final measurement and documentation will be completed
on 4 January 2027 after the original observation
window closes.
