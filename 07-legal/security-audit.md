# Secret Management and Security Audit

**Team:** GAN
**Responsible member:** NJ
**Date:** 13 December 2026
**Environment:** Production

## Repository inspection

Both the team repository and the Laundry application
repository were inspected.

- No tracked environment files containing configuration
  values were found on the team repository's main branch.
- The Laundry repository contained a tracked .env file.
- The existing .gitignore already excluded environment files.
- The inspected .env file and its history contained
  publishable Supabase configuration.
- No privileged service-role key was identified in that file.
- The inspection was not an exhaustive scan of every
  historical commit and repository file.

## Environment variable management

The following variables were verified in Vercel:

| Variable | Classification |
|---|---|
| SUPABASE_SERVICE_ROLE_KEY | Sensitive server-side secret |
| SUPABASE_URL | Public configuration |
| SUPABASE_PUBLISHABLE_KEY | Publishable key |
| SUPABASE_PROJECT_ID | Project identifier |
| VITE_SUPABASE_URL | Public configuration |
| VITE_SUPABASE_PUBLISHABLE_KEY | Publishable key |
| VITE_SUPABASE_PROJECT_ID | Project identifier |
| VITE_POSTHOG_KEY | Public ingestion key |
| VITE_POSTHOG_HOST | Public configuration |

All nine variables were configured for Production.

The Supabase service-role key is stored as a sensitive
Vercel environment variable and is accessed server-side.

No privileged credential should use the VITE_ prefix.

The PostHog project ingestion key is distinct from
a privileged personal API key.

No credential values are reproduced in this document.

## Corrective action

The tracked .env file was removed from the Laundry
repository's main branch.

Commit:
[3867ac5](https://github.com/NitaJ5/Laundry/commit/3867ac500e282f9d5464f3add16674e34a73dca9)

The application now relies on the deployment environment
configuration rather than the tracked environment file.

The existing .gitignore remains in place.

Historical publishable configuration remains in Git history.
No privileged secret was identified in the inspected file,
so history rewriting and credential rotation were not
performed as part of this correction.

## Deployment verification

The Vercel production deployment was verified:

- Branch: main.
- Commit: 3867ac5.
- Deployment status: READY.
- Production domain: https://laundrykiu.vercel.app

The deployed commit matches the environment-file
removal commit.

## Functional verification

The following checks were performed using the existing
internal test account:

| Check | Result |
|---|---|
| Username login | Pass |
| Reporting form access | Pass |
| Statistics loading in a clean session | Pass |
| Weekly history | Pass |
| Session persistence after refresh | Pass |

The statistics displayed zero reports for the current
week and one historical report in ISO week 2026 W48.

No new report was submitted during this verification.

A complete submission test remains part of the
final shipping verification.

## Session issue encountered

During initial production testing, the reporting
statistics displayed "Unable to load activity."

The browser received an application-level error
inside an HTTP 200 response.

Supabase logs contained repeated participant_activity
failures with the message "Session expired."

Recent valid database sessions were also present.

Read-only database diagnostics confirmed that the
statistics function could return a valid response
under the service role.

The application was also observed clearing the
participant session cookie.

A fresh Incognito session successfully restored
login and statistics functionality.

The username and statistics remained available
after refreshing the page.

The exact underlying cause of the earlier session
failure remains unconfirmed.

No evidence established that removing the environment
file caused the session issue.

No application code, database permissions or credentials
were changed to resolve the observed session failure.

## Remaining security risks

- Username-only access does not securely verify
  account ownership.
- Session-recognition failures may recur.
- PostHog reported a memory-persistence identification
  warning that requires further investigation.
- Two-factor authentication should be enabled where
  available.
- Credential exposure should be monitored.
- Privileged credentials must be rotated if exposure
  is discovered.
- Unnecessary analytics metadata should be minimized.
- Complete participant deletion procedures remain
  to be verified.

## Evidence

- [Application repository](https://github.com/NitaJ5/Laundry)
- [Environment-file removal commit](https://github.com/NitaJ5/Laundry/commit/3867ac500e282f9d5464f3add16674e34a73dca9)
- [Production application](https://laundrykiu.vercel.app)
- [Database privacy audit](database-privacy-audit.md)
- [Analytics privacy audit](analytics-privacy-audit.md)
- Vercel environment variable inspection.
- Vercel production deployment verification.
- Supabase read-only diagnostics and log inspection.
- Browser network inspection.
- Clean-session and refresh verification.
