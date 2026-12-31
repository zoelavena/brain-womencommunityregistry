---
id: com-0220
type: community
name: "Steel City UX Ladies"
url: https://steelcityuxladies.com/
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: in-person
cost_model: free
career_stages: [student, early-career]
top_career_stage: early-career
sectors: [tech]
focus_areas: [design-ux]
access:
  join_route: open
event_platforms:
  - platform: own-site
    url: https://steelcityuxladies.com/events
  - platform: Luma
    url: https://luma.com/1eb0llqm
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://steelcityuxladies.com/events
    note: "Confirmed on official page (https://steelcityuxladies.com/events) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://steelcityuxladies.com/events
    note: "Confirmed on official page (https://steelcityuxladies.com/events) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://steelcityuxladies.com/
    note: "Confirmed on official page (https://steelcityuxladies.com/) on 2026-12-31."
events_12m:
  count: 5
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-02-18
      title: "I ❤️ UX Crafts & Networking"
      url: https://steelcityuxladies.com/events
    - date: 2026-07-08
      title: "What Working Dogs Teach Us About UX"
      url: https://steelcityuxladies.com/events
    - date: 2026-08-26
      title: "SCUXL UX Office Hours"
      url: https://steelcityuxladies.com/events
    - date: 2026-09-19
      title: "Figma Make Workshop - SCUXL x UXA"
      url: https://steelcityuxladies.com/events
      city: Pittsburgh
    - date: 2026-10-17
      title: "Annual Monster Pumpkins Meet Up"
      url: https://steelcityuxladies.com/events
      city: Pittsburgh
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh women in UX and analytics event search (I ❤️ UX Crafts & Networking, 18 Feb 2026) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://steelcityuxladies.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://steelcityuxladies.com/about
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://steelcityuxladies.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://steelcityuxladies.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/1eb0llqm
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
join_url: https://steelcityuxladies.com/membership
contact_url: https://steelcityuxladies.com/contact
---

# Steel City UX Ladies

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh), found 2026-12-29) during the December 2026 candidate clean-up.

V ([homepage](https://steelcityuxladies.com/), [about](https://steelcityuxladies.com/about), [membership](https://steelcityuxladies.com/membership) and [events](https://steelcityuxladies.com/events); opened 2026-12-29 morning): inclusive UX community supporting women at all career stages through education, professional growth and networking; open to anyone interested in user experience. Workshops, mentorship pairings, portfolio and resume reviews, social events. Membership is free. No parent organization stated.

Additional notes from backfill:
- Membership is free; the membership page links to a cancellation page. The community supports women at all career stages. Another listed event, on 5 May 2026, has a speaker's name in its title and is left out. A November 2026 UX Thanksgiving listing spans 1–30 Nov 2026 with details to come; it is left out because no single event day is stated. No upcoming dated event was visible. No social account links found on the pages read.
- Career stages (2026-12-29): Steel City UX Ladies says "Are you a college student, looking for some career advice?" (`student`). Source: https://steelcityuxladies.com/about
- Career stages (2026-12-29): Steel City UX Ladies says "are you a new graduate, looking for an introduction for a job you’ve been eyeing?" (`early-career`). Source: https://steelcityuxladies.com/about

Logo on file: `registry/logos/steel-city-ux-ladies.png`.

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
