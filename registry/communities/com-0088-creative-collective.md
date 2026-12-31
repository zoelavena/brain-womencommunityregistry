---
id: com-0088
type: community
name: "Creative Collective"
url: https://creativecollectiveatx.com/
regions: [US-TX]
cities: [Austin]
reach: local
format: in-person
cost_model: membership
career_stages: [founder]
sectors: [tech]
focus_areas: [data-ai, tech-entrepreneurship]
socials:
  - https://www.instagram.com/creativecollectiveatx
event_platforms:
  - platform: Luma
    url: https://luma.com/creativecollectiveatx
  - platform: own-site
    url: https://creativecollectiveatx.com/events
  - platform: "Google Calendar"
    url: https://calendar.google.com/calendar/appointments/schedules/AcZssZ1EoU-ZedexmH7QME-lhC-lM4DyNvzhMpDQz_19_WX-vUS7yKlKInnzuAmP04M5cqozsuSMzht6
offers:
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/creativecollectiveatx
    note: "Confirmed on official page (https://luma.com/creativecollectiveatx) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://creativecollectiveatx.com/
    note: "Confirmed on official page (https://creativecollectiveatx.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://creativecollectiveatx.com/
    note: "Confirmed on official page (https://creativecollectiveatx.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-04
  city: Austin
  url: https://luma.com/m5aflk41
  title: "Community Coworking"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin women founders search on Luma; Female Founder Night, Wed 16 Dec 2026, 6–8:30pm, Creative Collective, 2505-A E 6th St, Austin (Luma, opened) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://creativecollectiveatx.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/membership
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/creativecollectiveatx
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/creativecollectiveatx
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://creativecollectiveatx.com/membership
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
price: 750
price_period: year
price_notes: "Observed on 2026-12-31 (https://creativecollectiveatx.com/): \"$750 / year\" (currency not explicitly labeled on page)."
join_url: https://creativecollectiveatx.com/membership
---

# Creative Collective

## The spill

Filed from `registry/candidates.md` (US (Austin), found 2026-12-19) during the December 2026 candidate clean-up.

V (community-run [Luma event page](https://luma.com/rkl54c2x), and official [homepage](https://creativecollectiveatx.com/) and [membership](https://creativecollectiveatx.com/membership) pages, opened 2026-12-19 morning): "The female founder house for women building thriving businesses"; "a home base for women building purpose-driven businesses"; workshops, speaker panels, coworking. Luma: "Austin's Female Founder House"; Female Founder Night free for members, $35 early bird or $45 general for non-members. Membership: weekly in-person coworking and workshops (from AI to Speaker Lab), monthly Business Mastermind, Founder Hours and a bigger gathering like Female Founder Night; annual membership "12 months for $1,490", "50% off for a limited time! That's the full year for $745!" U: whether the discount still applies. Borderline: a membership and coworking space that calls itself a community.

Additional notes from backfill:
- Page describes a community space and events calendar for women founders; no prices or dated events shown.
- Career stages (2026-12-29): Creative Collective says "A Supportive community & home base for female founders" (`founder`). Source: https://creativecollectiveatx.com/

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

- From first-touch notes (unverified): whether the discount still applies.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
