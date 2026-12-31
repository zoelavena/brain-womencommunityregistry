---
id: com-0107
type: community
name: "eWomenNetwork — Denver chapter"
url: https://www.ewomennetwork.com/chapters/denver-654
org_type: chapter
regions: [US-CO]
cities: [Denver]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ewomennetwork.com/event
    note: "Confirmed on official page (https://www.ewomennetwork.com/event) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ewomennetwork.com/chapters/denver-654
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/denver-654
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/denver-654
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/page/opt-in/denver-654
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://www.ewomennetwork.com/join-platinum
contact_url: https://www.ewomennetwork.com/contactus
---

# eWomenNetwork — Denver chapter

## The spill

Filed from `registry/candidates.md` (US (Denver), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [Denver chapter page](https://www.ewomennetwork.com/chapters/denver-654), opened 2026-12-20 morning): "Denver's Premier Women's Entrepreneur Network"; "Welcome to the Denver Chapter". Upcoming local events: Accelerated In-Person Networking, 14 Jan 2027, 11:00 AM; Strategic In-Person Business Introductions, 20 Jan 2027. Known family: eWomenNetwork — Greater Seattle Chapter is already a row. The directory link (chapter_country) leads to a country selector, not the chapter. U: membership cost.

Additional notes from backfill:
- Listed chapter events are in January and February 2027, outside the events window. No prices shown.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
