---
id: com-0115
type: community
name: "Georgetown Chamber — Women in Business Alliance (Georgetown, Texas)"
url: https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672
regions: [US-TX]
cities: [Georgetown, Austin]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: networking-events
    claim: "Women in Business Alliance meeting (second Thursday of each month)"
    delivered: unchecked
    schedule:
      frequency: monthly
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-10
      title: "Women In Business Alliance - Dec 10, 2026"
      url: https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Georgetown, Texas women business owners search; \"Favorite Things\" gift exchange, Thu 10 Dec 2026, 10–11am CST, Georgetown Chamber of Commerce, 1 Chamber Way ([event page](https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672), opened) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Georgetown Chamber — Women in Business Alliance (Georgetown, Texas)

## The spill

Filed from `registry/candidates.md` (US (Georgetown, Texas; Austin metro), found 2026-12-14) during the December 2026 candidate clean-up.

V (the chamber's event page, opened 2026-12-14 morning): "an exclusive, members-only program designed for Chamber members who want to grow professionally while building lasting relationships with other women in business"; meets "the second Thursday of each month"; "a member-only benefit for Chamber members". A chamber-run women's network, so primary (Zoe, 2026-12-09). U: chamber membership cost.

Additional notes from backfill:
- Page calls it "an exclusive, members-only program" for Chamber members. Fees/Admission gives no amount; attendees were asked to bring a wrapped gift valued at $25 for the gift exchange (currency not stated).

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

- Skipped on 2026-12-31: official site returned HTTP 403 (automated access restricted/blocked).
- From first-touch notes (unverified): chamber membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
