---
id: com-0103
type: community
name: "Entreprenista (Entreprenista League)"
url: https://www.entreprenista.com/
regions: [US]
cities: [Atlanta]
reach: national
format: hybrid
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/entreprenistas
  - https://www.facebook.com/entreprenistas
  - https://www.tiktok.com/@entreprenista
  - https://www.youtube.com/@entreprenistas
  - https://www.linkedin.com/company/entreprenistas/
  - https://www.twitter.com/2entreprenistas
event_platforms:
  - platform: own-site
    url: https://www.entreprenista.com/events
  - platform: Luma
    url: https://luma.com/user/entreprenista
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.entreprenista.com/
    note: "Confirmed on official page (https://www.entreprenista.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.entreprenista.com/
    note: "Confirmed on official page (https://www.entreprenista.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  city: Atlanta
  url: https://luma.com/xkozj06l
  title: "Local Meetup in Atlanta, GA!"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC women founders Luma search; Washington, DC - Entreprenista x Maman (community-run Luma page, opened; past, date not shown) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.entreprenista.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.entreprenista.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/xkozj06l
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.entreprenista.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.entreprenista.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.entreprenista.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.entreprenista.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/entreprenista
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
who_can_join: women-focused-open-to-all
join_url: https://www.entreprenista.com/tel-start
contact_url: https://www.entreprenista.com/contact-us
---

# Entreprenista (Entreprenista League)

## The spill

Filed from `registry/candidates.md` (US (national; local meetups incl. Washington DC), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://www.entreprenista.com/) and [League page](https://entreprenista.com/tel-start), and the [Luma page](https://luma.com/lzjpdnxc), opened 2026-12-16 morning): "The community that will give you access to all of the resources you will need to grow at every stage of business"; "4500+ members of the Entreprenista League"; "2+ virtual networking events a month"; "8+ educational workshops a month"; "Join in-person meetups in a city near you"; "Local Member Meetups ... all across the US + Canada"; "Since 2021". The DC Luma page: "a thriving community of 3,700+ women founders" and "Local Meetups are one of the many ways our members bring the community to life in their own cities." Upcoming on the homepage: The Power of Negotiation (16 Dec 2026), Entreprenista Holiday Party (17 Dec 2026). Paid membership company; price not stated on the pages read. Borderline: same question as FemCity. U: membership price, headquarters city.

Additional notes from backfill:
- Upcoming events listed are in January 2027, outside the events window. No prices shown.
- Career stages (2026-12-29): Entreprenista (Entreprenista League) says "Entreprenista is a supportive network for women founders offering community" (`founder`). Source: https://www.entreprenista.com/

Logo on file: `registry/logos/entreprenista-entreprenista-league.svg`.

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

- From first-touch notes (unverified): membership price, headquarters city.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
