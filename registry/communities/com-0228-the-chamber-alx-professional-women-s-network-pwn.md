---
id: com-0228
type: community
name: "The Chamber ALX — Professional Women's Network (PWN)"
url: https://thechamberalx.com/program/professional-womens-network
regions: [US-VA]
cities: [Alexandria]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Coffee & Connections, member ticket"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Coffee & Connections, prospective member ticket"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Currency not stated"
    basis: claimed
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://thechamberalx.com/programs-events
offers:
  - type: networking-events
    claim: "Coffee & Connections"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamberalx.com/program/professional-womens-network
    note: "Confirmed on official page (https://thechamberalx.com/program/professional-womens-network) on 2026-12-31."
  - type: leadership-program
    claim: "Women's Leadership Forum (every March)"
    delivered: partial
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamberalx.com/program/professional-womens-network
    note: "Mentioned briefly on https://thechamberalx.com/program/professional-womens-network on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Year-end celebration"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thechamberalx.com/program/professional-womens-network
    note: "Confirmed on official page (https://thechamberalx.com/program/professional-womens-network) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-28
  city: Alexandria
  url: https://web.alexchamber.com/events/The-Chamber-ALX-s-Professional-Women-s-Network-January-Coffee-Connections-9232/details
  title: "COFFEE & CONNECTIONS"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Alexandria Chamber women's network search; The Chamber ALX Professional Women's Network July Coffee & Connections (chamber newsletter, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://thechamberalx.com/program/professional-womens-network
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://thechamberalx.com/program/professional-womens-network
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://thechamberalx.com/program/professional-womens-network
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thechamberalx.com/programs-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thechamberalx.com/event/perfect-pairings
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
join_url: https://thechamberalx.com/membership
---

# The Chamber ALX — Professional Women's Network (PWN)

## The spill

Filed from `registry/candidates.md` (US (Alexandria, Virginia), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [PWN page](https://thechamberalx.com/program/professional-womens-network) and [programs and events page](https://thechamberalx.com/programs-events), opened 2026-12-16 morning): "a dynamic women's group within the Alexandria Chamber of Commerce designed to foster networking, educational opportunities and support among the area's professional women." "Each quarter PWN hosts Coffee & Connections, an hour-long (8:30am-9:30am) morning networking and educational event"; next one Thu 28 Jan 2027, Member Ticket $25.00, Prospective Member Ticket $35.00. Every March, "The Women's Leadership Forum ... brings together over 200 women (and men)"; year-end celebration "An Evening of Perfect Pairings". Chamber-run women's network, primary (Zoe 2026-12-09).

Additional notes from backfill:
- The listed Coffee & Connections is January 28, 2027, outside the events window.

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

- **Regions:** now `[US-VA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
