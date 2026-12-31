---
id: com-0081
type: community
name: "Chapel Hill-Carrboro Chamber — Women's Networking"
url: https://www.carolinachamber.org/women-networking-events/
regions: [US-NC]
cities: ["Chapel Hill and Carrboro"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://business.carolinachamber.org/chamber-hosted-events-calendar
  - platform: own-site
    url: https://business.carolinachamber.org/calendar/
offers:
  - type: workshops
    claim: "Women's networking events (quarterly: two evening seminars and socials, two workday luncheons each year)"
    delivered: partial
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.carolinachamber.org/women-networking-events/
    note: "Mentioned briefly on https://www.carolinachamber.org/women-networking-events/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Raleigh Durham chamber women's networking search (the chamber's own page, no single dated event traced) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.carolinachamber.org/women-networking-events/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.carolinachamber.org/women-networking-events/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.carolinachamber.org/women-networking-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.carolinachamber.org/conference-room-space/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.carolinachamber.org/about-the-chamber/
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
org_type: nonprofit
join_url: https://business.carolinachamber.org/application
---

# Chapel Hill-Carrboro Chamber — Women's Networking

## The spill

Filed from `registry/candidates.md` (US (Chapel Hill and Carrboro, North Carolina), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [page](https://www.carolinachamber.org/women-networking-events/), opened 2026-12-15): "Quarterly learning, relationship building, and networking events for our Chamber's strong group of professional women with two evening seminars & socials and two workday luncheons each year"; a 2026 series (18 Mar seminar and social, 13 May luncheon, a November Friendsgiving luncheon). Women's network run by a chamber of commerce, primary. U: cost, whether non-members can attend.

Additional notes from backfill:
- The 2026 series lists Wednesday, March 18, Wednesday, May 13, a summer seminar and social, and a November 2026 luncheon, but no individual event links or full dates for all, so none are counted.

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

- From first-touch notes (unverified): cost, whether non-members can attend.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
