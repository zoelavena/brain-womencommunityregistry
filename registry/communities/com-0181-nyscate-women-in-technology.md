---
id: com-0181
type: community
name: "NYSCATE Women in Technology"
url: https://www.nyscate.org/women-in-technology.html
regions: [US-NY]
cities: [Canton, "Clifton Park"]
reach: provincial-state
format: hybrid
cost_model: unverified
sectors: [tech, stem]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.nyscate.org/events.html
  - platform: own-site
    url: https://members.nyscate.org/atlas/calendar
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nyscate.org/women-in-technology.html
    note: "Confirmed on official page (https://www.nyscate.org/women-in-technology.html) on 2026-12-31."
events_12m:
  count: 4
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-22
      title: "NYSCATE Annual Conference (Fall Events listing)"
      url: https://www.nyscate.org/women-in-technology.html
    - date: 2026-10-09
      title: "Hudson Valley"
      url: https://www.nyscate.org/women-in-technology.html
    - date: 2026-10-01
      title: "North Country"
      url: https://www.nyscate.org/women-in-technology.html
      city: Canton
    - date: 2026-09-29
      title: "Capital District"
      url: https://www.nyscate.org/women-in-technology.html
      city: "Clifton Park"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Long Island girls STEM program search found the NYSCATE Long Island Girl's STEAM Camp page, whose menu links Women in Technology (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nyscate.org/women-in-technology.html
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.nyscate.org/women-in-technology.html
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.nyscate.org/women-in-technology.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nyscate.org/events.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nyscate.org/annual-conference.html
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
join_url: https://www.nyscate.org/membership.html
contact_url: https://www.nyscate.org/contact-us.html
---

# NYSCATE Women in Technology

## The spill

Filed from `registry/candidates.md` (US (New York State; regional meetings incl. Long Island and Hudson Valley), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [Women in Technology page](https://www.nyscate.org/women-in-technology.html) and [Long Island Girl's Steam Camp page](https://www.nyscate.org/long-island-girls-steam-camp.html), opened 2026-12-24 morning): women "shaping, leading, and transforming the education and technology landscape across New York State"; "Statewide & Regional Meetings". Listed: Capital District 29 Sep 2026; "Long Island North Country" 1 Oct 2026; Hudson Valley 9 Oct 2026, PNWBOCES, Yorktown Heights; NYSCATE Annual Conference 22 Nov 2026; virtual state-wide Women in Tech meeting 22 Jan 2027. Girls' program: "Long Island Girl's Self e-Steam Camp", 7 Mar 2026, Lindenhurst Middle School. Educator association's women's group. Scope question. The 1 Oct 2026 entry's region label reads "Long Island North Country" beside a Canton, NY venue; unclear.

Additional notes from backfill:
- Long Island is listed under Fall Events with no date. January 22, 2027 virtual meeting is outside the window. A Refund / Privacy Policy link is present; terms were not on this page. No prices shown.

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

- None as of 2026-12-31.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
