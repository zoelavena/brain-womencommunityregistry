---
id: com-0288
type: community
name: "Women R.I.S.E. (Women Rising In Success & Entrepreneurship)"
url: https://www.womenrise.co/
regions: [US-CO]
cities: [Boulder]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/women.r.i.s.e
  - https://www.facebook.com/groups/1775947259504512
event_platforms:
  - platform: own-site
    url: https://www.womenrise.co/events
offers:
  - type: networking-events
    claim: "Monthly mingle"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenrise.co/
    note: "Confirmed on official page (https://www.womenrise.co/) on 2026-12-31."
  - type: networking-events
    claim: "Weekly coworking hour"
    delivered: verified
    schedule:
      frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenrise.co/
    note: "Confirmed on official page (https://www.womenrise.co/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boulder women entrepreneurs search; Women R.I.S.E. Networking + Community Event for Entrepreneurs, 5 Jan 2027, 2100 Central Ave, Boulder (AllEvents listing, search only) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenrise.co/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenrise.co/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womenrise.co/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.womenrise.co/events
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.womenrise.co/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenrise.co/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenrise.co/aboutwomenrise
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
contact_url: https://www.womenrise.co/contact
---

# Women R.I.S.E. (Women Rising In Success & Entrepreneurship)

## The spill

Filed from `registry/candidates.md` (US (Boulder), found 2026-12-14) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womenrise.co/), opened 2026-12-14 morning): "Boulder's fastest growing networking community committed to uplifting women founders and business creators—whether you're just beginning or scaling up". Women's business, primary unless volunteer-run (not stated). U: cost, schedule.

Additional notes from backfill:
- Career stages (2026-12-29): Women R.I.S.E. (Women Rising In Success & Entrepreneurship) says "It’s Community, Connection & Experiences Designed for Women Entrepreneurs." (`founder`). Source: https://www.womenrise.co/events

Logo on file: `registry/logos/women-rise-women-rising-in-success-and-entrepreneurship.png`.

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

- From first-touch notes (unverified): cost, schedule.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
