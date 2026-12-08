# Decision Log

This log records repository decisions that affect data, security, governance,
copywriting or reproducibility.

## 2026-12-08: Public media and demo disclosure

- **Decision:** Keep the existing README and add an explicit demo-data notice
  and media-rights summary.
- **Reason:** The repository contains synthetic demonstration claims and
  original media without a prior consolidated rights policy.
- **Scope:** Documentation only.
- **Acceptance criteria:**
  - Existing README sections remain unchanged.
  - Synthetic demo data are described.
  - The README links to `MEDIA-RIGHTS.md`.
  - Third-party and unconfirmed media are not granted presumed ownership.
- **Remaining decision:** Author and license records for each media file require
  confirmation from the project owner.

## 2026-12-08: Environment-file protection

- **Decision:** Stop tracking `.env`, add `.env.example`, and ignore local
  environment variants.
- **Reason:** Environment configuration was present in the repository without
  a documented secret/public distinction.
- **Scope:** Git ignore rules and configuration template only.
- **Acceptance criteria:**
  - `.env` and `.env.*` are ignored, except `.env.example`.
  - `.env.example` contains names only.
  - The tracked-file removal does not delete the local `.env`.
- **Remaining decision:** Confirm whether actual secret values have ever been
  stored in Git history and rotate them when necessary.
