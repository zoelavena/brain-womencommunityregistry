---
id: com-0120
type: community
name: "Girls Inc. of the Island City"
url: https://www.girlsincislandcity.org/
org_type: registered-charity
regions: [US-CA]
cities: [Alameda]
reach: local
format: hybrid
cost_model: unverified
top_career_stage: student
sectors: [stem]
focus_areas: [tech-leadership]
socials:
  - https://www.facebook.com/GirlsIncIslandCity
  - https://www.instagram.com/girlsinc.islandcity
  - https://www.linkedin.com/company/girls-inc.-of-the-island-city/
event_platforms:
  - platform: own-site
    url: https://www.girlsincislandcity.org/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.girlsincislandcity.org/
    note: "Confirmed on official page (https://www.girlsincislandcity.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area girls' program search; Women Who Dare 2027, Sat 3 Apr 2027, 5:30pm, Bloc15, 252 2nd Street, Oakland (its events page) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.girlsincislandcity.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.girlsincislandcity.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.girlsincislandcity.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.girlsincislandcity.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsincislandcity.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsincislandcity.org/events/2026-fall-appeal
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
contact_url: https://www.girlsincislandcity.org/contact-us
---

# Girls Inc. of the Island City

## The spill

Filed from `registry/candidates.md` (US (Alameda), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [events page](https://www.girlsincislandcity.org/events), opened 2026-12-11 morning): a Girls Inc. affiliate and 501(c)(3); the 27th Women Who Dare Gala (28 Feb 2026) "brought together more than 250" people; Bold Hour, a virtual keynote series; a 2026 Fall Appeal "raising $105,000 to support girls' leadership, social-emotional growth, and access to afterschool programs across Alameda"; Giving Tuesday for G.E.M.S. U: what G.E.M.S. is, program cost, STEM content. Girls' program, primary; same parent as Girls Inc. of NYC.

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

- From first-touch notes (unverified): what G.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
