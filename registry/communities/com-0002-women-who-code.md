---
id: com-0002
type: community
name: Women Who Code
aliases: [WWCode, "Women Who Code, Inc."]
url: https://womenwhocode.com/
org_type: registered-charity
founded: 2011
regions: [global]
reach: international
format: hybrid
cost_model: unverified
price_notes: "No membership fee is stated in the official closing announcement opened on 2026-12-06. Cost model is unverified."
who_can_join: women-focused-open-to-all
career_stages: [mid-career, senior, executive]
top_career_stage: executive
sectors: [tech]
focus_areas: [software-engineering]
members_claimed: 360000
members_claimed_as_of: 2024-04-18
offers:
  - type: networking-events
    claim: More than 20 thousand community-led events
    claimed_at: https://womenwhocode.com/blog/the-end-of-an-era-women-who-code-closing/
    delivered: not-found
    checked: 2026-12-06
    verified_by: assistant
    note: "The community's own claim in its closing announcement. The organization dissolved on 2024-04-18 and cancelled all upcoming events, so there is nothing to attend."
  - type: scholarships
    claim: More than $3.5 million in scholarships awarded
    claimed_at: https://womenwhocode.com/blog/the-end-of-an-era-women-who-code-closing/
    delivered: not-found
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed in the closing announcement. Program services ended with the closure."
  - type: job-board
    claim: Shared more than 14,000 job opportunities
    claimed_at: https://womenwhocode.com/blog/the-end-of-an-era-women-who-code-closing/
    delivered: not-found
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed in the closing announcement. No live job board was checked; services ended with the closure."
  - type: conference
    claim: Developer conferences and technical summits in tech hubs around the world
    claimed_at: https://womenwhocode.com/blog/the-end-of-an-era-women-who-code-closing/
    delivered: not-found
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed in the closing announcement. Upcoming events were cancelled at closure."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: complete
status: dead
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found while sweeping Ontario and BC for closed women-in-tech communities; named on WiSCA's homepage as the predecessor of its Toronto and Vancouver groups
sources:
  - url: https://womenwhocode.com/blog/the-end-of-an-era-women-who-code-closing/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, url, org_type, founded, regions, reach, format, who_can_join, sectors, focus_areas, members_claimed, members_claimed_as_of, status, offers]
    verified_by: assistant
  - url: https://www.womeninsoftware.ca/
    kind: official-site
    accessed: 2026-12-06
    supports: [status]
    verified_by: assistant
  - url: https://womenwhocode.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
---

# Women Who Code

Closed. Story of what happened: [[women-who-code]].

## The spill

Okay, this one hurts. Women Who Code was the big one: a global community for women in tech that started in 2011 as a community group in San Francisco and became a registered 501(c)(3) nonprofit in 2013. On April 18, 2024 its board voted to dissolve it. Their own announcement says funding was the reason: "factors that have materially impacted our funding sources."

The numbers are theirs, from that same goodbye post: over 360,000 technologists in the community, more than 20 thousand community-led events, more than $3.5 million in scholarships, and more than 14,000 jobs shared. Program services stopped and upcoming events were cancelled the day they announced it.

Here's the Canada part. Women Who Code had a Toronto chapter and a Vancouver chapter, and some of their old volunteers now run WiSCA (Women in Software & Computing Canada), filed as [[com-0006-wisca]]. Whether there was a Calgary chapter, I haven't been able to check.

I couldn't find a membership fee on the official page I opened, so cost is unverified, not free. And heads up on "who could join": I filed it as women-focused-open-to-all because the post talks about "technologists" and about "diverse women and historically excluded people," but the post never spells out the rule. Zoe should confirm that one.

## Promised vs delivered

```dataview
TABLE WITHOUT ID o.type AS "Offer", o.claim AS "They say", o.delivered AS "Delivered?", o.note AS "What we found", o.checked AS "Checked", o.verified_by AS "By"
WHERE file.path = this.file.path
FLATTEN offers AS o
```

## Events

```dataview
TABLE WITHOUT ID file.link AS "Event", start AS "Date", event_type AS "Type", status AS "Status", format AS "Format"
WHERE type = "event" AND community_id = this.id
SORT start DESC
```

## What members say

```dataview
TABLE WITHOUT ID file.link AS "Review", posted AS "Posted", platform AS "Where", sentiment AS "Vibe", summary AS "What they said"
WHERE type = "review" AND community_id = this.id
SORT posted DESC
```

## Chapters

```dataview
LIST
WHERE type = "community" AND parent_id = this.id
```

## Sources

```dataview
TABLE WITHOUT ID s.url AS "Source", s.kind AS "Kind", s.accessed AS "Accessed", s.supports AS "Backs up", s.verified_by AS "Verified by"
WHERE file.path = this.file.path
FLATTEN sources AS s
```
## Still checking
- Who could join, exactly. Filed as `women-focused-open-to-all` as the closest value; not stated on the official page.
- Canadian chapters. Toronto and Vancouver come from WiSCA's homepage. No chapter-level pages were opened, so no chapter records were filed. Calgary is unverified.
- Membership cost, if any.

## Career stages backfill (2026-12-29)

- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: mid-career, senior, executive.
- **Note:** Career stages (2026-12-29): Women Who Code says "focus on leadership development for mid-to-senior-level technologists." (`mid-career`, `senior`). Source: https://womenwhocode.com/
- **Note:** Career stages (2026-12-29): Women Who Code says "Join 200 executives for a curated three-day experience for senior leaders navigating AI strategy, organizational transformation, and executive growth." (`executive`). Source: https://womenwhocode.com/
