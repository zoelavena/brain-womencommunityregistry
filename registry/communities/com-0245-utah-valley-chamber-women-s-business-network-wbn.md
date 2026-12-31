---
id: com-0245
type: community
name: "Utah Valley Chamber — Women's Business Network (WBN)"
url: https://thechamber.org/initiatives/womens-business-network/
regions: [US-UT]
cities: [Provo]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://thechamber.org/resources/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamber.org/initiatives/womens-business-network/
    note: "Confirmed on official page (https://thechamber.org/initiatives/womens-business-network/) on 2026-12-31."
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: members-only
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamber.org/initiatives/womens-business-network/
    note: "Confirmed on official page (https://thechamber.org/initiatives/womens-business-network/) on 2026-12-31, gated behind membership/portal."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamber.org/initiatives/womens-business-network/
    note: "Confirmed on official page (https://thechamber.org/initiatives/womens-business-network/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-04-13
  city: Provo
  url: https://thechamber.org/events/pillar-of-the-valley-2027/
  title: "Pillar of the Valley 2027"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah chamber women's network search; WBN Holiday Luncheon (annual, date not shown) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://thechamber.org/initiatives/womens-business-network/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://thechamber.org/initiatives/womens-business-network/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://thechamber.org/resources/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://thechamber.org/initiatives/womens-business-network/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thechamber.org/resources/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thechamber.org/services/networking-events/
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
who_can_join: women-focused-open-to-all
join_url: https://thechamber.org/memberships/
---

# Utah Valley Chamber — Women's Business Network (WBN)

## The spill

Filed from `registry/candidates.md` (US (Provo / Utah County), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [WBN page](https://thechamber.org/initiatives/womens-business-network/), opened 2026-12-11 morning): "a dynamic initiative of the Utah Valley Chamber of Commerce"; a kick-off event, a women's golf tournament and clinic, an annual Holiday Luncheon with a silent auction for its WBN Scholarship and Small Business Grant, and formal networking events "once or twice a year"; join through Chamber membership. U: dues. Chamber women's network, primary (Zoe, 2026-12-09).

Additional notes from backfill:
- Describes leadership events, workshops and members-only events; no prices or dated events shown.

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

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
