---
id: com-0197
type: community
name: REFACTR.TECH
url: https://refactr.tech/
regions: [US-GA]
cities: [Atlanta]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.youtube.com/@refactrtech
  - https://www.linkedin.com/company/refactr-tech/
  - https://bsky.app/profile/refactr.tech
  - https://www.instagram.com/refactrtech
event_platforms:
  - platform: own-site
    url: https://refactr.tech/events
  - platform: Meetup
    url: https://www.meetup.com/refactr-tech/
  - platform: Meetup
    url: https://www.meetup.com/atlantajavascript
  - platform: Meetup
    url: https://www.meetup.com/react-atl
  - platform: Luma
    url: https://luma.com/user/REFACTR_TECH
offers:
  - type: networking-events
    claim: "Monthly meetups"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://refactr.tech/
    note: "Confirmed on official page (https://refactr.tech/) on 2026-12-31."
  - type: workshops
    claim: "Monthly code-reading session"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://refactr.tech/
    note: "Confirmed on official page (https://refactr.tech/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-12
  city: Atlanta
  url: https://luma.com/2jr7ic52
  title: "Building AI Agents You Can Trust"
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: WWCode legacy list (gravitytrope/wwcode-legacygroups), Women Who Code Atlanta spinoff; also folkswhocode/awesome-diversity (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://refactr.tech/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://refactr.tech/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/2jr7ic52
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://refactr.tech/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://refactr.tech/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://refactr.tech/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/REFACTR_TECH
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
join_url: https://refactr.tech/discord
newsletter_url: https://refactr.tech/subscribe
---

# REFACTR.TECH

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://refactr.tech/), opened 2026-12-24): "Building Atlanta's tech community since 2018"; "A year-round community of engineers, technologists, and the curious-adjacent"; meetups, a Code Reading Club, career panels and socials, plus Discord; upcoming events listed for 12, 16 and 26 Jan 2027; "2,000+ Community Members". U: cost. Borderline: the homepage describes a general Atlanta tech community and does not say it centres women, although the legacy list names it as the Women Who Code Atlanta spinoff.

Additional notes from backfill:
- Listed events are in January 2027, outside the events window.

Logo on file: `registry/logos/refactrtech.png`.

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
