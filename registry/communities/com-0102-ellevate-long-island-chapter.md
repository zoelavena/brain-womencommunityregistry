---
id: com-0102
type: community
name: "Ellevate — Long Island Chapter"
url: https://ellevatenetwork.com/events/310207
org_type: chapter
regions: [US-NY]
cities: ["Garden City"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://ellevatenetwork.com/events
  - platform: own-site
    url: https://ellevatenetwork.com/events?categories_or_fulltext=%5B102679%5D
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ellevatenetwork.com/events/310207
    note: "Confirmed on official page (https://ellevatenetwork.com/events/310207) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-06
  url: https://ellevatenetwork.com/events/314860
  title: "Ellevate: 2026 in Review, 2027 in Focus"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: seen on Ellevate's chapter events list while tracing Ellevate New York (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://ellevatenetwork.com/events/310207
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://ellevatenetwork.com/events/310207
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://ellevatenetwork.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://ellevatenetwork.com/events/310207
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ellevatenetwork.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ellevatenetwork.com/events?categories_or_fulltext=%5B102679%5D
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
join_url: https://ellevatenetwork.com/signup
---

# Ellevate — Long Island Chapter

## The spill

Filed from `registry/candidates.md` (US (Garden City, Long Island, NY), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [event page](https://ellevatenetwork.com/events/310207) and [chapter events list](https://ellevatenetwork.com/events?categories_or_fulltext=%5B102681%2C108994%5D), opened 2026-12-22 morning): "Sip, Sparkle, Connect- Happy New Year!!", January 13, 2027, 6:00–8:00 PM EST, NOVITA, 860 Franklin Ave, Garden City, NY, a networking evening; "Hosted by: Long Island Chapter". Ellevate's homepage calls it a professional women's network. U: chapter page, cost. Not in the New York directory list.

Additional notes from backfill:
- Listed event 'Sip, Sparkle, Connect- Happy New Year!!' is January 13, 2027, outside the events window. Its tickets: Guest $35, Pro $15, Executive Free (currency not stated).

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

- From first-touch notes (unverified): chapter page, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
