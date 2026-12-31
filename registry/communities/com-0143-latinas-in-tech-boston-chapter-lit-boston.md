---
id: com-0143
type: community
name: "Latinas in Tech — Boston chapter (LiT Boston)"
url: https://latinasintech.org/chapter/boston
org_type: chapter
regions: [US-MA]
cities: [Boston, Cambridge]
reach: local
format: in-person
cost_model: unverified
audience_focus: [latin-identified]
sectors: [tech]
focus_areas: [tech-leadership]
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston Latinas in tech search; Un Año de Impacto: LiT Boston's End-of-Year Brunch, Sat 5 Dec 2026, 11am–1pm, Microsoft NERD Center, Cambridge ([event page](https://latinasintech.org/events/lit-bostons-eoy-brunch), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://latinasintech.org/chapter/boston
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Latinas in Tech — Boston chapter (LiT Boston)

## The spill

Filed from `registry/candidates.md` (US (Boston; Cambridge), found 2026-12-13) during the December 2026 candidate clean-up.

V (official chapter and event pages, opened 2026-12-13 morning, through a page reader; plain fetch got an empty page): "part of the Boston community since early 2020"; it "brings together Latinas and allies in tech to connect, support one another, and create opportunities for growth and leadership"; brunch tickets "$25 Early Bird", "$30 Regular". An Eventbrite excerpt says the chapter is "volunteer-run" (U). Same network as the NYC, Utah and Seattle rows.

Additional notes from backfill:
- Chapter says to follow LinkedIn and Instagram for upcoming events; those were not opened.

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

- Left unverified on 2026-12-31: official site (https://latinasintech.org/chapter/boston) is JS-rendered and returned no readable text without a browser.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.
