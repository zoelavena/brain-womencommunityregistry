---
id: com-0156
type: community
name: "Maryland Women's Business Center (MWBC)"
url: https://marylandwbc.org/
regions: [US-MD]
cities: [Rockville]
reach: local
format: hybrid
cost_model: unverified
sectors: [stem, cross-industry]
focus_areas: [science-research]
offers:
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: unchecked
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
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
found_via_note: "directory: washingtonwomenleaders.org DC directory and mdwomenleaders.org Maryland directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://marylandwbc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Maryland Women's Business Center (MWBC)

## The spill

Filed from `registry/candidates.md` (US (Rockville; Montgomery and Prince George's Counties, Maryland), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://marylandwbc.org/), opened 2026-12-23 morning through the page reader): works with entrepreneurs "across Maryland's capital region by way of three locations"; workshops, individual counseling, facilitated peer group support, access to capital; "annually helps more than 1,500 entrepreneurs". "MWBC is funded in part through a Cooperative Agreement with the U.S. Small Business Administration." Upcoming: Jan 20, 2027 "It's Sales, Not Rocket Science"; Jan 27, 2027 "Speed Meet: Virtual Networking". SBA-funded women's business centre (Zoe, 2026-12-10).

Additional notes from backfill:
- Upcoming events list shows '16 Dec, 2026' without an event title or link, so it is not counted. Free documents are mentioned.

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

- Skipped on 2026-12-31: robots.txt HTTP 403.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MD]`. Previous value: `[US]` (filed 2026-12-31).
