---
description: Research one community and create its registry record
argument-hint: <community name, URL, or a row from candidates.md>
---

Research this community and add it to the registry, following CLAUDE.md and schema/SCHEMA.md: $ARGUMENTS

1. **Check it's new.** Search `registry/communities/` by name, aliases and URL. If it exists, stop and suggest `/verify` instead. Check it's in scope; if unsure, ask Zoe before going further.
2. **Get an ID:** the next ID is the highest existing `com` number plus one. File: `registry/communities/<id>-<slug>.md` from `templates/community.md`.
3. **Fill the facts from public sources only:** official site first, then official socials, event listings, and government registries (charity or corporate) for `founded` and `org_type`. Every fact gets a `sources` row with the fields it `supports`. Leave a field empty rather than guess.
4. **Promised vs delivered:** one `offers` row per thing they promise. Then actually check each one you can reach from outside: open the job board, find the program page, look for dates. Set `delivered`, `checked`, `verified_by: assistant`, `evidence`, and a specific `note`.
5. **Events:** create `registry/events/<evt-id>-<slug>.md` for each event in the last 12 months and everything upcoming. Look for a recap as evidence it happened; if there's none, use `status: unconfirmed`.
6. **Status:** set `active`, `stale` or `dead` from the evidence of activity, with `last_verified` (today) and `last_verified_by: assistant`. Use `unverified` only if you couldn't find evidence either way.
7. **Write the spill** from the facts you just recorded and nothing else. Add open questions under `Still checking`.
8. Check the new record by hand against SCHEMA.md and vocabulary.md, and fix every error.
9. Remove it from the **To research** table in `registry/candidates.md` if it was there, and append to `log.md`: `## [YYYY-MM-DD] add | <id> <name>`.
10. Reply with the spill, the promised-vs-delivered headline, the files you created, and any decisions for Zoe (new vocabulary values, scope questions). Suggest `/reviews <id>` next.
