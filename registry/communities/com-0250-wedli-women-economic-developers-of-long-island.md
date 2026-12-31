---
id: com-0250
type: community
name: "WEDLI — Women Economic Developers of Long Island"
url: https://wedli.org/
regions: [US-NY]
cities: [Plainview, "Nassau and Suffolk Counties"]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [stem]
focus_areas: [engineering]
event_platforms:
  - platform: own-site
    url: https://wedli.org/calendar/
  - platform: own-site
    url: https://wedli.org/past-events/
offers:
  - type: networking-events
    claim: "Meetings, generally the second Thursday of each month, September through June"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wedli.org/
    note: "Confirmed on official page (https://wedli.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-14
  city: Plainview
  url: https://wedli.org/events/january-2027-multi-organization-womens-networking-breakfast/
  title: "January 2027 | Multi-Organization Women’s Networking Breakfast"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wedli.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://wedli.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://wedli.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wedli.org/calendar/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wedli.org/past-events/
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
join_url: https://wedli.org/membership/
contact_url: https://wedli.org/contact/
---

# WEDLI — Women Economic Developers of Long Island

## The spill

Filed from `registry/candidates.md` (US (Nassau and Suffolk Counties, Long Island, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://wedli.org/), opened 2026-12-24 morning): "dedicated to promoting economic development in Nassau and Suffolk Counties. Founded in 1984"; members "selected from top level executives in the fields of banking, finance, accounting, commercial real estate, real estate development, engineering, marketing, government and law, along with business owners, investors and entrepreneurs". Monthly meetings, second Thursday, September through June, The Mansion at Oyster Bay. Upcoming: Multi-Organization Women's Networking Breakfast, 14 Jan 2027, Hilton Garden Inn Melville. [Membership dues page](https://wedli.org/membership-dues/) gives no amount. U: dues. Scope question: professional network that includes commercial real estate.

Additional notes from backfill:
- January 14, 2027 networking breakfast is outside the events window. Membership Dues is a menu link; no amount on this page.

Logo on file: `registry/logos/wedli-women-economic-developers-of-long-island.png`.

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

- From first-touch notes (unverified): dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
