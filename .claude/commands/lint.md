---
description: Health check for the registry
---

Run a health check on the registry, following CLAUDE.md.

1. Check every record by hand against SCHEMA.md and vocabulary.md: required fields, allowed values, valid dates, unique IDs, active status backed by an event in the last 183 days, and a price when the cost is paid. Fix every unambiguous error (typos in vocabulary values, broken links, mismatched community links). Ask Zoe before changing a fact.
2. Freshness: list communities due for a re-check, events still marked `upcoming` after their date, and records sitting `unverified`.
3. Provenance: facts with no source that `supports` them, and `members_claimed` or `attendance_claimed` with no source.
4. The spill: claims that aren't backed by a field, event or review on the page; anything about a named person; emojis; numbers that don't match the frontmatter; a `curator_relationship` that the spill doesn't mention.
5. Privacy: anything in a tracked file that identifies a reviewer or member (names, handles, emails, employers, photos). Run `git ls-files` to see what's tracked. Also check that no full-text clippings are tracked. Apply any extra checks in CLAUDE.local.md if it exists.
6. Candidates sitting in `registry/candidates.md` for more than 60 days.
7. Write nothing new to the records except the fixes in step 1. Append `## [YYYY-MM-DD] lint` to `log.md` and reply with the results in the spill voice, most urgent first.
