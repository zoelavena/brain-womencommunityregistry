---
id: com-0267
type: community
name: "Women Applying AI (WAAI) — North Carolina"
url: https://luma.com/waaiprograms
org_type: nonprofit
regions: [US-NC]
cities: [Raleigh]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "All Access"
    kind: dues-tier
    amount: 0
    includes: "Shown as Free"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/women_applying_ai
  - https://www.youtube.com/@WomenApplyingAI
  - https://www.linkedin.com/company/women-applying-ai/
event_platforms:
  - platform: Luma
    url: https://luma.com/waaiprograms
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/waaiprograms
    note: "Confirmed on official page (https://luma.com/waaiprograms) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Raleigh women in tech events search on Luma; Women Applying AI NC Launch Event! and Women Applying AI Live - Raleigh, NC (Luma, opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/waaiprograms
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/waaiprograms
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/waaiprograms
    kind: event-listing
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://luma.com/waaiprograms
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/discover
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
---

# Women Applying AI (WAAI) — North Carolina

## The spill

Filed from `registry/candidates.md` (US (North Carolina; Raleigh events), found 2026-12-20) during the December 2026 candidate clean-up.

V (community-run Luma pages [NC launch](https://luma.com/yttturev) and [Raleigh live event](https://luma.com/iosbidzd), opened 2026-12-20 morning): "the official launch of Women Applying AI (WAAI) in North Carolina — a non-profit community designed to support and elevate women who are leading, learning, and leveraging AI across industries"; Raleigh live event on 17 November, "$37 holds your seat". Seen on 2026-12-07 as a global community with North Carolina gatherings and not added then. U: own site (not opened this run), cost of joining.

Additional notes from backfill:
- Listed events are in January 2027, outside the events window. Page says 'Programs for members only.'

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

- From first-touch notes (unverified): own site (not opened this run), cost of joining.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
