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
| Log-06 | AG | GP | Pending | — |
| New-01 | NJ | GP | Pending | — |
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

## After 3 Sessions: Apply the Decision Rule

- Sessions completed: 2/3
- Successful sessions: 0
- Failed sessions: 2
- Decision: The failure threshold has been reached. Complete the third session before documenting the formal interim evaluation.

## Final Evaluation After 5 Sessions

- Sessions completed: 2/5
- Successful sessions: 0
- Failed sessions: 2
- Decision: The revision threshold has been reached. Continue collecting evidence from the remaining sessions under the original test conditions.

## Evidence Integrity

Internal prototype walkthroughs and technical verification are not counted as formal participant usability tests.

Simulated prototype submissions are separate from genuine production reports collected during the Lab 7 field week.

*Last updated: 3 December 2026.*
