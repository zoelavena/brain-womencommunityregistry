---
id: com-0096
type: community
name: "Design Like a Girl Mentor Program (Washington Architectural Foundation / AIA DC)"
url: https://dcarchcenter.org/program/design-girl-program
org_type: professional-association
regions: [US-DC]
cities: [Washington]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Design Like a Girl Mentor Program"
    kind: program-fee
    amount: 125
    includes: "'The cost of the program is $125.'; currency not stated"
    basis: claimed
top_career_stage: student
focus_areas: [design-ux]
access:
  join_route: application
  capacity: 12
offers:
  - type: mentorship
    claim: "Design Like a Girl Mentor Program"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      duration: "Four full mentoring days on Fridays during DCPS days off, 2026-2027 school year"
      cohort_size: 12
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://dcarchcenter.org/program/design-girl-program
    note: "Confirmed on official page (https://dcarchcenter.org/program/design-girl-program) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC girls STEM program search (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://dcarchcenter.org/program/design-girl-program
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://dcarchcenter.org/program/design-girl-program
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://dcarchcenter.org/events-exhibitions
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://dcarchcenter.org/membership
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
join_url: https://dcarchcenter.org/membership
contact_url: https://dcarchcenter.org/page/contact
---

# Design Like a Girl Mentor Program (Washington Architectural Foundation / AIA DC)

## The spill

Filed from `registry/candidates.md` (US (Washington, DC), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [program page](https://dcarchcenter.org/program/design-girl-program), opened 2026-12-23 morning through the page reader): "founded in 2016 in Washington DC to introduce local middle school students identifying as girls to architecture and related professions." Four full-day workshops in 2026–2027 (October 30, February 12, April 9, May 14); limited to 12 participants; "The cost of the program is $125." Girls' program run by a professional association's foundation (Zoe, 2026-12-10, professional-association committee girls' programs). Borderline: architecture, close to construction? Sister case: AIANY Girls Build!.

Additional notes from backfill:
- Students ages 11-14 identifying as girls. Registration deadline extended to October 26, 2026.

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
