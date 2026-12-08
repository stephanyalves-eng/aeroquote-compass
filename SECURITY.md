# Security

## Scope

This repository contains a browser application, authenticated server functions,
Supabase-backed private history and AI extraction integration.

## Reporting

For suspected vulnerabilities or sensitive-data exposure:

1. Do not publish secrets or private RFQ data in a public issue.
2. Contact the project owner privately through an authenticated channel.
3. Include the affected version or commit, reproduction steps and impact.
4. Remove or redact uploaded documents and credentials before sharing evidence.

Until a formal private reporting channel is published, the project owner should
confirm and document a named security contact before accepting vulnerability
reports.

## Environment configuration

- Keep local environment files out of Git.
- Use `.env.example` only for variable names and non-secret defaults.
- Do not include Lovable, Supabase service-role or AI-provider secrets in browser
  code or `VITE_*` variables.
- Rotate a credential immediately if it has been committed or disclosed.
- Treat publishable Supabase keys separately from service-role or private keys.

## Private data

- Private RFQ history must remain guarded by authentication and Row Level
  Security.
- AI extraction must remain authenticated and enforce input/output limits.
- Browser drafts can contain commercial or personal data and must not be treated
  as securely deleted by the application alone.
- Public telemetry must remain aggregate-only and exclude commercial or personal
  identifiers.

## Error handling

User-facing errors should be specific enough to assist recovery but should not
include secrets, stack traces or internal identifiers.
Server logs must be reviewed before release to ensure document content,
authorization headers and API keys are not captured.

## Dependency review

See `docs/THIRD-PARTY-NOTICES.md`. Verify package versions, advisories and
licenses before releases. Use the lockfile and the existing test/build workflows
to assess upgrades.
