# Copilot Review Instructions

## Project rules

- Keep RFQ business rules in `src/lib/rfq/rules.ts` and its tests in
  `src/lib/rfq/rules.test.ts`.
- Keep AI extraction separate from deterministic procurement calculations.
- Preserve original extracted quotations and buyer-reviewed values.
- Do not mutate quote documents through supplier-name display helpers.
- Keep landed-cost, PO lifecycle, revision, scenario and audit behavior in their
  existing pure domain modules.
- Do not save scenario drafts or exported scenario decisions as official results.

## Security and privacy

- Never commit secrets or populate `.env` values in documentation.
- Never log tokens, authorization headers, API keys or full uploaded documents.
- Preserve owner-only access for private RFQ history.
- Do not weaken Supabase RLS or server authentication middleware.
- Validate server inputs and preserve existing size limits.
- Keep public telemetry aggregate-only and free of RFQ, supplier, commercial and
  personal identifiers.
- Treat browser drafts as local unsaved data, not as a privacy guarantee.
- Prefer existing error handling that hides implementation details from users.

## Copy and compliance

- Write primary public copy in American English.
- Preserve meaning across English and Portuguese, where both languages appear.
- Do not claim LGPD, GDPR or other legal compliance unless the repository
  provides enough evidence and the responsible owner has approved the claim.
- Do not invent legal bases, consent, retention periods, certifications,
  testimonials, metrics or data-processing relationships.
- Mark uncertain requirements as pending confirmation.
- Do not present the demo as real commercial procurement evidence.

## Media rights

- Follow `MEDIA-RIGHTS.md` for original, third-party and unconfirmed media.
- Do not declare ownership of third-party or unconfirmed files.
- Review the license and attribution obligations of external assets separately.
- Add explicit confirmation before copying, publishing or transforming media.
- Voices, portraits and names may constitute personal data; do not infer
  consent or a legal basis.

## Tests and acceptance

- Add or update focused unit tests for changed domain behavior.
- Preserve existing browser, Vitest and build workflows.
- Run the smallest relevant validation first, then the broader suite when the
  change may affect shared behavior.
- For documentation-only changes, verify links and rendered structure.
- Record governance decisions and unresolved questions in
  `docs/DECISION-LOG.md`.
