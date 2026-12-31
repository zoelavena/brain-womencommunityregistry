---
id: com-0226
type: community
name: Techtonica
url: https://techtonica.org/
regions: [US-CA]
cost_model: free
price_tiers:
  - name: "Intro workshops"
    kind: program-fee
    amount: 0
    includes: "'Techtonica conducts free intro workshops.'"
    basis: claimed
who_can_join: women-and-gender-diverse
career_stages: [career-changer]
sectors: [tech]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
socials:
  - https://www.linkedin.com/company/techtonica/
  - https://www.twitter.com/TechtonicaOrg
  - https://www.instagram.com/TechtonicaOrg
  - https://www.youtube.com/channel/UCZHRjd_jS91oEj0ecJ0kZsg
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/techtonica-11297022451
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/11297022451
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://techtonica.org/
    note: "Confirmed on official page (https://techtonica.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://techtonica.org/
    note: "Confirmed on official page (https://techtonica.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-19
  url: https://www.eventbrite.com/e/techtonicas-javascript-study-group-night-tickets-1106007812139
  title: "Techtonica's JavaScript Study Group Night"
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: maggiewhite/bayareawomenintech (archived; last push 2019); also folkswhocode/awesome-diversity (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://techtonica.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://techtonica.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/techtonicas-javascript-study-group-night-tickets-1994847217728
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://techtonica.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://techtonica.org/software-engineering-program/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://techtonica.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/techtonica-11297022451
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/11297022451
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
org_type: nonprofit
format: online
newsletter_url: https://mailchimp.com/
---

# Techtonica

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://techtonica.org/), opened 2026-12-24): "helps women and non-binary adults overcome barriers into the tech industry"; "conducts free intro workshops"; "started in the San Francisco Bay Area". Borderline: a training program with partner hiring, like Ada Developers Academy (already a candidate).

Additional notes from backfill:
- Participants go through a 'rigorous application process'. Listed date January 19, 2027 is outside the events window. Testimonials ignored.
- Career stages (2026-12-29): Techtonica says "career transition into tech in a safe, inclusive space." (`career-changer`). Source: https://techtonica.org/software-engineering-program/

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
