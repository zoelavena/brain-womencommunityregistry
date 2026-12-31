---
id: com-0060
type: community
name: "AWIS-PHL (Association for Women in Science, Philadelphia chapter)"
url: https://awisphl.org/
org_type: chapter
regions: [US-PA]
cities: [Philadelphia]
reach: local
format: hybrid
cost_model: unverified
career_stages: [early-career, mid-career, career-changer]
top_career_stage: mid-career
sectors: [stem]
focus_areas: [science-research]
socials:
  - https://www.linkedin.com/company/awis-phl/
  - https://www.facebook.com/AWISPHL/
  - https://www.instagram.com/awisphl/
event_platforms:
  - platform: own-site
    url: https://awisphl.org/what-we-do/2026-2027-events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://awisphl.org/
    note: "Confirmed on official page (https://awisphl.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://awisphl.org/
    note: "Confirmed on official page (https://awisphl.org/) on 2026-12-31."
events_12m:
  count: 4
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-09-22
      title: "Converge, Connect and Create a Career"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-10-12
      title: "Hispanic Heritage Month"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-11-15
      title: "Walk and Talk"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-12-01
      title: "AWIS-PHL STEM Connections – Networking with Merck"
      url: https://awisphl.org/what-we-do/2026-2027-events/
next_event:
  date: 2027-01-13
  url: https://awisphl.org/what-we-do/2026-2027-events/
  title: "Career Growth in a Tough Market – Beyond the Resume: Building Your Network, Brand, and Career Opportunities"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Philadelphia girls STEM program search (AWIS-PHL outreach page) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://awisphl.org/what-we-do/2026-2027-events/
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://awisphl.org/
    kind: official-site
    accessed: 2026-12-28
    supports: [socials]
    verified_by: assistant
  - url: https://awisphl.org/about-us/join/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://awisphl.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://awisphl.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://awisphl.org/what-we-do/2026-2027-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://awisphl.org/what-we-do/past-events/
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
join_url: https://awisphl.org/about-us/join/
---

# AWIS-PHL (Association for Women in Science, Philadelphia chapter)

## The spill

Filed from `registry/candidates.md` (US (Philadelphia), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [homepage](https://awisphl.org/), [2026-2027 events](https://awisphl.org/what-we-do/2026-2027-events/) and [join](https://awisphl.org/about-us/join/), opened 2026-12-28 morning): "AWIS-PHL, the Philadelphia Chapter of AWIS". Mentoring Circles, awards, outreach. Events listed: Sept 22, 2026; Oct 12, 2026; Nov 15, 2026; Dec 1, 2026; Career Growth in a Tough Market, Jan 13, 2027, 5pm via Zoom. Join page repeats national dues as of June 30, 2021: Full Membership $149, early career $59, students $35. Likely chapter of AWIS.

Additional notes from backfill:
- Likely chapter of AWIS. Oct 12 event is at KRB Auditorium, University of PA. Jan 13, 2027 event is via Zoom, so no city. Join page repeats national dues as of June 30, 2021: Full Membership $149, early career $59, students $35. Currency and billing period are not stated, so price_tiers are omitted.
- Career stages (2026-12-29): AWIS-PHL (Association for Women in Science, Philadelphia chapter) says "dues levels for early career professionals ($59) and students ($35)." (`early-career`). Source: https://awisphl.org/about-us/join/
- Career stages (2026-12-29): AWIS-PHL (Association for Women in Science, Philadelphia chapter) says "The presentation is designed for alumni, early- and mid-career professionals" (`mid-career`). Source: https://awisphl.org/
- Career stages (2026-12-29): AWIS-PHL (Association for Women in Science, Philadelphia chapter) says "The presentation is designed for alumni, early- and mid-career professionals, career changers" (`career-changer`). Source: https://awisphl.org/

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
