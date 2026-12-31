---
id: com-0223
type: community
name: "Table Stakes Media"
url: https://tablestakesmedia.com/
regions: [US-NY]
cities: ["New York City"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, tech-leadership]
event_platforms:
  - platform: own-site
    url: https://tablestakesmedia.com/events
  - platform: Luma
    url: https://luma.com/tablestakes
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://tablestakesmedia.com/
    note: "Confirmed on official page (https://tablestakesmedia.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-28
      title: "AI Table Stakes: Women's Executive Dinner"
      url: https://tablestakesmedia.com/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: co-host of Ctrl + Art + Celebrate: Women in AI Holiday Party, Thu 17 Dec 2026, New York (Luma page and aggregator listing) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://tablestakesmedia.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://tablestakesmedia.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://tablestakesmedia.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://tablestakesmedia.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://tablestakesmedia.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/tablestakes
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

# Table Stakes Media

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://tablestakesmedia.com/), [about](https://tablestakesmedia.com/about) and [events](https://tablestakesmedia.com/events), opened 2026-12-17 morning): "a media and education platform at the intersection of AI education, marketing leadership, and intentional community building, with a focus on bringing more women to the forefront of tech and innovation"; "AI Table Stakes: Women's Executive Dinner, October 28, 2026"; its events page is the "AI Table Stakes Event Calendar", "A curated calendar of New York City events we recommend for women". Founded by one person. Borderline: a media platform that hosts dinners, and a calendar of other communities' events. U: membership, cost.

Logo on file: `registry/logos/table-stakes-media.png`.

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

- From first-touch notes (unverified): membership, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
