---
id: com-0289
type: community
name: "Women Tech Council (WTC)"
url: https://www.womentechcouncil.com/
regions: [US]
cities: ["Salt Lake City"]
reach: national
format: in-person
cost_model: unverified
career_stages: [student, executive, founder]
top_career_stage: executive
sectors: [tech, stem]
focus_areas: [science-research]
socials:
  - https://www.facebook.com/WomenTechCouncil
  - https://www.twitter.com/womentechcncl
  - https://www.linkedin.com/company/women-tech-council/
  - https://www.youtube.com/user/WomenTechCncl
event_platforms:
  - platform: own-site
    url: https://womentechcouncil.com/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womentechcouncil.com/
    note: "Confirmed on official page (https://womentechcouncil.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womentechcouncil.com/
    note: "Confirmed on official page (https://womentechcouncil.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah women in tech search; Women Tech Awards, Thu 17 Sep 2026, 3–5pm, The Grand America Hotel (homepage) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womentechcouncil.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womentechcouncil.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://womentechcouncil.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://womentechcouncil.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://womentechcouncil.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womentechcouncil.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womentechcouncil.com/events/shetech-stem-program/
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
org_type: nonprofit
join_url: https://womentechcouncil.com/awards-2/become-a-member/
contact_url: https://womentechcouncil.com/contact-us/
---

# Women Tech Council (WTC)

## The spill

Filed from `registry/candidates.md` (US (Salt Lake City; national), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womentechcouncil.com/), opened 2026-12-11 morning): "a national organization focused on the economic impact of women in driving high growth for the technology sector"; offers "mentoring, visibility, opportunities and networking to more than 10,000 women and men working in technology"; runs the SheTech high school STEM program and publishes research reports. U: membership terms, cost.

Additional notes from backfill:
- Homepage lists programs including Girls in Tech Day and a Tech Innovator Series; no prices or dated events shown.
- Career stages (2026-12-29): Women Tech Council (WTC) says "it brings together the innovators, executives, founders, educators, students, and community leaders shaping what’s next." (`student`, `executive`, `founder`). Source: https://womentechcouncil.com/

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

- From first-touch notes (unverified): membership terms, cost.
