---
id: com-0240
type: community
name: "Union County Women Mean Business (UCWMB)"
url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/
regions: [US-NJ]
reach: provincial-state
format: in-person
cost_model: unverified
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://ucnj.org/calendar/
  - platform: TicketLeap
    url: https://events.ticketleap.com/tickets/summit-chorale/winter-concert-2026
offers:
  - type: conference
    claim: "Union County Women Mean Business Summit"
    delivered: not-found
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/, https://ucnj.org/calendar/, https://ucnj.org/recovery-plan-performance-reports/)."
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-05-27
      title: "2026 Union County Women Mean Business Summit"
      url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/2026-2/
next_event:
  date: 2027-01-09
  url: https://concordsingers.org/
  title: "Sit by the Fireside – Concord Singers’ 50th Anniversary Concert"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed as Union County Women Mean Business and Women in Business Summit (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/2026-2/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://ucnj.org/calendar/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ucnj.org/calendar/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ucnj.org/recovery-plan-performance-reports/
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
contact_url: https://ucnj.org/contact-the-county/
---

# Union County Women Mean Business (UCWMB)

## The spill

Filed from `registry/candidates.md` (US (Union County, NJ), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [UCWMB page](https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/) and [2026 page](https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/2026-2/), opened 2026-12-27 morning): county government program of the Union County Department of Economic Development through the Office on Women. "the return of the 2026 Union County Women Mean Business Summit (UCWMB), taking place on Wednesday, May 27, 2026", Galloping Hill Golf Course, Kenilworth; "Now in its 12 th year". Supports "women at every stage of their professional journey". The landing page lists previous events for 2013–2019 and 2022–2026. County government women's program (in scope per Zoe, 2026-12-10). U: cost, activity beyond the annual summit.

Additional notes from backfill:
- County government program. Supports "women at every stage of their professional journey". No ticket price shown.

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

- From first-touch notes (unverified): cost, activity beyond the annual summit.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
