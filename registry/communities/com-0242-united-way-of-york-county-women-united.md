---
id: com-0242
type: community
name: "United Way of York County — Women United"
url: https://www.unitedway-york.org/women-united
regions: [US-PA]
cities: [York]
reach: local
format: in-person
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Women United Member"
    kind: dues-tier
    amount: 500
    period: year
    includes: "annual gift of $500 or more; Step-Up Program allows growth to $500 over three years; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: open
  selective: not-applicable
event_platforms:
  - platform: own-site
    url: https://www.unitedway-york.org/women-united-annual-symposium-1
offers:
  - type: networking-events
    claim: "Member events"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.unitedway-york.org/women-united
    note: "Confirmed on official page (https://www.unitedway-york.org/women-united) on 2026-12-31."
  - type: conference
    claim: "Annual Symposium"
    delivered: verified
    schedule:
      frequency: annual
      session_length: "2 hours"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.unitedway-york.org/women-united-annual-symposium-1
    note: "Confirmed on official page (https://www.unitedway-york.org/women-united-annual-symposium-1) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-11-19
      title: "Women United Annual Symposium"
      url: https://www.unitedway-york.org/women-united-annual-symposium-1
      city: York
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: United Way York women events search; Women United Annual Symposium, 19 Nov 2026; also linked from the YCEA WBCO page (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.unitedway-york.org/women-united
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.unitedway-york.org/women-united-annual-symposium-1
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.unitedway-york.org/events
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
contact_url: https://www.unitedway-york.org/contact-us
---

# United Way of York County — Women United

## The spill

Filed from `registry/candidates.md` (US (York, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.unitedway-york.org/women-united), [page 2](https://www.unitedway-york.org/women-united-annual-symposium-1), opened 2026-12-31 morning): a network of women supporting women through leadership, philanthropy and connection, run by United Way of York County; funds early childhood education scholarships. Members get quarterly events and volunteering opportunities. Annual gift of $500 or more, or a Step-Up Program that grows the gift to $500 over three years while giving full benefits from day one. Annual Symposium 19 Nov 2026 in York. U: cancellation terms. Program of United Way of York County; primary candidate (proposed), scope for Zoe to confirm.

Additional notes from backfill:
- Social accounts on the pages belong to the host organization as a whole and were not recorded as accounts of this program.
- Joining is described as completing a form and making an annual gift.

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

- From first-touch notes (unverified): cancellation terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
