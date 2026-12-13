# Privacy Notice — KIU Laundry

**Team:** GAN
**Responsible member:** GP
**Last updated:** 13 December 2026

## Purpose

KIU Laundry is a university project that collects
students' experiences with campus laundry equipment.

Reports support the campus study and individual
reporting statistics. They are not verified equipment
diagnostics and do not guarantee maintenance or repair.

Participation is voluntary.

Students should choose a private username rather than
a real name and should not include personal information
in problem descriptions.

## What we hold

### Access and retention definitions

- DB access: authorized database administrators and
  the application's server-side service role.
- Analytics access: AG (PostHog organization owner),
  NJ (organization member), and authorized provider
  systems.
- DB retention: no verified automatic permanent
  deletion schedule; contact the team to request deletion.
- Event retention: one year.
- Profile retention: automatic deletion period not
  verified; contact the team to request deletion.

Application users can view statistics associated
with their current username session.

Username-only access does not securely verify account
ownership. Someone who knows another student's username
may be able to access their reporting statistics.

### Database information

The following information is stored in Supabase.

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| id | Identify the participant | participants | DB access | DB retention |
| username | Recognize returning participants | participants | DB access; current username session | DB retention |
| created_at | Record account creation time | participants | DB access | DB retention |
| id | Identify a session | participant_sessions | DB access | DB retention |
| user_id | Associate a session with a participant | participant_sessions | DB access | DB retention |
| session_token_hash | Validate session credentials | participant_sessions | DB access | DB retention |
| created_at | Record session creation | participant_sessions | DB access | DB retention |
| expires_at | Determine session validity | participant_sessions | DB access | DB retention |
| revoked_at | Record session revocation | participant_sessions | DB access | DB retention |
| id | Identify a saved report | laundry_reports | DB access | DB retention |
| user_id | Associate reports with a participant | laundry_reports | DB access | DB retention |
| request_id | Prevent duplicate request processing | laundry_reports | DB access | DB retention |
| building | Identify equipment location | laundry_reports | DB access | DB retention |
| machine_type | Distinguish washers and dryers | laundry_reports | DB access | DB retention |
| machine_id | Identify affected equipment | laundry_reports | DB access | DB retention |
| issue | Record the experienced problem category | laundry_reports | DB access | DB retention |
| custom_description | Record problems outside predefined categories | laundry_reports | DB access | DB retention |
| created_at | Record submission time | laundry_reports | DB access | DB retention |
| status | Record report status | laundry_reports | DB access | DB retention |
| deleted_at | Record archival or deletion-related time | laundry_reports | DB access | DB retention |
| user_id | Attribute weekly statistics | participant_weekly_statistics view | DB access | Derived from retained records |
| username | Associate statistics with a username | participant_weekly_statistics view | DB access | Derived from retained records |
| iso_year | Identify reporting year | participant_weekly_statistics view | DB access; current username session | Derived from retained records |
| iso_week | Identify reporting week | participant_weekly_statistics view | DB access; current username session | Derived from retained records |
| report_count | Display reporting activity | participant_weekly_statistics view | DB access; current username session | Derived from retained records |

The statistics view derives information from existing
database records rather than storing a separate report
history.

The database has no dedicated columns for real names,
email addresses, phone numbers, student IDs or passwords.

However, students could voluntarily enter identifying
information in usernames or custom descriptions.

### Session cookie

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| kiu_participant session token | Maintain a returning participant's session | Secure HttpOnly browser cookie | Application server and participant's browser | Configured for 365 days; may be renewed during use or cleared earlier |

The database stores a hash of the session token.

Session validity can be extended during continued use.
Expiry and revocation do not automatically erase
stored session records.

### Custom analytics properties

Analytics are collected through PostHog EU Cloud
to measure reporting activity and improve the product.

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| participant_id | Attribute activity to a participant | PostHog | Analytics access | Event retention |
| login_success | Measure successful username access | PostHog | Analytics access | Event retention |
| building | Understand reported equipment locations | PostHog | Analytics access | Event retention |
| machine_type | Understand equipment selection | PostHog | Analytics access | Event retention |
| machine_id | Understand equipment-specific activity | PostHog | Analytics access | Event retention |
| selection_kind | Understand predefined or custom problem selection | PostHog | Analytics access | Event retention |
| report_id | Count distinct successful reports | PostHog | Analytics access | Event retention |
| submitted_at | Attribute reports to reporting periods | PostHog | Analytics access | Event retention |

Participant identifiers are pseudonymous, not anonymous.

### Automatically collected analytics information

The PostHog SDK also collects technical information
associated with product interactions.

| What we hold | Why or potential use | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| Distinct ID | Associate analytics activity | PostHog | Analytics access | Event retention |
| User ID | Associate activity with a participant | PostHog | Analytics access | Event retention |
| Is identified | Record identification state | PostHog | Analytics access | Event retention |
| Device ID | Associate device activity | PostHog | Analytics access | Event retention |
| Session ID | Associate session activity | PostHog | Analytics access | Event retention |
| Window ID | Associate browser-window activity | PostHog | Analytics access | Event retention |
| Browser | Browser compatibility | PostHog | Analytics access | Event and profile retention |
| Browser version | Browser compatibility | PostHog | Analytics access | Event and profile retention |
| Browser language | Language context | PostHog | Analytics access | Event retention |
| Browser language prefix | Language context | PostHog | Analytics access | Event retention |
| Device | Device compatibility | PostHog | Analytics access | Event retention |
| Device model | Device compatibility | PostHog | Analytics access | Event retention |
| Device type | Device compatibility | PostHog | Analytics access | Event and profile retention |
| OS | Operating-system compatibility | PostHog | Analytics access | Event and profile retention |
| In-app browser | Browser environment | PostHog | Analytics access | Event retention |
| In-app browser version | Browser environment | PostHog | Analytics access | Event retention |
| Raw user agent | Technical compatibility context | PostHog | Analytics access | Event and profile retention |
| Current URL | Navigation context | PostHog | Analytics access | Event and profile retention |
| Host | Navigation context | PostHog | Analytics access | Event retention |
| Path name | Navigation context | PostHog | Analytics access | Event and profile retention |
| Referrer URL | Understand referral sources | PostHog | Analytics access | Event and profile retention |
| Referring domain | Understand referral sources | PostHog | Analytics access | Event and profile retention |
| Session entry Current URL | Understand session entry | PostHog | Analytics access | Event retention |
| Session entry Host | Understand session entry | PostHog | Analytics access | Event retention |
| Session entry Path name | Understand session entry | PostHog | Analytics access | Event retention |
| Session entry Referrer URL | Understand referral sources | PostHog | Analytics access | Event retention |
| Session entry Referring domain | Understand referral sources | PostHog | Analytics access | Event retention |
| Screen height | Display compatibility | PostHog | Analytics access | Event and profile retention |
| Screen width | Display compatibility | PostHog | Analytics access | Event and profile retention |
| Viewport height | Responsive interface context | PostHog | Analytics access | Event and profile retention |
| Viewport width | Responsive interface context | PostHog | Analytics access | Event and profile retention |
| Timezone | Client time context | PostHog | Analytics access | Event retention |
| Timezone offset | Client time context | PostHog | Analytics access | Event retention |
| Timestamp | Record interaction timing | PostHog | Analytics access | Event retention |
| Sent at | Event delivery timing | PostHog | Analytics access | Event retention |
| Deprecated time property | Technical event timing | PostHog | Analytics access | Event retention |
| Insert ID | Identify analytics events | PostHog | Analytics access | Event retention |

Additional technical SDK metadata includes library
name, library version, SDK distribution channel,
the public project ingestion identifier and SDK
configuration flags.

These automatically collected properties are not all
required for our primary reporting metric. Reducing
unnecessary metadata remains a privacy improvement.

### Initial person properties

PostHog can also preserve first-observed information
about a participant's interaction.

| What we hold | Why or potential use | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| $initial_browser | Initial browser context | PostHog | Analytics access | Profile retention |
| $initial_browser_version | Initial browser compatibility | PostHog | Analytics access | Profile retention |
| $initial_current_url | Initial navigation context | PostHog | Analytics access | Profile retention |
| $initial_device_type | Initial device context | PostHog | Analytics access | Profile retention |
| $initial_os | Initial operating-system context | PostHog | Analytics access | Profile retention |
| $initial_pathname | Initial navigation context | PostHog | Analytics access | Profile retention |
| $initial_raw_user_agent | Initial technical context | PostHog | Analytics access | Profile retention |
| $initial_referrer | Initial referral source | PostHog | Analytics access | Profile retention |
| $initial_referring_domain | Initial referral domain | PostHog | Analytics access | Profile retention |
| $initial_screen_height | Initial display context | PostHog | Analytics access | Profile retention |
| $initial_screen_width | Initial display context | PostHog | Analytics access | Profile retention |
| $initial_viewport_height | Initial responsive-interface context | PostHog | Analytics access | Profile retention |
| $initial_viewport_width | Initial responsive-interface context | PostHog | Analytics access | Profile retention |

The sampled events also contained these initial
properties in their event payloads.

Event retention and person-profile retention are
separate.

### Analytics privacy settings

Client IP discarding is enabled and GeoIP enrichment
is paused.

PostHog may process IP information before discarding it.

No populated IP or GeoIP properties were observed in
the two inspected submission events. This does not
establish the absence of such information from every
historical event.

The application does not intentionally transmit
usernames, custom problem descriptions, authentication
session tokens, email addresses or phone numbers
to PostHog.

Automatic pageviews, session recording, autocapture,
heatmaps and exception capture are disabled in the
application configuration.

### Hosting and public statistics

The application is hosted on Vercel.

Application requests are processed by Vercel and
Supabase as needed to provide username access,
report submission and reporting statistics.

Hosting-provider log retention was not independently
verified.

The public analytics dashboard displays aggregated
reporting activity, funnel and retention statistics.

Individual participant IDs, report IDs, usernames
and custom descriptions are not displayed in the
inspected public dashboard.

Small aggregate groups may nevertheless carry an
indirect identification risk.

## What our AI feature sends out of our product

The AI Reporting Guide is currently evaluated as
a standalone feature, not integrated into the live
reporting application.

The live application does not automatically transmit
student reports or usernames to an AI model provider.

Standalone evaluations use ChatGPT with prepared
evaluation questions and documented product facts.

Real participant identifiers, authentication credentials
and private report descriptions are not required for
these evaluations and must not be included.

If AI guidance is integrated into the product later,
this notice must be updated before that integration
is made available to students.

## How to ask us to delete your data

Contact the GAN project team at avtogogoladze99@gmail.com.

Do not include passwords, session tokens, student IDs
or unnecessary personal information in your request.

The team will review requests and establish an
appropriate way to verify ownership before acting.

PostHog events currently have a one-year retention
period. Automatic deletion of person profiles and
Supabase records has not been verified.

The application protects original report history,
and ordinary physical deletion is restricted.

Archiving a report is not permanent deletion.

A complete deletion procedure covering database
records and analytics profiles remains a known gap.
We do not promise automatic or immediate deletion.

## The consent line

Proposed wording:

"By continuing, you agree to the collection of your
username, laundry reports and usage analytics for
this voluntary campus study. Read our Privacy Notice."

The consent wording will appear before username
submission, next to the Continue button.

A corresponding notice will appear before final
report submission.

The Privacy Notice link will provide access to the
complete information about collection and retention.

Status: implementation and production verification
pending in Task 32.

## What we checked

The two flows selected for the threat assessment are:

1. Username access and reporting statistics.
2. Equipment-problem reporting and submission.

The six-question threat assessment will be completed
in Task 31 before final submission.

## Supporting evidence

- [Database privacy audit](database-privacy-audit.md)
- [Analytics privacy audit](analytics-privacy-audit.md)
- [Security audit](security-audit.md)
- [Event schema](../03-build/analytics/event-schema.md)
- [Live application](https://laundrykiu.vercel.app)
- [Public analytics dashboard](https://eu.posthog.com/shared/bXFlJFzZwq-H3alNYPXfCfAf5n93EQ)
