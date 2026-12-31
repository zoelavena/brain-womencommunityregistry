---
id: com-0048
type: community
name: "AAUW Seattle Branch — Tech Trek"
url: https://aauw-seattle.org/
regions: [US-WA]
cities: [Seattle]
reach: local
format: in-person
cost_model: unverified
sectors: [tech, stem]
focus_areas: [science-research]
event_platforms:
  - platform: own-site
    url: https://aauw-seattle.org/calendar
  - platform: Luma
    url: https://luma.com/user/equity
offers:
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aauw-seattle.org/
    note: "Confirmed on official page (https://aauw-seattle.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-19
      title: "Holiday Meeting honoring our Tech Trek campers (register for free by Dec. 11)"
      url: https://aauw-seattle.org/calendar/filter-by/event/278/2026/12/19
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle AWIS search (an AAUW newsletter named the joint social); Holiday Meeting honoring Tech Trek campers, Sat 19 Dec 2026, 10am, Queen City Yacht Club, free registration by 11 Dec ([homepage](https://aauw-seattle.org/), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://aauw-seattle.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://aauw-seattle.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/4pc1ael5
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://aauw-seattle.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://aauw-seattle.org/calendar
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/equity
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://aauw-seattle.org/join-us/monthly-email-signup
contact_url: https://aauw-seattle.org/about/contact-us/
newsletter_url: https://aauw-seattle.org/join-us/monthly-email-signup
---

# AAUW Seattle Branch — Tech Trek

## The spill

Filed from `registry/candidates.md` (US (Seattle; camp usually in Tacoma), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://aauw-seattle.org/) and [Tech Trek page](https://aauw-seattle.org/what-we-do/tech-trek), opened 2026-12-13 morning): "Advancing Equity for Woman and Girls Through Advocacy, Education, and Research"; Tech Trek is "a week-long, residential, hands-on STEM camp for girls between 7th and 8th grade", usually at Pacific Lutheran University in Tacoma (2026 at Seattle Pacific University), with classes "from an excellent group of female scientists"; also STEM scholar recognition and college scholarships. A girls' program run by a branch of a broad women's association (see Borderline). U: membership cost, camp cost.

Additional notes from backfill:
- Advocacy Day with AAUW WA, January 25, 2027, is outside the events window. The December 19 date is shown without a year; the calendar link gives 2026.

Logo on file: `registry/logos/aauw-seattle-branch-tech-trek.png`.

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

- From first-touch notes (unverified): membership cost, camp cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
