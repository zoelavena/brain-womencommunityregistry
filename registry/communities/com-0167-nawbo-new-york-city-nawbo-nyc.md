---
id: com-0167
type: community
name: "NAWBO New York City (NAWBO NYC)"
url: https://nawbonyc.org/
regions: [US-NY]
cities: ["New York City"]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://nawbonyc.org/)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://nawbonyc.org/)."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened); remaining NYC name from 2026-12-21; event-first: Evening Event: NAWBO NYC Holiday Party!, Wed 16 Dec 2026, 6:30–9pm (Eventbrite, organized by NAWBO NYC) (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbonyc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://nawbonyc.org/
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
---

# NAWBO New York City (NAWBO NYC)

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [homepage](https://nawbonyc.org/) and the [Eventbrite event page](https://www.eventbrite.com/e/evening-event-nawbo-nyc-holiday-party-tickets-2006347303795), opened 2026-12-22 morning): the homepage title reads "NAWBO NYC" and "National Association of Women Business Owners" and says members find support through networking, events and programs, advocacy wins and belonging with "fellow women business owners". NAWBO NYC's "unique Mentoring Program is built on a one-on-one relationship between an experienced, successful woman entrepreneur and a business owner"; a Public Policy Committee; a podcast connecting women business owners with elected officials. The homepage also carries injected gambling spam in Spanish, unrelated to NAWBO. U: membership cost, 2027 events. Sister chapters: NAWBO San Francisco Bay Area, NAWBO Austin, NAWBO Greater Raleigh.

Additional notes from backfill:
- Page mixes NAWBO NYC text with unrelated gambling content. Only the NAWBO NYC text was used; it shows no prices or dated events.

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

- From first-touch notes (unverified): membership cost, 2027 events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
