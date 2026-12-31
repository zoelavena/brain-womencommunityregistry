---
id: com-0104
type: community
name: "Evanston Chamber of Commerce — Women in Business"
url: https://www.evchamber.com/
regions: [US-IL]
cities: ["Evanston and the North Shore"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Evanston women in business search; Women in Business: She Leads It, Thu 5 Nov 2026, 11:30am–1:30pm, The Aux, Evanston, and Pink, Purpose & Possibilities, Wed 28 Oct 2026, 12–2pm, Woman's Club of Wilmette (the chamber's own newsletter on Mailchimp, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.evchamber.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Evanston Chamber of Commerce — Women in Business

## The spill

Filed from `registry/candidates.md` (US (Evanston and the North Shore, Illinois), found 2026-12-16) during the December 2026 candidate clean-up.

V (the chamber's own [newsletter "Women in Business: Two Opportunities to Connect"](https://mailchi.mp/evchamber/2026-10-23-women-in-business), opened 2026-12-16 morning): "Two Women in Business events are coming up, with two opportunities to expand your network, meet women from across the region, and hear from local leaders." She Leads It was a panel conversation moderated by a search-firm CEO; Pink, Purpose & Possibilities was "a special multi-Chamber celebration of women in business". The chamber's own site evchamber.com is script-only on plain fetch; opened in the browser later the same morning, the homepage loaded ("350+ member businesses") but no Women in Business page or link was found in its Programs and Events menu. Chamber-run women's network, primary (Zoe 2026-12-09). U: whether it is a standing group or an event series, cost.

Additional notes from backfill:
- Homepage does not mention Women in Business. It describes a monthly Coffee & Connections series for 2027; no prices shown.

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

- Left unverified on 2026-12-31: official site (https://www.evchamber.com/) is JS-rendered and returned no readable text without a browser.
- From first-touch notes (unverified): whether it is a standing group or an event series, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
