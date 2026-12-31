---
id: com-0073
type: community
name: "Boulder Chamber — Business Women's Leadership Group (BWLG)"
url: https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website
regions: [US-CO]
cities: [Boulder]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "BWLG Women's Night of Connection, members"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free for members"
    basis: claimed
  - name: "BWLG Women's Night of Connection, non-members"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Vendor table"
    kind: add-on
    amount: 250
    period: per-event
    includes: "2 attendee tickets included; currency not stated"
    basis: claimed
sectors: [cross-industry]
focus_areas: [tech-leadership]
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "BWLG Women's Night of Connection 2026"
      url: https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boulder Chamber women's network search; BWLG Women's Night of Connection, Wed 2 Dec 2026, 5:30–7pm, Junkyard Social Club Boulder, 2525 Frontier Ave (event page, opened) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Boulder Chamber — Business Women's Leadership Group (BWLG)

## The spill

Filed from `registry/candidates.md` (US (Boulder), found 2026-12-14) during the December 2026 candidate clean-up.

V (the chamber's event page, opened 2026-12-14 morning): cost "Free for members, $35 for non-members"; vendor tables $250 with two tickets. Chamber-run, so primary (Zoe, 2026-12-09). U: the group's own page, regular schedule.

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
- From first-touch notes (unverified): the group's own page, regular schedule.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
