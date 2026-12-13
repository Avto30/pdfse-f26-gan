# Field-week readout

**Team:** GAN
**Product:** KIU Laundry
**Owner:** AG
**Supporting teammate:** NJ
**Review date:** 4 December 2026
**Our state:** B — Live product, but no recorded qualifying independent usage.

## 1. Is it real?

Our North Star metric is successfully submitted laundry equipment-problem reports per week per user.

North Star event: `student_submitted_problem_report`.

Two fixed observation windows were inspected using the Asia/Tbilisi timezone (UTC+4).

| Window | Start | End |
|---|---|---|
| Extended field-week observation | 30 November 2026, 00:00:00 | 4 December 2026, 01:45:57 |
| Delayed recruitment observation | 3 December 2026, 23:55:00 | 4 December 2026, 01:45:57 |

The extended window begins on the originally planned field-week start date. The delayed window begins shortly before the actual recruitment messages were sent at approximately 23:57 on 3 December.

The original Lab 8 cutoff has not been independently verified. Neither window should be presented as confirmation that the original field-week schedule was satisfied.

### Reconciliation

| Source | Extended window | Delayed window | How counted |
|---|---:|---:|---|
| PostHog | 0 | 0 | Distinct report_id, internal filter enabled |
| Supabase | 0 | 0 | Distinct saved report IDs, four known internal accounts excluded |

**Match:** Yes, for both measured observation windows.

The database contained one saved report in both overlapping windows. That report belonged to a known internal account and was excluded from adoption analysis.

The four documented internal-account exclusions were checked against the Supabase participants table and PostHog configuration.

PostHog also applies its Internal / Test users cohort exclusion. No saved report outside the four known internal accounts was found in either database window.

### PostHog configuration

- Event: student_submitted_problem_report
- Aggregation: uniqExact(properties.report_id)
- Internal-user filter: enabled
- Timezone: Asia/Tbilisi
- Week begins: Monday
- Date range: fixed observation windows specified above

Evidence:
https://eu.posthog.com/project/371831/insights/ixBBURXm

The saved insight was temporarily adjusted for the review. Its original dashboard configuration was not intentionally changed.

### Supabase reconciliation query

```sql
WITH observation_windows AS (
    SELECT
        'Broader field-week period' AS period,
        '2026-11-30 00:00:00+04'::timestamptz AS start_time,
        '2026-12-04 01:45:57+04'::timestamptz AS end_time
    UNION ALL
    SELECT
        'Delayed recruitment period',
        '2026-12-03 23:55:00+04'::timestamptz,
        '2026-12-04 01:45:57+04'::timestamptz
)
SELECT
    w.period,
    COUNT(DISTINCT r.id) AS total_reports,
    COUNT(DISTINCT r.id) FILTER (
        WHERE p.username IN (
            'teststudent01',
            'teststudent02',
            'hw2_test_nj',
            'hw2_test_ag'
        )
    ) AS internal_reports,
    COUNT(DISTINCT r.id) FILTER (
        WHERE p.username NOT IN (
            'teststudent01',
            'teststudent02',
            'hw2_test_nj',
            'hw2_test_ag'
        )
    ) AS non_internal_reports
FROM observation_windows w
LEFT JOIN public.laundry_reports r
    ON r.created_at >= w.start_time
    AND r.created_at < w.end_time
LEFT JOIN public.participants p
    ON p.id = r.user_id
GROUP BY w.period
ORDER BY w.period;
```

Actual query results:

| Period | Total reports | Internal reports | Non-internal reports |
|---|---:|---:|---:|
| Broader field-week period | 1 | 1 | 0 |
| Delayed recruitment period | 1 | 1 | 0 |

This reconciliation establishes agreement for the filtered report counts. It does not establish genuine adoption or guarantee that every future analytics event will be captured.

## 2. Prediction against reality

Our prediction, frozen on 29 November 2026 and copied from `03-build/sprints/sprint-2.md`:

*By Lab 8:* At least two distinct successful equipment-problem reports from eligible independent participants and at least three independent participants generating student_opened_problem_form.

*We are wrong if:* None of the recruited independent participants successfully submits a genuine equipment-problem report by Lab 8.

If either target is missed, the full prediction will be considered unmet.

| What we predicted | Predicted | Extended window | Delayed window |
|---|---:|---:|---:|
| Distinct successful independent reports | At least 2 | 0 | 0 |
| Distinct independent participants opening the reporting form | At least 3 | 0 | 0 |

**Did "we are wrong if" fire?**

Yes, within the measured observation windows. Neither target was achieved.

The original field-week schedule was missed, and recruitment occurred later than planned. The exact result at the official Lab 8 cutoff cannot be established independently.

The original prediction and thresholds remain unchanged.

## 3. Where people stop

Because the product is in State B, we use recruitment evidence rather than interpreting an empty event funnel as meaningful conversion data.

| Journey step | Count |
|---|---:|
| People contacted | 3 |
| Production links sent | 3 |
| Confirmed message deliveries | Unknown |
| Confirmed website openings | Unknown |
| Participants generating student_opened_problem_form | 0 |
| Participants completing a genuine successful report | 0 |

Reporting-form activity was measured using:

- Event: student_opened_problem_form
- Aggregation: uniqExact(properties.participant_id)
- Internal-user filter: enabled
- Breakdown: none
- Observation windows: identical to Section 1

Both windows returned zero matching participants.

**Widest observable gap:** Between production links being sent and the first recorded reporting-form action: 3 to 0.

The precise point at which participants stopped cannot be established because message delivery and website-opening status remain unverified.

## 4. Who is standing at the drop

**The actor:** Recruited students from the existing discovery interviews who were invited to use the production application voluntarily when experiencing a genuine laundry equipment problem.

| Participant | What was sent | What they did | What remains unverified | Sender |
|---|---|---|---|---|
| Log-02 | Production link by private message | Unknown | Delivery, website opening and individual activity | GP |
| Log-05 | Production link by private message | Unknown | Delivery, website opening and individual activity | NJ |
| Log-06 | Production link by private message | Unknown | Delivery, website opening and individual activity | AG |

All three teammates confirmed sending their assigned production links on 3 December 2026.

Log-02 and Log-05 previously participated in prototype usability testing. Their prior exposure must be considered when interpreting later behavior.

Individual field-week eligibility has not been fully reverified.

**One timing or count that sizes the drop:** Three invitations were sent at approximately 23:57 on 3 December. By the observation cutoff of 01:45:57 on 4 December, approximately one hour and 49 minutes later, zero non-internal participants had generated the reporting-form event.

This short observation period limits our conclusions.

## 5. What the data refuses to say

| Question | Who we ask | Asked by, and by when |
|---|---|---|
| Did you receive and open the production link? If not, what prevented you? | Log-02 | GP, proposed by 5 December |
| Did you understand when and why you could use the reporting feature? | Log-05 | NJ, proposed by 5 December |
| Have you experienced a genuine laundry equipment problem since receiving the invitation? | Log-06 | AG, proposed by 5 December |

These are planned follow-up questions, not completed interviews.

Any actual conversations will be documented in `01-discovery/interview-logs/`, continuing the existing numbering.

Additional limitations:

- Automatic pageview tracking is disabled.
- Missing reporting events do not prove that nobody visited the website.
- Participants may not have experienced a laundry problem during the short observation window.
- The recruitment schedule was missed.
- Individual eligibility and website-opening status remain incompletely verified.
- Additional internal accounts have not been definitively ruled out.
- The revised prototype has not undergone another independent usability evaluation.

### Follow-up review and remaining uncertainty

Three possible explanations for the observed
recruitment-to-activation gap were identified:

- Competing university priorities and limited urgency.
- Uncertainty about whether reports reach maintenance staff.
- No recent equipment problem requiring a report.

These explanations are hypotheses, not confirmed
participant findings.

No verified follow-up responses were available at the
time of this review.

The absence of recorded reporting activity does not
establish which explanation is correct.

The team retains these questions for subsequent
participant research without changing the original
field-week findings, frozen prediction or Experiment 1
decision rules.

## 6. Claims

**Direction — two supported claims:**

1. PostHog and Supabase agree on zero non-internal successful reports within both measured observation windows.
2. Three production links were sent, but zero non-internal participants generated the reporting-form event during the delayed observation window.

**Not yet:**

We cannot conclude that students do not need the product, that the reporting interface caused the observed gap, or that the revised prototype is ineffective.

We must first ask the recruited participants about delivery, website access, their understanding of the product and whether they encountered genuine laundry problems.

## 7. What changes

**Comes off the plan:**

Defer additional reporting-interface feature development as the next iteration priority. With zero recorded non-internal reporting-form participants, we lack evidence identifying a specific interface problem during actual field usage.

**Goes on:**

Prioritize a small recruitment experiment testing a more specific and actionable invitation, alongside follow-up questions to understand the gap between link sending and first recorded reporting-form activity.

The proposed experiment will be defined and frozen in `03-build/experiments/experiment-1.md` before launch.

No participant will be asked to invent an equipment problem or submit an artificial report.

The roadmap change will be recorded separately in `DECISIONS.md` after team agreement.

## 8. Who is next

**Our original field table as a funnel:**

- Asked: 3
- Links sent: 3
- Delivery confirmed: unknown
- Website opened: unknown
- First recorded reporting-form action: 0
- North Star reached: 0

### Experiment 1 recruitment

Following the freeze of Experiment 1 on 4 December 2026, the team sent new recruitment messages to three additional prospective participants.

| Next person (code and role) | Channel and evidence | Sent by | Sent? |
|---|---|---|---|
| Exp1-01 — dormitory student | Private direct message; previously used recruitment channel | AG | Yes — 4 December 2026 |
| Exp1-02 — dormitory student | Private direct message; previously used recruitment channel | GP | Yes — 4 December 2026 |
| Exp1-03 — dormitory student | Private direct message; previously used recruitment channel | NJ | Yes — 4 December 2026 |

Private direct messaging was retained as the recruitment channel to keep the experiment focused on changing the invitation wording.

### Exact recruitment message

> Hey! Our team is testing a laundry equipment-problem reporting website for a university project. We previously sent the link to three students, but no reporting-form activity was recorded during our observation period.
>
> Could you open the website and access the reporting form by the end of December 5?
>
> https://laundrykiu.vercel.app
>
> We record pseudonymous usage events for our university project. Participation is voluntary. You don't need to submit a report unless you have experienced a genuine laundry equipment problem. Reports do not guarantee maintenance or repair.

### Recruitment status

| Measurement | Count |
|---|---:|
| Target additional eligible participants | 3 |
| Recruitment messages sent | 3 |
| Production links sent | 3 |
| Confirmed deliveries | Unknown |
| Confirmed website openings | Unknown |
| Reporting-form participants | Pending measurement |
| Successful genuine reports | Pending measurement |

All three teammates confirmed sending their assigned messages.

Exact sending times, individual eligibility confirmation, message delivery and subsequent participant activity remain subject to verification.

**Target before Lab 9:** Three additional eligible independent students holding a working production link.

The sending target of three invitations has been reached. Delivery, eligibility and activation must still be verified.

The original field-week cohort remains separate from the Experiment 1 cohort.

Experiment design, measurement method and frozen decision rules are documented in `03-build/experiments/experiment-1.md`.

No artificial equipment-problem reports will be requested or counted as genuine adoption.


**Current conclusion:** State B.

The product is live and technically operational, but genuine independent adoption has not yet been demonstrated.

The next priority is to understand the recruitment-to-activation gap using honest field evidence and a frozen experiment.

## 9. Milestone 2 adoption and dashboard verification

**Date:** 13 December 2026
**Responsible:** AG

### Subsequent student adoption

Following the new recruitment activity on 13 December,
two successful equipment-problem reports were recorded.

The team confirmed that both submissions came from
genuine KIU students outside the project team.

| Measurement | Result |
|---|---:|
| Successful non-internal reports | 2 |
| Distinct reporting participants | 2 |
| Matching aggregate Supabase report count | 2 |
| Known internal test reports included | 0 |

The reports were recorded separately from the frozen
Experiment 1 observation period.

The original experiment remains inconclusive.
These subsequent reports do not retrospectively
change its outcome.

### Public dashboard verification

The public dashboard was opened successfully in a
fresh Chrome Incognito window without authentication.

All three saved insights were inspected.

| Insight | Internal-user filter | Result |
|---|---|---|
| North Star - Weekly Successful Reports | ON | PASS |
| Journey Funnel - Report Submission | ON | PASS |
| Weekly Retention - Returning Reporters | ON | PASS |

The public dashboard displays aggregate data without
exposing private participant identifiers.

### Current dashboard measurements

Observation date: 13 December 2026.

- Weekly successful reports: 2.
- Reporting funnel: 3 / 3 / 3 / 3 / 2 unique users.
- Overall funnel conversion: 66.67%.
- Current weekly retention cohort: 2 users.
- Subsequent weekly retention: not yet established.

The funnel uses sequential steps and a 14-day
conversion window.

The weekly North Star insight counts distinct
report IDs using uniqExact(properties.report_id).

The retention insight measures repeated successful
report submissions over four weeks.

Today's controlled internal shipping-gate report
was excluded from the adoption measurements.

### Updated adoption conclusion

Initial independent student adoption has now been
demonstrated based on team confirmation and matching
aggregate production analytics and database counts.

The sample remains too small to establish sustained
adoption, retention or the effectiveness of the
recruitment message.

The Week 9 roadmap pivot remains unchanged.
Reliability, verified recruitment and participant
research remain the next priorities.

### Evidence

- [Public North Star dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)
- [Event schema and shipping gate](event-schema.md)
- [Experiment 1](../experiments/experiment-1.md)
- PostHog insight configuration screenshots.
- Read-only Supabase verification.
- Team confirmation of independent student activity.

Private student and report identifiers are omitted.


## 10. Historical recruitment evidence qualification

During the final quality audit on 13 December 2026,
the earlier recruitment claims were reviewed.

The historical invitation counts remain unverified
because the original messages and delivery evidence
were not independently reverified.

See the recruitment evidence correction in
[Experiment 1](../experiments/experiment-1.md).

This qualification does not change the frozen
experiment outcome or the separately documented
student submissions on 13 December.
