---
id: com-0177
type: community
name: "NEWofMarin (Networking Entrepreneurial Women of Marin)"
url: https://www.newofmarin.com/
regions: [US-CA]
cities: [Novato]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/NewofMarin
  - https://www.linkedin.com/company/newofmarin/
  - https://www.youtube.com/@newofmarin7323
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.newofmarin.com/
    note: "Confirmed on official page (https://www.newofmarin.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Marin women entrepreneurs networking group search (found 2026-12-21; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.newofmarin.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.newofmarin.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.newofmarin.com/about
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.newofmarin.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.newofmarin.com/join
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.newofmarin.com/about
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
join_url: https://www.newofmarin.com/join
newsletter_url: https://mailchi.mp/newofmarin/newsletter-opt-in
---

# NEWofMarin (Networking Entrepreneurial Women of Marin)

## The spill

Filed from `registry/candidates.md` (US (Novato, Marin County, CA), found 2026-12-21) during the December 2026 candidate clean-up.

V (official [homepage](https://www.newofmarin.com/), [about](https://www.newofmarin.com/about) and [join](https://www.newofmarin.com/join) pages, opened 2026-12-21 morning): "NEWofMarin supports the business growth of its members through networking and education." Monthly networking dinner meeting "On the second Tuesday of each month" at Homeward Bound's Gilardi Training Center, Novato, with a speaker; guests may attend twice before joining. Dinner "cost is $55 members/$58 non-members", early bird $49/$52. "Your $175 membership fee". Upcoming Networking Dinners: January 12, 2027, February 9, 2027, March 9, 2027, April 13, 2027. January speaker named.

Additional notes from backfill:
- Listed meetings are in January through April 2027, outside the events window. 'Early Bird Pricing Ends One Week Before the Event' is shown without an amount.
- Career stages (2026-12-29): NEWofMarin (Networking Entrepreneurial Women of Marin) says "Whether you are an established business owner or just starting up" (`founder`). Source: https://www.newofmarin.com/about

Logo on file: `registry/logos/newofmarin-networking-entrepreneurial-women-of-marin.png`.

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
