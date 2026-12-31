---
id: com-0182
type: community
name: "Oak Park-River Forest Chamber of Commerce — Women in Business affinity group"
url: https://www.oprfchamber.org/affinity-groups
regions: [US-IL]
cities: ["Oak Park and River Forest"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.oprfchamber.org/events
  - platform: own-site
    url: https://www.oprfchamber.org/events?view=calendar
  - platform: "Google Calendar"
    url: https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Fwww.oprfchamber.org%2Fcalendar.ics
offers:
  - type: networking-events
    claim: "Women in Business meetings (monthly except December)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.oprfchamber.org/affinity-groups
    note: "Confirmed on official page (https://www.oprfchamber.org/affinity-groups) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2026-12-30
  url: https://www.oprfchamber.org/events/111449
  title: "FREE Open Mic Comedy + Free Coffee Every Wednesday"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Oak Park Illinois women in business networking event search; also chicagowomenleaders.org Chicago directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.oprfchamber.org/affinity-groups
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.oprfchamber.org/affinity-groups
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.oprfchamber.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.oprfchamber.org/affinity-groups
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.oprfchamber.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.oprfchamber.org/events?view=calendar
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
join_url: https://www.oprfchamber.org/join
contact_url: https://www.oprfchamber.org/contact
---

# Oak Park-River Forest Chamber of Commerce — Women in Business affinity group

## The spill

Filed from `registry/candidates.md` (US (Oak Park and River Forest, Illinois), found 2026-12-23) during the December 2026 candidate clean-up.

V (official chamber [Affinity Groups page](https://www.oprfchamber.org/affinity-groups), opened 2026-12-23 morning through the page reader): "Monthly Women in Business Each meeting features a professional development topic led by a group member or a local expert." "Monthly except December". Next meetings: Jan 8 ("It's All Fun and Games", BABS Comedy Club), Feb 12 and Mar 12. "come to the next meeting as a guest." The directory link /groups-women-in-business returned 404. U: cost. A women's network run by a chamber of commerce (Zoe, 2026-12-09).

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
