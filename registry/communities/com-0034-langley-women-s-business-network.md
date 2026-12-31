---
id: com-0034
type: community
name: "Langley Women's Business Network"
url: https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528
regions: [CA-BC]
cities: ["Langley"]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Holiday Open House admission (suggested donation)"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Suggested donation of $10, $25 or $50; currency not stated"
    basis: claimed
sectors: [cross-industry]
focus_areas: [software-engineering]
access:
  join_route: invite-only
  selective: not-stated
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-01
      title: "Langley Women's Business Network - Holiday Open House"
      url: https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Langley Women's Business Network Holiday Open House, Tue 1 Dec 2026, 4:00–6:30pm, Langley Chamber offices (chamber event page) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528
    kind: event-listing
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Langley Women's Business Network

## The spill

Filed from `registry/candidates.md` (CA-BC (Langley), found 2026-12-09) during the December 2026 candidate clean-up.

V (the [event page](https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528), opened 2026-12-09 morning): admission by suggested donation ($10, $25 or $50) to three non-profits; "Event is exclusive to Langley Chamber members and invited guests." Per a search snippet of the same page, "an initiative of the Greater Langley Chamber of Commerce" with programming to educate and connect its members (U). **Scope question:** a chamber of commerce's women's network, open to chamber members. **Shortlisted primary (Zoe, 2026-12-09):** women's networks run by a chamber of commerce count as communities. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- `invite-only` comes from the earlier note on this row in `registry/candidates.md` (event page opened 2026-12-09 morning): "Event is exclusive to Langley Chamber members and invited guests." Not re-seen on 2026-12-25.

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
