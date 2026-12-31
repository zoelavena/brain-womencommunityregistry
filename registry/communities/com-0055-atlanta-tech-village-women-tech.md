---
id: com-0055
type: community
name: "Atlanta Tech Village — Women + Tech"
url: https://atlantatechvillage.com/programs/women-and-tech
regions: [US-GA]
cities: [Atlanta]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [tech, cross-industry]
focus_areas: [tech-entrepreneurship]
event_platforms:
  - platform: own-site
    url: https://atlantatechvillage.com/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://atlantatechvillage.com/programs/women-and-tech
    note: "Confirmed on official page (https://atlantatechvillage.com/programs/women-and-tech) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-19
  url: https://atlantatechvillage.com/events/pitch-practice-atv-sylvan-20270119
  title: "Pitch Practice- ATV Sylvan"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women in data, product and founders search; Women + Tech Meetup, Wed 11 Nov 2026, 12–1:30pm, Atlanta Tech Village (ATV event page, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://atlantatechvillage.com/programs/women-and-tech
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://atlantatechvillage.com/programs/women-and-tech
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://atlantatechvillage.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://atlantatechvillage.com/programs/women-and-tech
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://atlantatechvillage.com/programs/women-and-tech
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://atlantatechvillage.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://atlantatechvillage.com/host-event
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
org_type: chapter
who_can_join: women-focused-open-to-all
contact_url: https://atlantatechvillage.com/contact
newsletter_url: https://atlantatechvillage.us7.list-manage.com/subscribe?u=ce79498ce51c5fa38eca2a6e9&amp;id=5c591a2f3a
---

# Atlanta Tech Village — Women + Tech

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [program page](https://atlantatechvillage.com/programs/women-and-tech) and [event page](https://atlantatechvillage.com/events/women-tech-meetup-20261111), opened 2026-12-16 morning): "Meetups For Women Entrepreneurs in Atlanta"; "Women + Tech exists to spotlight, support, and champion the women building here, and everyone who wants to be part of that is welcome in the room." The event page lists the 2026 Women + Tech Meetup series, "once-a-month gatherings", January to December. The program page showed "No upcoming events related to this program." A program of a startup hub. Borderline: program inside a larger organization (open question). U: cost.

Additional notes from backfill:
- Page says "No upcoming events related to this program." Village membership is by application ("Apply for Membership"); no price shown.
- Career stages (2026-12-29): Atlanta Tech Village — Women + Tech says "Support for women entrepreneurs in Atlanta with mentorship, community, and opportunities in tech. Connecting women in tech across Atlanta." (`founder`). Source: https://atlantatechvillage.com/programs/women-and-tech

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
