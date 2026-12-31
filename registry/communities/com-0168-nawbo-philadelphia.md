---
id: com-0168
type: community
name: "NAWBO Philadelphia"
url: https://nawbo.org/events/category/chapter/philadelphia
org_type: chapter
regions: [US-PA]
cities: [Jenkintown, "Philadelphia and suburbs"]
reach: local
format: in-person
cost_model: unverified
career_stages: [student, founder]
focus_areas: [general-tech]
top_career_stage: student
socials:
  - https://www.facebook.com/NAWBO
  - https://www.instagram.com/nawbo_national/
  - https://www.youtube.com/user/nawbonat
  - https://x.com/NAWBONational
  - https://www.linkedin.com/company/nawbo
event_platforms:
  - platform: own-site
    url: https://nawbo.org/events/category/chapter/philadelphia
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo.org/events/category/chapter/philadelphia
    note: "Confirmed on official page (https://nawbo.org/events/category/chapter/philadelphia) on 2026-12-31."
next_event:
  date: 2027-01-05
  city: Jenkintown
  url: https://nawbo.org/events/category/chapter/philadelphia
  title: "Dry January networking"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: pawomenleaders.org Pennsylvania directory (opened) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbo.org/events/category/chapter/philadelphia
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://nawbo.org/membership
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://nawbo.org/events/category/chapter/philadelphia
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://nawbo.org/events/category/chapter/philadelphia
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/advocacy/news-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/membership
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
join_url: https://nawbo.org/membership
contact_url: https://nawbo.org/contact-us
---

# NAWBO Philadelphia

## The spill

Filed from `registry/candidates.md` (US (Philadelphia and suburbs), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [Philadelphia chapter events](https://nawbo.org/events/category/chapter/philadelphia), opened 2026-12-28 morning in the browser after plain fetch returned 403): chapter calendar tagged Philadelphia. Upcoming include Dry January networking, Jan 5, 2027, Jenkintown; January ConnX, Jan 21, 2027, Pyramid Club; New Member Breakfast, Jan 28, 2027, King of Prussia; NAWBO Greater Philadelphia Quarterly Happy Hour, Feb 3, 2027. One event is open to a "business owner, entrepreneur, professional, or someone looking to connect". Likely chapter of NAWBO. U: dues.

Additional notes from backfill:
- Likely chapter of NAWBO. Social links on the chapter events page are NAWBO national accounts. Upcoming January and February 2027 events are listed on the candidate row. No dues shown. Next event city Jenkintown is the place named for the Jan 5 event.
- Career stages (2026-12-29): NAWBO Philadelphia says "For students or early-stage entrepreneurs" (`student`). Source: https://nawbo.org/membership
- Career stages (2026-12-29): NAWBO Philadelphia says "Whether you're a business owner, entrepreneur, professional, or someone looking to connect with […]" (`founder`). Source: https://nawbo.org/events/category/chapter/philadelphia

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
