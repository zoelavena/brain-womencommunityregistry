---
id: com-0166
type: community
name: "NAWBO Los Angeles (NAWBO-LA)"
url: https://nawbola.org/
org_type: chapter
regions: [US-CA]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: lawomenleaders.org Los Angeles directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbola.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://nawbola.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# NAWBO Los Angeles (NAWBO-LA)

## The spill

Filed from `registry/candidates.md` (US (Greater Los Angeles), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://nawbola.org/), opened 2026-12-23 morning through the page reader): "NAWBO-LA is the Los Angeles chapter of the National Association of Women Business Owners, the only dues-based organization representing the full diversity of women business owners across all industries and at every stage of business." "We are a community of entrepreneurs, business leaders, and advocates". Networking, educational programs, mentorship, advocacy. Installed its 2026–2028 board on September 24, 2026, at its annual Business Conference "Perseverance. Power. Presence." at The Garland in North Hollywood. The plain fetch returned only the page title. U: dues, upcoming events.

Additional notes from backfill:
- Page mentions the 2026 Business Conference without a date. No prices shown.
- Career stages (2026-12-29): NAWBO Los Angeles (NAWBO-LA) says "Empowering Women Entrepreneurs Since 1979" (`founder`). Source: https://nawbola.org/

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

- Left unverified on 2026-12-31: official site (https://nawbola.org/) is JS-rendered and returned no readable text without a browser.
- From first-touch notes (unverified): dues, upcoming events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
