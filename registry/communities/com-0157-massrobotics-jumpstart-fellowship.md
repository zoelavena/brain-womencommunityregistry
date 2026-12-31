---
id: com-0157
type: community
name: "MassRobotics Jumpstart Fellowship"
url: https://www.massrobotics.org/stem/jumpstart-fellowship/
regions: [US-MA]
cities: [Boston]
reach: local
format: in-person
cost_model: unverified
top_career_stage: student
sectors: [tech, stem]
focus_areas: [hardware-engineering]
event_platforms:
  - platform: own-site
    url: https://www.massrobotics.org/events/
offers:
  - type: courses-training
    claim: "Jumpstart Fellowship"
    delivered: verified
    schedule:
      frequency: annual
    program_structure:
      duration: "January to May, weekly on Saturdays at the MassRobotics facility in Boston"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.massrobotics.org/stem/jumpstart-fellowship/
    note: "Confirmed on official page (https://www.massrobotics.org/stem/jumpstart-fellowship/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: BostonTechMom's Nov–Dec 2026 STEM list (opened); Cohort 7 (2027) interest forms open (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.massrobotics.org/stem/jumpstart-fellowship/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.massrobotics.org/stem/jumpstart-fellowship/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.massrobotics.org/stem/jumpstart-fellowship/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.massrobotics.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.massrobotics.org/eventscalendar/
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
join_url: https://www.massrobotics.org/join-massrobotics/
contact_url: https://www.massrobotics.org/contact-us/
newsletter_url: https://massrobotics.us14.list-manage.com/subscribe?u=e49ee727b51b3f8daf7fdee0b&amp;id=24ee87169f
---

# MassRobotics Jumpstart Fellowship

## The spill

Filed from `registry/candidates.md` (US (Boston; Massachusetts), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [program page](https://www.massrobotics.org/stem/jumpstart-fellowship/), opened 2026-12-13 morning): created in 2021 "to provide opportunities for diverse Massachusetts high school girls to learn about STEM careers in robotics"; weekly Saturday sessions January to May at MassRobotics in Boston, mentors, and "a paid summer internship". A girls' program run by a robotics hub (the company/hub-run girls' program question). U: cost (none stated).

Additional notes from backfill:
- Audience is diverse Massachusetts high school girls. The program includes a paid summer internship; no fee is stated.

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

- From first-touch notes (unverified): cost (none stated).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
