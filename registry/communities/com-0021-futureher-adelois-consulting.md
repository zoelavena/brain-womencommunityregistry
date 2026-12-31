---
id: com-0021
type: community
name: "FutureHer (Adelois Consulting)"
url: https://adelois.com/futureher/
regions: [CA-ON]
cities: [Toronto]
reach: local
format: hybrid
cost_model: unverified
career_stages: [student, early-career]
top_career_stage: student
sectors: [stem]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://adelois.com/events/?ical=1
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://adelois.com/futureher/
    note: "Confirmed on official page (https://adelois.com/futureher/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://adelois.com/futureher/
    note: "Confirmed on official page (https://adelois.com/futureher/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://adelois.com/futureher/
    note: "Confirmed on official page (https://adelois.com/futureher/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://adelois.com/futureher/
    note: "Confirmed on official page (https://adelois.com/futureher/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: FutureHer Summit End of Year Networking Mixer (Luma) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://adelois.com/futureher/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://adelois.com/futureher/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://adelois.com/big-sister-services/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://adelois.com/futureher/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://adelois.com/futureher-summit-2026/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://adelois.com/futureher-mentorship/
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
contact_url: https://adelois.com/contact-us/
---

# FutureHer (Adelois Consulting)

## The spill

Filed from `registry/candidates.md` (CA-ON (Toronto), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [FutureHer page](https://adelois.com/futureher/), [summit page](https://adelois.com/futureher-summit-2026/) and [Luma event](https://luma.com/r0p8mavd), opened 2026-12-08 morning): "FutureHer is our hybrid world designed for girls across Canada who are interested in STEM." Three offers: FutureHer Guild, "A YEAR-ROUND STEM COMMUNITY", CAD 150 / year; 8-week FutureHer Mentorship Program, CAD 295 / program; FutureHer Summer Camp, July 2027, CAD 475 / summer. The summit page says it is "presented by Adelois Consulting x SheltHer" and "brings women in STEM, students, emerging professionals and allies together". **Event:** FutureHer Summit, End of Year Networking Mixer, Sat 5 Dec 2026, 4–9 PM ET, Oria on King, 220 King St W, Toronto; Early Bird $50 CAD, Late Bird $70 CAD; registration closed. SheltHer's own site (sheltherapp.com) describes a personal-safety app, not a community, so SheltHer is not added. **Scope question:** the program is for girls; the summit is pitched to women in STEM. Same question as BrainSTEM Alliance. **Shortlisted primary (Zoe, 2026-12-08):** girls' programs count, meaning programs where girls are the audience; FutureHer is treated the same as BrainSTEM Alliance. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- Hybrid STEM mentorship and hands-on workshops for girls; no pricing or dated events on page.
- Career stages (2026-12-29): FutureHer (Adelois Consulting) says "Our mentorship services are designed for girls and young women exploring STEM, university students" (`student`). Source: https://adelois.com/big-sister-services/
- Career stages (2026-12-29): FutureHer (Adelois Consulting) says "Our mentorship services are designed for girls and young women exploring STEM, university students, recent graduates" (`early-career`). Source: https://adelois.com/big-sister-services/
- Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state early-career.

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

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
