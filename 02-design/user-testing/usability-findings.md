# Usability Findings

**Project:** KIU Laundry

**Prototype:** https://kiulaundryproblemreportingprototype.lovable.app

**Test plan:** [test-plan.md](test-plan.md)

## Objective

Evaluate whether KIU dormitory residents can independently submit a specific laundry equipment-problem report using the clickable prototype.

## Frozen Task

"You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

## Success Criteria

Within 90 seconds, without assistance, the participant:

1. Finds and opens the reporting interface.
2. Selects dryer D2.
3. Selects "Clothes remained wet" or an equivalent option.
4. Submits the report and reaches the confirmation screen.

## Decision Rule

- At least four of five successful sessions: proceed to investigate voluntary reporting.
- Two or more failed sessions: investigate the failures and revise the reporting interaction before developing additional features.

## Session Summary

| Participant | Runner | Logger | Status | Result |
|---|---|---|---|---|
| Log-02 | GP | NJ | Done | FAIL |
| Log-05 | NJ | AG | Done | FAIL |
| Log-06 | AG | GP | Done | FAIL |
| New-01 | NJ | GP | Done | Pass |
| New-02 | AG | NJ | Pending | — |

## Individual Session Findings

### Session 1 · Log-02 · KIU dormitory resident

**Date:** 3 December 2026  
**Runner:** GP  
**Logger:** NJ

**Task read:** "You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

| Time | What they did | What they said | Note |
|---|---|---|---|
| 0:00 | Task read | — | Timer started |
| Not recorded | Signed in successfully | — | No assistance requested |
| Not recorded | Selected Building F | — | Valid building selection |
| Not recorded | Selected Washer W5 instead of Dryer D2 | — | Incorrect machine |
| Not recorded | Selected "Did not drain/spin correctly" | — | Incorrect problem |
| Approximately 1:00 | Successfully submitted the report | — | Submission completed |

**Time to first tap:** Not recorded.

**Time to completion:** Approximately 60 seconds.

**Assistance requested:** None.

**Result vs rule:** FAIL — the participant completed the reporting process within 90 seconds without requesting assistance but selected the wrong equipment and problem.

**Surprise:** The participant successfully navigated the reporting process but submitted a report for a washing machine instead of the dryer specified in the scenario.

**Post-task observation:** The participant appeared to make selections quickly. The exact response to the final question was not recorded.

**Additional note:** The participant started another attempt after completing the first one. Only the original attempt counts toward the formal usability evaluation.

### Session 2 · Log-05 · KIU dormitory resident

**Date:** 3 December 2026  
**Runner:** NJ  
**Logger:** AG

**Task read:** "You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

| Time | What they did | What they said | Note |
|---|---|---|---|
| 0:00 | Task read | — | Timer started |
| Immediately | Started interacting with the interface | — | No initial hesitation observed |
| Not recorded | Asked what to enter in the username field | Asked what to write | Runner told the participant to enter whatever the interface indicated |
| Not recorded | Signed in successfully | — | Continued after clarification |
| Not recorded | Selected Building F | — | Valid building selection |
| Not recorded | Selected Dryer D2 | — | Correct machine |
| Not recorded | Selected "Clothes remained wet" | — | Correct problem |
| Approximately 0:40 | Successfully submitted the report | — | Confirmation screen reached |

**Time to first tap:** Immediate; exact timing was not recorded.

**Time to completion:** Approximately 40 seconds.

**Assistance requested:** Yes, during username entry. The runner provided clarification.

**Result vs rule:** FAIL — the participant correctly completed the reporting action within 90 seconds but received clarification during login. Therefore, the strict unassisted completion criterion was not satisfied.

**Surprise:** The participant encountered uncertainty during username entry but subsequently completed the reporting interaction correctly.

**Answer to "What were you expecting to happen?":** The participant expected a confirmation indicating that the report had been submitted successfully. This is a paraphrase of the participant's response.

**Additional note:** The observed difficulty concerned the login step rather than machine or problem selection. The session involved interviewer intervention, which must be considered when interpreting the result.

### Session 3 · Extra-01 · Laundry user

**Date:** 3 December 2026  
**Runner:** NJ  
**Logger:** GP

**Task read:** "You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

| Time | What they did | What they said | Note |
|---|---|---|---|
| 0:00 | Task read | — | Session started |
| Immediately | Started interacting with the interface | — | Exact timing not recorded |
| Not recorded | Asked what to enter in the username field | Asked what to enter | No assistance provided |
| Not recorded | Entered a username independently | — | Continued without guidance |
| Not recorded | Selected Building F | — | Valid building selection |
| Not recorded | Selected Dryer D6 | — | Incorrect dryer; scenario specified D2 |
| Not recorded | Selected "Clothes remained wet" | — | Correct problem |
| Not recorded | Successfully submitted the report | — | Reporting action completed |

**Time to first tap:** Immediate; exact timing not recorded.

**Time to completion:** Completed directly, but the exact duration was not recorded.

**Assistance requested:** Yes, during username entry.

**Assistance provided:** None. The participant continued independently.

**Result vs rule:** FAIL — the participant selected Dryer D6 instead of Dryer D2.

**Surprise:** The participant selected the correct equipment type and problem but reported the wrong dryer. Username-entry uncertainty was also observed in the previous session.

**Answer to "What were you expecting to happen?":** The participant appeared to say that he expected his clothes to become dry. The response was not clearly understood by the observers and is therefore not presented as a verified quotation.

**Participant note:** Previous discovery participation and eligibility must be confirmed before counting this participant toward the required new-tester slots.
### Session 4 · New-01 · KIU dormitory resident

**Date:** 3 December 2026  
**Runner:** NJ  
**Logger:** GP

**Task read:** "You have just finished using dryer D2. The drying cycle completed, but your clothes are still wet. Here is an early prototype of a laundry information system. Show me what you would do, if anything, using it."

| Time | What they did | What they said | Note |
|---|---|---|---|
| 0:00 | Task read | — | Session started |
| Immediately | Started interacting with the prototype | — | Exact first-tap timing not recorded |
| Not recorded | Selected Dryer D2 | — | Correct machine |
| Not recorded | Selected "Clothes remained wet" | — | Correct problem |
| Approximately 0:40 | Successfully submitted the report | — | Reporting action completed independently |

**Time to first tap:** Immediate; exact timing not recorded.

**Time to completion:** Approximately 40 seconds.

**Assistance requested:** None.

**Assistance provided:** None.

**Result vs rule:** PASS — the participant independently selected the correct dryer and problem and successfully submitted the report within 90 seconds.

**Surprise:** Unlike the previous participants, this participant completed the correct reporting action without requesting clarification or selecting incorrect equipment.

**Answer to "What were you expecting to happen?":** The participant expected someone to check whether the machines were working properly after the report was submitted. This is a paraphrase of the participant's response.

**Additional observation:** The participant expected reporting to lead to equipment inspection. The current application does not guarantee that submitted reports result in maintenance or inspection.

## After 3 Sessions: Apply the Decision Rule

- Sessions conducted: 3
- Successful sessions: 0
- Failed sessions: 3
- Decision: The frozen failure threshold has been reached. The reporting interaction requires investigation and revision.

### Observed issues

- Sessions 1 and 3 resulted in reports being submitted for incorrect equipment.
- Sessions 2 and 3 revealed uncertainty about what to enter in the username field.
- All three participants successfully submitted simulated reports.
- Session 2 involved interviewer clarification and was therefore not fully independent.

### Next action

Investigate equipment-selection clarity and username-entry guidance before developing additional features. Continue collecting usability evidence without changing the frozen task or scoring criteria.

The causes of incorrect equipment selection have not yet been established.

Participant eligibility and the need for a replacement independent session remain subject to verification.

The evidence-based decision will be recorded in DECISIONS.md.

## Final Evaluation After 5 Sessions

- Sessions conducted: 4
- Successful sessions: 1
- Failed sessions: 3
- Decision: Revision threshold reached. Final evaluation remains pending completion of the remaining eligible independent sessions.

## Evidence Integrity

Internal prototype walkthroughs and technical verification are not counted as formal participant usability tests.

Simulated prototype submissions are separate from genuine production reports collected during the Lab 7 field week.

*Last updated: 3 December 2026.*
