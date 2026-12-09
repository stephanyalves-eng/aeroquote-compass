# Privacy Notice

This notice describes the repository's current, confirmed behavior. It does not
assert legal compliance and does not replace a privacy notice approved for a
specific deployment or responsible organization.

## Demo content

The displayed suppliers, quotations, prices, purchase orders, people,
investigations and parts are synthetic demonstration data. They should not be
presented as real commercial evidence.

## Browser storage

The application can store the current workspace draft in browser local storage.
Clearing browser data or using private browsing may affect draft availability.

Browser storage is also used for authentication in supported deployments.
Blocked or unavailable storage can limit sign-in, private history and telemetry
delivery; public demo, comparison and export features may remain available.

## Authentication and private history

AI extraction and private RFQ history require authentication.
The `rfq_history` table is intended to allow an authenticated owner to access
only records associated with that user's identity. Supabase Row Level Security
policies implement that owner restriction.

The project does not yet publish retention or deletion periods for private
history. These periods require confirmation from the project owner or
responsible operator.

## Uploaded documents

Uploaded quotation text and PDF files are sent to the configured AI extraction
provider for structured extraction. Do not upload confidential, personal or
production documents until the deployment's processing and retention behavior
has been confirmed.

The extraction feature validates input size and requires a signed-in user.
The provider's storage and processing terms must be disclosed separately.

## Audit and telemetry

The private workspace audit records buyer and procurement events needed to
explain decisions. Aggregate weekly recommendation telemetry is designed to
exclude RFQ numbers, supplier names, commercial values and user identities.

The project does not claim that every deployment or historical event satisfies
all privacy requirements.

## Rights and legal basis

Applicable rights, legal bases, consent requirements and retention obligations
must be determined for the jurisdiction and deployment. These matters depend on
confirmation of the data controller, responsible operator and processors.

LGPD applicability should not be inferred solely from the presence or absence
of an individual file in the repository.

## Unresolved questions

- Data-controller and processor identities
- Processing purposes and legal bases
- Retention periods
- Access, correction and deletion procedures
- Cross-border storage
- Provider retention
- Log retention
- Incident and breach procedures

Before accepting real commercial or personal data, resolve these items and
have the final notice reviewed by the responsible project owner or qualified
legal/privacy counsel.
