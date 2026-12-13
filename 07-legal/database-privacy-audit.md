# Database Privacy Audit — KIU Laundry

**Team:** GAN
**Responsible member:** NJ
**Date:** 13 December 2026
**Environment:** Supabase production
**Status:** Planned database inspection completed.

## Database inventory

Production database structure was inspected using
read-only SQL queries.

Three tables and one statistics view were identified,
containing 25 columns in total.

| Object | Column | Purpose |
|---|---|---|
| participants | id | Persistent participant identifier |
| participants | username | Username-based account access |
| participants | created_at | Account creation timestamp |
| participant_sessions | id | Unique session identifier |
| participant_sessions | user_id | Associates a session with a participant |
| participant_sessions | session_token_hash | Validates session credentials |
| participant_sessions | created_at | Session creation timestamp |
| participant_sessions | expires_at | Session validity deadline |
| participant_sessions | revoked_at | Records session revocation |
| laundry_reports | id | Unique saved report identifier |
| laundry_reports | user_id | Associates a report with a participant |
| laundry_reports | request_id | Prevents duplicate processing of a request |
| laundry_reports | building | Location of the reported equipment |
| laundry_reports | machine_type | Washer or dryer |
| laundry_reports | machine_id | Affected equipment identifier |
| laundry_reports | issue | Selected problem category |
| laundry_reports | custom_description | Student-provided problem description |
| laundry_reports | created_at | Original submission timestamp |
| laundry_reports | status | Stored report status |
| laundry_reports | deleted_at | Archival or deletion-related timestamp |
| participant_weekly_statistics | user_id | Participant attribution |
| participant_weekly_statistics | username | Associated username |
| participant_weekly_statistics | iso_year | Reporting year |
| participant_weekly_statistics | iso_week | Reporting week |
| participant_weekly_statistics | report_count | Derived weekly reporting activity |

The statistics view derives information from
existing database records.

The database does not contain dedicated columns
for email addresses, phone numbers, student IDs
or account passwords.

Students may nevertheless enter identifying
information in usernames or custom descriptions.

## Access control verification

| Object | RLS | Anonymous read/write | Authenticated-role read/write | Service-role read |
|---|---|---|---|---|
| participants | Enabled | Blocked | Blocked | Allowed |
| participant_sessions | Enabled | Blocked | Blocked | Allowed |
| laundry_reports | Enabled | Blocked | Blocked | Allowed |
| participant_weekly_statistics | Security invoker | Blocked | Blocked | Allowed |

The production statistics view uses
security_invoker=true.

These findings concern direct database permissions.
Application-level account ownership is a separate
security concern.

## Function permissions

| Function | Anonymous execute | Authenticated-role execute | Service-role execute |
|---|---|---|---|
| participant_activity | No | No | Yes |
| participant_identity | No | No | Yes |
| participant_login | No | No | Yes |
| submit_participant_report | No | No | Yes |
| protect_report_history | Yes | Yes | Yes |

None of these five functions uses SECURITY DEFINER.

The protect_report_history function is a database
trigger function rather than an ordinary application
endpoint.

Its broader execution permissions are a potential
permission-hardening opportunity.

## Sessions and retention

The application source code uses randomly generated
session tokens and SHA-256 token hashing.

Session cookies are configured with HttpOnly and
Secure attributes.

The production session expiry default is 365 days.

The participant_identity function contains a
365-day expiry extension.

The application source code implements session
revocation during logout and account switching.

Session expiry and revocation do not automatically
establish deletion of stored session records.

A fixed automatic retention or permanent deletion
schedule has not been verified.

## Report history protection

Production verification returned:

| Check | Result |
|---|---|
| Session expiry extension present | true |
| Report deletion protection present | true |
| Report protection trigger enabled | true |

The repository migration protects original report
identifiers and submission timestamps against
modification.

Ordinary physical report deletion is blocked
by the report history trigger.

Archiving a report does not permanently erase its
personal information.

A verified permanent data-deletion workflow is
not currently established.

## Known privacy and security gaps

1. Username-only access does not securely verify
   real-world identity or account ownership.

2. Someone who knows another participant's username
   may be able to access their reporting statistics
   or submit reports under that username.

3. Custom problem descriptions may contain
   unnecessary personal information.

4. Session validity is relatively long and may
   be extended during continued use.

5. Permanent deletion and automatic retention
   enforcement have not been verified.

6. The presence of database access restrictions
   does not establish complete application security.

These limitations must be reflected in the
privacy notice and threat assessment.

## Evidence

- Production database column inspection.
- Production table permission and RLS inspection.
- Production function permission inspection.
- Production retention-related function checks.
- Production trigger verification.
- [Database migration](../app/drizzle/migrations/0000_campus_participants_sessions_reports.sql)
- [Session implementation](../app/src/lib/participant.server.ts)
- [Server functions](../app/src/lib/participant.functions.ts)

All production inspection queries were read-only.

No database records, permissions or functions
were modified during this audit.

No actual usernames, participant identifiers,
session tokens or token hashes are published
in this document.

Analytics privacy and secret management are
covered by subsequent audit activities.
