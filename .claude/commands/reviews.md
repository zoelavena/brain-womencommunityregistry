---
description: Find and log public member reviews of one community
argument-hint: <com-id>
---

Find what members say in public about community $ARGUMENTS, following CLAUDE.md (Privacy and terms).

1. Read the community record. Search only platforms in the `review_platform` vocabulary marked as checked in `schema/platform-terms.md`. If a platform isn't checked yet, stop and ask Zoe to check its terms first. Never use anything behind a login, from a private or members-only group, or a closed Slack or Discord.
2. For each relevant public review or post about the community:
   - The next review ID is the highest existing `rev` number plus one. Create `registry/reviews/<rev-id>-<community-slug>.md` from `templates/review.md`.
   - `summary`: a neutral paraphrase of what they said **about the community**.
   - `quote`: optional, 30 words at most, only if nothing in it could identify the writer.
   - `reviewer_context`: only what they say about their relationship to the community. Nothing else about them.
   - Never record a name, handle, photo, employer, city, or story detail that could point to her. Always keep `source_url`.
3. Skip reviews that are about a person rather than the community, and anything that reads as a personal dispute.
4. If the reviews change the picture (say, members confirm or contradict a promised offer), update the spill and add the point to `Still checking` or the offer's `note`.
5. Check the new records by hand against SCHEMA.md and vocabulary.md, append to `log.md`, and reply with the themes in the spill voice, plus how many reviews you found and where.
