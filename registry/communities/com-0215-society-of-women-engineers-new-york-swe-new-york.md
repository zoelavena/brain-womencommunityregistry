---
id: com-0215
type: community
name: "Society of Women Engineers — New York (SWE New York)"
url: https://newyork.swe.org/
regions: [US-NY]
reach: provincial-state
cost_model: unverified
sectors: [stem]
focus_areas: [engineering]
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: known network checked by city; SWE New York Coffee & Cookie Swap, Sun 13 Dec 2026, Capital One Café (Eventbrite, title only) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://newyork.swe.org/
    kind: official-site
    accessed: 2026-12-17
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Society of Women Engineers — New York (SWE New York)

## The spill

Filed from `registry/candidates.md` (US (New York City and Long Island), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://newyork.swe.org/), opened 2026-12-17 morning through the page reader; plain fetch got a 403 bot check): "Engineers and allies in New York City and Long Island, connecting, learning, and growing together. All are welcome!" "Professional development workshops, networking, and social events across NYC and Long Island"; scholarship: "Since 2016, we have awarded over $45,000 to young women pursuing engineering and STEM"; K-12 outreach including Women in STEM Day. Recent events listed: Park Clean-Up (19 Apr 2026), Early Career Professionals Meet-Up (17 Apr 2026), Long Island Brewery Meet-Up (12 Apr 2026). Sister rows: SWE sections in Calgary, Toronto, Ottawa, Greater Salt Lake, Boston and Los Angeles. U: membership cost.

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

- Skipped on 2026-12-31: official site returned HTTP 403 (automated access restricted/blocked).
- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
