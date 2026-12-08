# Data Governance

## Purpose

This document records confirmed data flows for AeroQuote Compass. It is an
operational inventory, not a legal determination or a declaration of LGPD
compliance.

## Confirmed categories

| Category | Confirmed source or storage | Purpose | Status |
|---|---|---|---|
| Synthetic demo data | `src/lib/rfq/sample-catalog.ts` and `src/lib/rfq/samples.ts` | Demonstrate review, costing and PO workflows | Confirmed synthetic |
| RFQ draft data | Browser `localStorage` under `aeroquote-compass:workspace-draft` | Restore unsaved work in the current browser | Confirmed |
| Private RFQ history | Supabase table `public.rfq_history`; JSONB snapshot | Save, reopen and manage private RFQs | Owner-only access; retention pending confirmation |
| Authentication identity | Supabase auth session | Sign in and authorize private operations | Purpose and retention pending confirmation |
| Uploaded quotation text/PDF | Extraction request | Produce an extracted quotation JSON object | Processing and provider retention pending confirmation |
| Audit events | Workspace snapshots and private RFQ history | Record changes and export an auditable summary | Data minimization and retention pending confirmation |
| Aggregate telemetry | Supabase milestone and tracking tables | Show weekly recommendation counts | UUID, synthetic flag and timestamps only, per repository evidence |

## Confirmed protection

- `rfq_history` enables Row Level Security and owner policies for the
  authenticated user.
- Private save and list operations require a validated Supabase bearer token.
- AI extraction requires authentication and applies text/PDF/output limits.
- Public aggregate telemetry stores no RFQ number, supplier name, commercial
  value or user identity.
- CSV export neutralizes common spreadsheet formula-injection prefixes.
- Browser drafts are discarded or retained according to the project workflow,
  but browser-storage behavior is not a legal deletion process.

## Personal data

Authentication data and uploaded documents may contain personal data. Images,
audio recordings and video recordings may also contain names, voices or
portraits that identify an individual.

The project has not yet confirmed:

- the legal bases or permissions applicable to each use;
- the retention period for history, drafts, logs and uploaded documents;
- the identity of processors and their storage locations;
- deletion and correction procedures;
- consent records, if consent is used;
- procedures for data subjects' requests;
- whether or not production data should be prohibited in the demo.

## Required confirmations

Before final publication of any privacy statement, the project owner should
confirm the fields above with an appropriate legal or privacy professional.
These items must not be guessed or represented as evidence of compliance.

## Maintenance

Update this inventory when:

- a new database table or browser storage key is introduced;
- a new upload, provider or processor is connected;
- audit or telemetry fields change;
- retention or deletion behavior changes;
- media containing identifiable people is added;
- an export starts including new fields.
