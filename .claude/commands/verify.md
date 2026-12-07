---
description: Re-check a community (or everything due) against live sources
argument-hint: <com-id, or "due" for everything past its re-check date>
---

> **Out of scope for now (Zoe, 7 December 2026).** `/verify` and freshness re-checks are not the curator's job right now. The research scope is breadth first: learn every community in scope and what it offers from a first touch. Freshness will be a separate scope later, once the catalogue exists. This command is kept for then.

Re-check $ARGUMENTS, following CLAUDE.md. For "due", check every record by hand against SCHEMA.md and vocabulary.md and take every community with a freshness problem, oldest first.

For each community:
1. Re-open the official site and every `offers[].claimed_at` and `evidence` link. Update `delivered`, `checked`, `verified_by: assistant` and `note`. Record what changed, e.g. "job board went from 3 to 0 postings".
2. Events: mark past `upcoming` events as `happened` (with a `recap_url` if there is one), `cancelled` or `unconfirmed`. Add new events from the last 12 months and anything newly scheduled.
3. Update `status` from the evidence, and `last_verified` / `last_verified_by`.
4. Never overwrite something Zoe verified (`verified_by: curator`) with your own check. If they disagree, keep hers and add the difference to `Still checking` for her.
5. Rewrite the spill if the story changed. Keep what's still true.
6. Check the touched records by hand against SCHEMA.md and vocabulary.md, append `## [YYYY-MM-DD] verify | <id> <name>` to `log.md`, and reply with what changed, in the spill voice.
