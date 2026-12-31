---
id: com-0023
type: community
name: "IEEE Hamilton Section — Women in Engineering (WIE)"
url: https://events.vtools.ieee.org/m/595031
regions: [CA-ON]
cities: [Hamilton]
reach: local
format: hybrid
cost_model: unverified
sectors: [tech, stem]
focus_areas: [engineering]
access:
  join_route: open
  selective: not-applicable
  waitlist: none
offers:
  - type: networking-events
    claim: "Online monthly meeting (last Thursday of each month)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://events.vtools.ieee.org/m/595031
    note: "Confirmed on official page (https://events.vtools.ieee.org/m/595031) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-26
      title: "IEEE Women in Engineering (WIE) Hamilton Section Monthly Meeting"
      url: https://events.vtools.ieee.org/m/595031
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: IEEE WIE Hamilton Section Monthly Meeting, 26 Nov 2026 (IEEE vTools page) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://events.vtools.ieee.org/m/595031
    kind: event-listing
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://events.vtools.ieee.org/m/595031
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://events.vtools.ieee.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://events.vtools.ieee.org/about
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
org_type: chapter
who_can_join: women-focused-open-to-all
contact_url: https://events.vtools.ieee.org/contact
---

# IEEE Hamilton Section — Women in Engineering (WIE)

## The spill

Filed from `registry/candidates.md` (CA-ON (Hamilton), found 2026-12-08) during the December 2026 candidate clean-up.

V (official IEEE vTools event page, opened 2026-12-08 afternoon): online monthly meetings "held on the last Thursday of each month" to connect, share experiences and explore professional growth; welcomes members, students and professionals in engineering, technology and STEM. Event: Thu 26 Nov 2026, online. Cost not shown. **Decision:** same IEEE affinity-group question as IEEE Southern Alberta WIE and IEEE Victoria WIE.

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

- Open scope/identity question from first-touch notes: ** same IEEE affinity-group question as IEEE Southern Alberta WIE and IEEE Victoria WIE.
