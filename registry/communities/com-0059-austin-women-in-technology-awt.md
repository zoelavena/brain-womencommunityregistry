---
id: com-0059
type: community
name: "Austin Women in Technology (AWT)"
url: https://awtaustin.org/
regions: [US-TX]
cities: [Austin]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [tech-leadership]
socials:
  - https://www.facebook.com/austinwomenintechnology
  - https://www.linkedin.com/company/austinwomenintechnology/
  - https://www.youtube.com/@austinwomenintechnology9862
  - https://www.instagram.com/atxwomenintech
event_platforms:
  - platform: own-site
    url: https://awtaustin.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://awtaustin.org/
    note: "Confirmed on official page (https://awtaustin.org/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://awtaustin.org/
    note: "Confirmed on official page (https://awtaustin.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://awtaustin.org/
    note: "Confirmed on official page (https://awtaustin.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-26
  city: Austin
  url: https://awtaustin.org/event-6969395
  title: "January Tactic Tuesday"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin women in tech search; December Holiday Mixer, Tue 8 Dec 2026, 5:30–8pm, 219 W 4th St ([event page](https://awtaustin.org/event-6896840), opened); January event \"Who's Austin Hiring 2027\" (homepage) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://awtaustin.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://awtaustin.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://awtaustin.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://awtaustin.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://awtaustin.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://awtaustin.org/community-events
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
join_url: https://awtaustin.org/membership
newsletter_url: https://awtaustin.org/email-subscribe
---

# Austin Women in Technology (AWT)

## The spill

Filed from `registry/candidates.md` (US (Austin), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://awtaustin.org/) and event page, opened 2026-12-13 morning): membership, mentoring workshops, and leadership roles for members; "All Austin Women in Technology fundraisers and events benefit the local Austin chapters of GirlStart & Dress for Success"; event sponsorship "starting as low as $250". U: membership cost.

Additional notes from backfill:
- Upcoming events listed are in January 2027, outside the events window. No prices shown.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
