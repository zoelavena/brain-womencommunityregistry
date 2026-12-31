---
id: com-0123
type: community
name: "Girls Set Go"
url: https://girlssetgo.org/
org_type: nonprofit
regions: [US-IL]
cities: ["Chicago and Chicagoland"]
reach: local
format: in-person
cost_model: unverified
career_stages: [student]
top_career_stage: student
audience_focus: [black-women]
sectors: [tech, stem]
focus_areas: [general-tech]
offers:
  - type: courses-training
    claim: "Tech Bootcamp"
    delivered: verified
    schedule:
      frequency: cohort-based
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://girlssetgo.org/
    note: "Confirmed on official page (https://girlssetgo.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago girls STEM nonprofit search (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://girlssetgo.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://girlssetgo.org/about-us/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://girlssetgo.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlssetgo.org/program/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlssetgo.org/about-us/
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
contact_url: https://girlssetgo.org/contact-us/
---

# Girls Set Go

## The spill

Filed from `registry/candidates.md` (US (Chicago and Chicagoland), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://girlssetgo.org/), opened 2026-12-15): "a STEM-focused nonprofit empowering girls through education, mentorship, and hands-on learning opportunities"; Tech Bootcamp, STEM Kits, a year-round Talent Academy, internship and career exposure; serves "Chicago and the greater Chicagoland area". Search title says "for Black girls". Girls' program, primary. U: cost, ages, cohort dates.

Additional notes from backfill:
- Audience is girls in grades 7-12. Fall 2026 Tech Bootcamp announced without dates. No prices shown.
- Career stages (2026-12-29): Girls Set Go says "Our programs are designed for girls in grades 7–12 (ages 12–18), a formative stage when students begin exploring" (`student`). Source: https://girlssetgo.org/about-us/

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

- From first-touch notes (unverified): cost, ages, cohort dates.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
