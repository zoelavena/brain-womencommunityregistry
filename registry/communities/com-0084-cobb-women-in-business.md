---
id: com-0084
type: community
name: "Cobb Women in Business"
url: https://cobbwomen.com/
regions: [US-GA]
cities: [Marietta, Smyrna, Austell]
reach: provincial-state
format: in-person
cost_model: paid
price_tiers:
  - name: "Networking meeting ticket"
    kind: event-ticket
    amount: 18
    period: per-event
    includes: "Marietta, Smyrna, Roswell and Austell networking; currency not stated"
    basis: claimed
  - name: "Growth Group - Online Networking ticket"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Content Creation Day ticket"
    kind: event-ticket
    amount: 97
    period: per-event
    includes: "Currency not stated"
    basis: claimed
cost_terms:
  refund_note: "Meeting cancellations requested 48 hours ahead receive a credit valid for 180 days; send the cancellation request to the organization. No refunds less than 2 days before the meeting."
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  waitlist: sometimes
socials:
  - https://www.facebook.com/groups/cobbwomen
  - https://www.facebook.com/groups/406252262049548
  - https://www.instagram.com/cobbwomen
event_platforms:
  - platform: own-site
    url: https://cobbwomen.com/all-events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cobbwomen.com/
    note: "Confirmed on official page (https://cobbwomen.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-11
  city: Marietta
  url: https://cobbwomen.com/event/marietta-2027-01/
  title: "Marietta Networking"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women's business networking search (homepage in results) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://cobbwomen.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://cobbwomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event, cost_terms]
    verified_by: assistant
  - url: https://cobbwomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://cobbwomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cobbwomen.com/all-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cobbwomen.com/events/list/?shortcode=4ad4da5c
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
join_url: https://cobbwomen.com/membership/
---

# Cobb Women in Business

## The spill

Filed from `registry/candidates.md` (US (Cobb County, Georgia: Roswell, Smyrna, Austell, Marietta), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://cobbwomen.com/), opened 2026-12-15): "a women's open networking group with chapters meeting in Roswell, Smyrna, Austell, and Marietta"; meetings Smyrna 2nd Tuesday, Roswell 2nd Thursday, Marietta 3rd Tuesday; "Our goal is not to sell to attendees"; a "networking assignment" pairing after each meeting. Women's business, primary. U: cost, whether volunteer-run (tertiary if so).

Additional notes from backfill:
- Listed events are in January 2027, outside the events window. Insider members get a meeting discount and priority registration; non-members register from the 1st of the month. Page says "Occasionally, we do fill up and have to start a waitlist."

Logo on file: `registry/logos/cobb-women-in-business.svg`.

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

- From first-touch notes (unverified): cost, whether volunteer-run (tertiary if so).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
