---
id: com-0230
type: community
name: "The Latina Foundation — Jefas on the Move"
url: https://www.thelatinafoundation.org/
org_type: registered-charity
regions: [US-TX]
cities: ["Austin accelerator"]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
event_platforms:
  - platform: own-site
    url: https://www.thelatinafoundation.org/events
audience_focus: [latin-identified]
focus_areas: [general-tech]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.thelatinafoundation.org/
    note: "Confirmed on official page (https://www.thelatinafoundation.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.thelatinafoundation.org/, https://www.thelatinafoundation.org/events.html, https://www.thelatinafoundation.org/events.html)."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.thelatinafoundation.org/events.html
    note: "Confirmed on official page (https://www.thelatinafoundation.org/events.html) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.thelatinafoundation.org/
    note: "Confirmed on official page (https://www.thelatinafoundation.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin Latina entrepreneurs search; The 2026 Jefas Summit, 11 July 2026 (program page, opened) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.thelatinafoundation.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.thelatinafoundation.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.thelatinafoundation.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.thelatinafoundation.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.thelatinafoundation.org/events.html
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
contact_url: https://www.thelatinafoundation.org/contact.html
---

# The Latina Foundation — Jefas on the Move

## The spill

Filed from `registry/candidates.md` (US (Austin accelerator; home city not stated on pages read), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.thelatinafoundation.org/) and [Jefas on the Move program page](https://www.thelatinafoundation.org/programs/entrepreneurship-accelerator-austin), opened 2026-12-19 morning): "a 501(c)(3) nonprofit dedicated to being a one-stop hub for community empowerment, personal development, and entrepreneurship", with three pillars, "community, development, and entrepreneurship", for "women and young girls". Jefas on the Move: "12-weeks of mentorship, education, and community support"; 2026 cohort of 14 founders; summit with founder pitches and a $1,500 prize. U: home city, cost, dated upcoming events. Borderline: a cohort accelerator for Latina founders inside a foundation.

Additional notes from backfill:
- Page describes community, development and entrepreneurship programs; Jefas on the Move is not named in the extracted text. No prices or dated events shown.
- Career stages (2026-12-29): The Latina Foundation — Jefas on the Move says "Pitch Day, mentorship, and micro-grant opportunities for Latina entrepreneurs." (`founder`). Source: https://www.thelatinafoundation.org/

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

- From first-touch notes (unverified): home city, cost, dated upcoming events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
