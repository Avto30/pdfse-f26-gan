# Analytics Privacy Audit — KIU Laundry

**Team:** GAN
**Responsible member:** AG
**Date:** 13 December 2026
**Environment:** Production PostHog
**Status:** Planned analytics privacy inspection completed.

## Hosting and privacy configuration

| Setting | Verified result |
|---|---|
| Hosting region | EU Cloud |
| Discard client IP data | Enabled |
| GeoIP transformation | Paused |
| Event retention | Organization default — one year |
| Person-profile retention | Automatic deletion period not verified |
| Organization activity logs | Unavailable under the current plan |

Client IP addresses are configured not to be stored
with events. PostHog may still process IP information
before discarding it.

No populated IP or GeoIP properties were observed
in the two inspected submission events.

This does not establish the absence of such data
from every historical event.

## Custom event inventory

The application implements the following six events:

| Event | Custom properties |
|---|---|
| student_completed_username_login | participant_id, login_success |
| student_opened_problem_form | participant_id |
| student_selected_laundry_machine | participant_id, building, machine_type, machine_id |
| student_selected_problem_type | participant_id, machine_type, selection_kind |
| student_submitted_problem_report | participant_id, report_id, building, machine_type, machine_id, submitted_at |
| student_opened_reporting_statistics | participant_id |

See the [event schema](../03-build/analytics/event-schema.md).

## Custom property inventory

| Property | Purpose |
|---|---|
| participant_id | Associates activity with a pseudonymous participant |
| login_success | Records successful username access |
| building | Identifies the equipment location |
| machine_type | Identifies washer or dryer |
| machine_id | Identifies the selected equipment |
| selection_kind | Distinguishes predefined and custom problem selection |
| report_id | Deduplicates successful reports |
| submitted_at | Records the original submission time |

Participant and report identifiers are pseudonymous,
not fully anonymous.

The application does not intentionally send usernames,
email addresses, phone numbers, custom problem
descriptions or authentication session tokens to
PostHog.

## Application analytics configuration

The application source code explicitly disables:

- Autocapture.
- Automatic pageviews and page-leave capture.
- Session recording.
- Performance capture.
- Dead-click capture.
- Heatmaps.
- Exception capture.
- Surveys.

Person profiles are configured as identified_only.

Analytics persistence is configured as memory.

The application identifies participants using their
persistent participant UUID.

These are verified source-code settings. They do not
by themselves establish the absence of every
historically collected event or SDK property.

See [PostHog implementation](../app/src/lib/posthog.ts).

## Actual production event inspection

Two recent student_submitted_problem_report events
from 13 December 2026 were inspected.

All six expected submission properties were populated.

Standard PostHog properties were also inspected
with null values hidden.

### Automatically collected event information

| Observed properties | Purpose or potential use |
|---|---|
| Distinct ID, User ID, Is identified | Participant attribution |
| Device ID | Analytics device attribution |
| Session ID, Window ID | Analytics session attribution |
| Browser, Browser version | Browser compatibility analysis |
| Browser language, Browser language prefix | Language and localization context |
| Device, Device model, Device type, OS | Device compatibility analysis |
| In-app browser, In-app browser version | Browser environment analysis |
| Raw user agent | Technical browser and device context |
| Current URL, Host, Path name | Navigation context |
| Referrer URL, Referring domain | Acquisition and referral analysis |
| Session entry Current URL, Session entry Host, Session entry Path name | Session entry context |
| Session entry Referrer URL, Session entry Referring domain | Session acquisition context |
| Screen height, Screen width | Display compatibility |
| Viewport height, Viewport width | Responsive interface analysis |
| Timezone, Timezone offset | Client time context |
| Timestamp, Sent at, deprecated time property | Event timing and delivery |
| Insert ID | Technical event identification |
| Library, Library version, SDK distribution channel | Analytics SDK diagnostics |
| Token | Public project ingestion identifier |
| Autocapture, dead-click, exception and web-vitals server-side configuration flags | SDK configuration metadata |

Some of these fields are collected automatically by
the PostHog SDK rather than explicitly requested
by the team.

Their presence does not mean every field is
necessary for our North Star metric.

The analytics Session ID is not the application's
authentication session token.

Server-side configuration flags alone do not establish
whether client-side automatic capture is active.

## Person properties

Both inspected submission events included the
following person-property updates:

- Browser.
- Browser version.
- Current URL.
- Device type.
- OS.
- Path name.
- Raw user agent.
- Referrer URL.
- Referring domain.
- Screen height.
- Screen width.
- Viewport height.
- Viewport width.

## Initial person properties

Both inspected events also supplied the following
set-once person properties:

- $initial_browser
- $initial_browser_version
- $initial_current_url
- $initial_device_type
- $initial_os
- $initial_pathname
- $initial_raw_user_agent
- $initial_referrer
- $initial_referring_domain
- $initial_screen_height
- $initial_screen_width
- $initial_viewport_height
- $initial_viewport_width

These properties can preserve information from
the participant's initial interaction.

The inspection covered properties sent with the
sampled events, not the complete historical
contents of every participant profile.

## Traffic classification definitions

The submission event definition also lists:

- Is bot.
- Traffic type.
- Traffic category.
- Bot name.
- Bot operator.
- MCP harness.

No populated example values were displayed for
these six definitions.

Their presence in the event definition does not
establish actual collection of populated values.

## Access permissions

The PostHog organization membership page was
inspected on 13 December 2026.

| Member | Organization role | Project access |
|---|---|---|
| AG | Owner | Default project |
| NJ | Member | Default project |
| GP | Not listed | No membership shown |

No outstanding membership invitations were present.

Neither listed member had two-factor authentication
enabled at the time of inspection.

Organization-wide mandatory two-factor authentication
and administrative activity logs require an additional
paid feature under the current configuration.

Individual two-factor authentication is recommended.

The audit verified organization membership but
did not exhaustively inspect every possible service
account or API credential.

## Retention and deletion

PostHog event retention is configured to one year
through the organization default.

The automatic deletion period for person profiles
and initial person properties has not been verified.

Event retention must not be treated as proof that
associated person profiles are also deleted.

A complete participant deletion workflow covering
Supabase and PostHog has not yet been verified.

The privacy notice must state these limitations
and provide a monitored contact for deletion requests.

## Public dashboard privacy

The public dashboard was opened in an incognito
browser window without authentication.

Three aggregated insights were visible:

1. Weekly successful reports.
2. Report submission journey funnel.
3. Weekly returning-reporter retention.

No individual usernames, participant IDs, report IDs,
custom descriptions or device identifiers were visible
in the inspected dashboard.

Participant-level analysis is maintained separately
in private insights according to the dashboard description.

Small aggregate groups may still create an indirect
identification risk if combined with outside information.

The actual internal-user filter configuration and
genuine non-team activity will be verified separately
during the final dashboard check.

Two successful reports were visible for the week
of 7–13 December 2026. These are not yet classified
as confirmed independent student adoption.

## Known privacy and security gaps

1. Automatically collected browser, device, referral
   and session metadata exceeds the minimum custom
   properties required for the North Star.

2. Persistent pseudonymous identifiers can be linked
   to participant records.

3. URLs and referrers may contain unnecessary
   information, including query parameters.

4. Person-profile retention and complete permanent
   deletion procedures remain unverified.

5. Two-factor authentication was not enabled on
   either listed organization account.

6. Administrative activity logs are unavailable
   under the current plan.

7. The event inspection was limited to two recent
   submission events and is not an exhaustive
   historical data audit.

These findings must be reflected in the final
privacy notice and threat assessment.

The team should review whether unnecessary SDK
metadata can be reduced without compromising
essential reporting analytics.

## Evidence

- [Event schema](../03-build/analytics/event-schema.md)
- [Application analytics configuration](../app/src/lib/posthog.ts)
- [Database privacy audit](database-privacy-audit.md)
- PostHog project privacy settings.
- PostHog GeoIP transformation settings.
- Production submission event inspection.
- Person and initial person property inspection.
- Organization membership inspection.
- Project event-retention settings.
- [Public dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)

No privacy settings, permissions or analytics records
were modified during this inspection.

No individual participant IDs, report IDs, email
addresses, device IDs or credentials are published
in this document.
