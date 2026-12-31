---
id: com-0071
type: community
name: "Bloom Society (PNW)"
url: https://www.bloomsocietypnw.com/
org_type: chapter
regions: [US-WA]
cities: [Ruston, Tacoma, "Pacific Northwest"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/bloomsocietypnw
  - https://www.facebook.com/bloomsocietypnw
event_platforms:
  - platform: own-site
    url: https://www.bloomsocietypnw.com/events-1
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.bloomsocietypnw.com/
    note: "Confirmed on official page (https://www.bloomsocietypnw.com/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-09
      title: "Bloom Society Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/bloom-society-sisterhood-gathering-1
      city: Ruston
    - date: 2026-11-10
      title: "November Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/november-sisterhood-gathering
      city: Tacoma
    - date: 2026-12-08
      title: "December Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/december-sisterhood-gathering
      city: Tacoma
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tacoma women in business search; Bloom Society Sisterhood Gathering, Tue 8 Dec 2026, 6–8pm, Cooper's Food and Drink, Tacoma (AllEvents, search only) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.bloomsocietypnw.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/event-details/bloom-society-sisterhood-gathering-1
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/event-details/november-sisterhood-gathering
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/event-details/december-sisterhood-gathering
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/events-1
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.bloomsocietypnw.com/event-details/december-sisterhood-gathering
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
join_url: https://www.bloomsocietypnw.com/membership-info
contact_url: https://www.bloomsocietypnw.com/contact
newsletter_url: https://www.bloomsocietypnw.com/subscribe
---

# Bloom Society (PNW)

## The spill

Filed from `registry/candidates.md` (US (Tacoma; Pacific Northwest), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [about page](https://www.bloomsocietypnw.com/about), opened 2026-12-13 morning): "a Sisterhood built around genuine connection, meaningful relationships, and women choosing to show up for one another"; the founder started it after leading a chapter of another women's networking group until 2020; a membership and a "Start a Chapter" path. From the AllEvents excerpt only (U): meetings for "Women 21+" including business owners and professionals. A women's business community. U: cost, number of chapters.

Additional notes from backfill:
- A "Load More" control suggests more events may be listed.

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

- From first-touch notes (unverified): cost, number of chapters.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
