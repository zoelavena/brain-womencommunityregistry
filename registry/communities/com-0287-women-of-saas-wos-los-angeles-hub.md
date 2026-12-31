---
id: com-0287
type: community
name: "Women of SaaS (WoS) — Los Angeles hub"
url: https://www.womenofsaas.com/
regions: [US-CA]
cities: ["Los Angeles and Pasadena hub"]
reach: international
format: in-person
cost_model: unverified
sectors: [tech, cross-industry]
focus_areas: [data-ai]
event_platforms:
  - platform: own-site
    url: https://www.womenofsaas.com/events
  - platform: Luma
    url: https://luma.com/womenofsaas
  - platform: Luma
    url: https://luma.com/user/womenofsaas
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenofsaas.com/
    note: "Confirmed on official page (https://www.womenofsaas.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pasadena women in tech event search (Luma \"Women of SaaS Los Angeles – Networking Mixer, Pasadena\") (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenofsaas.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenofsaas.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/055hjpur?utm_source=website
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womenofsaas.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenofsaas.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/womenofsaas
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
---

# Women of SaaS (WoS) — Los Angeles hub

## The spill

Filed from `registry/candidates.md` (US (Los Angeles and Pasadena hub; global network founded in Berlin), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womenofsaas.com/), [about](https://www.womenofsaas.com/about-us) and [events](https://www.womenofsaas.com/events) pages, opened 2026-12-23 morning through the page reader): "We are the leading global business network connecting brilliant women in the SaaS industry." "Hubs across 13 cities"; "+8000 women in SaaS". Launched in Berlin in 2022. Events list includes "Women of SaaS Los Angeles – AI, Talent, and the Future of Work", Tue, Oct 13 (2026), Industrious, and a San Francisco event on Nov 06. The [Luma event](https://luma.com/agp1h2b6) (opened) was a past mixer on Tuesday, July 28 (2026), at PlayLab Beauty, Pasadena, with "Women of SaaS LA hub leads". U: cost, next LA event. Borderline: founded outside Canada and the US, with US hubs.

Additional notes from backfill:
- Homepage shows no prices or dated events.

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

- From first-touch notes (unverified): cost, next LA event.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
