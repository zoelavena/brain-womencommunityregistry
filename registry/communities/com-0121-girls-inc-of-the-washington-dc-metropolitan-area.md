---
id: com-0121
type: community
name: "Girls Inc. of the Washington, DC Metropolitan Area"
url: https://www.girlsincdc.org/programs/summer-programs
regions: [US-DC]
cities: [Washington, "DC metropolitan"]
reach: local
format: in-person
cost_model: unverified
career_stages: [student]
top_career_stage: student
sectors: [stem]
focus_areas: [tech-leadership]
socials:
  - https://www.facebook.com/GirlsIncDC
  - https://www.twitter.com/GirlsIncDC
  - https://www.instagram.com/girlsincdc
  - https://www.linkedin.com/company/girls-inc-dc/
event_platforms:
  - platform: own-site
    url: https://www.girlsincdc.org/events
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.girlsincdc.org/programs/summer-programs
    note: "Confirmed on official page (https://www.girlsincdc.org/programs/summer-programs) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.girlsincdc.org/programs/summer-programs
    note: "Confirmed on official page (https://www.girlsincdc.org/programs/summer-programs) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC girls STEM program search (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.girlsincdc.org/programs/summer-programs
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.girlsincdc.org/programs/summer-programs
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.girlsincdc.org/programs/summer-programs
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.girlsincdc.org/programs/summer-programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.girlsincdc.org/programs/summer-programs
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsincdc.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsincdc.org/what-we-do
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
contact_url: https://www.girlsincdc.org/contact-us
---

# Girls Inc. of the Washington, DC Metropolitan Area

## The spill

Filed from `registry/candidates.md` (US (Washington, DC metropolitan area), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [Summer Programs page](https://www.girlsincdc.org/programs/summer-programs), opened 2026-12-23 morning through the page reader): 2026 STEM & Leadership Academy, June 29 – July 24, 2026, Howard University, middle school girls, "All 4 Weeks: $250"; STEM in Sports Summer Camp, July 13–17, 2026, $250. Girls' program (Zoe, 2026-12-08). Sister rows: Girls Inc. of New York City, Girls Inc. of the Island City, Girls Inc. of Metro Denver.

Additional notes from backfill:
- Summer programs page; no prices or dated events shown.
- Career stages (2026-12-29): Girls Inc. of the Washington, DC Metropolitan Area says "workshop is designed for students." (`student`). Source: https://www.girlsincdc.org/programs/summer-programs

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

- **Regions:** now `[US-DC]`. Previous value: `[US]` (filed 2026-12-31).
