---
id: com-0078
type: community
name: "Cambridge Women's Commission — Women's Entrepreneurship Network (WEN)"
url: https://www.cambridgema.gov/departments/womenscommission
regions: [US-MA]
cities: [Cambridge]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.cambridgema.gov/citycalendar
  - platform: own-site
    url: https://www.cambridgema.gov/Departments/womenscommission/Calendar?start=20261228
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.cambridgema.gov/departments/womenscommission
    note: "Confirmed on official page (https://www.cambridgema.gov/departments/womenscommission) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Cambridge women in business search; WEN Fall Meet Up, Wed 14 Oct 2026, 3–4:30pm, Vida Coffee, 222 Broadway, free ([city calendar page](https://www.cambridgema.gov/Departments/womenscommission/Calendar/view.aspx?guid=508eb3bbc460450dab504c6ed65f15d4), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.cambridgema.gov/departments/womenscommission
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.cambridgema.gov/departments/womenscommission
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.cambridgema.gov/departments/womenscommission
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cambridgema.gov/citycalendar
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cambridgema.gov/departments/womenscommission/calendar?start=20261228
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
contact_url: https://www.cambridgema.gov/Departments/citycouncil/members
newsletter_url: https://www.cambridgema.gov/Subscribe
---

# Cambridge Women's Commission — Women's Entrepreneurship Network (WEN)

## The spill

Filed from `registry/candidates.md` (US (Cambridge, Massachusetts), found 2026-12-13) during the December 2026 candidate clean-up.

V (official city calendar page, opened 2026-12-13 morning): run by the Cambridge Women's Commission with the city's Economic Opportunity & Development Division; "WEN welcomes Cambridge women entrepreneurs and business owners from all industries, stages, and backgrounds to share needs and connect"; "This event is free". A city-government women's program (primary under the 2026-12-10 decision). U: how often it meets.

Additional notes from backfill:
- Page does not mention the Women's Entrepreneurship Network (WEN). It lists Cambridge Girls in Sports Night, a free event, with a day but no month or year visible, so it is not counted.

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

- From first-touch notes (unverified): how often it meets.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
