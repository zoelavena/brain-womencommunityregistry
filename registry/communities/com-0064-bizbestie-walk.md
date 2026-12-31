---
id: com-0064
type: community
name: "BizBestie Walk"
url: https://www.bizbestiewalk.com/
regions: [US-NJ]
cities: [Montclair, Morristown]
reach: local
format: hybrid
cost_model: membership
price_tiers:
  - name: "Directory Member"
    kind: dues-tier
    amount: 192
    period: year
    includes: "'Billed annually at $192/year'; currency not stated"
    basis: claimed
  - name: "Community Member"
    kind: dues-tier
    amount: 396
    period: year
    includes: "'Billed annually at $396/year'; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "'Membership fees are non-refundable.'"
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: open
  asks_for: "'Enrollment Reopens in 2027'; 2027 waitlist"
socials:
  - https://www.instagram.com/bizbestiewalk
  - https://www.facebook.com/bizbestiewalk
event_platforms:
  - platform: Luma
    url: https://luma.com/bizbestiewalk
  - platform: Luma
    url: https://luma.com/bizbestiewalk?tag=virtual
offers:
  - type: networking-events
    claim: "BizBestie Connects virtual networking (4 per year)"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.bizbestiewalk.com/
    note: "Confirmed on official page (https://www.bizbestiewalk.com/) on 2026-12-31."
  - type: networking-events
    claim: "Member Hangouts, monthly on Third Thursdays"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.bizbestiewalk.com/
    note: "Confirmed on official page (https://www.bizbestiewalk.com/) on 2026-12-31."
  - type: networking-events
    claim: "Blind Date w/a BizBestie (6 per year)"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.bizbestiewalk.com/
    note: "Confirmed on official page (https://www.bizbestiewalk.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
next_event:
  date: 2027-01-11
  url: https://luma.com/bizbestie-connects-virtual-jan-11
  title: "BizBestie Connects ✦ Virtual Networking"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Morristown women in business networking event search (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.bizbestiewalk.com/about
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.bizbestiewalk.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/bizbestiewalk
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.bizbestiewalk.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.bizbestiewalk.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.bizbestiewalk.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/bizbestiewalk
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/bizbestiewalk?tag=virtual
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://www.bizbestiewalk.com/membership
contact_url: https://www.bizbestiewalk.com/contact
---

# BizBestie Walk

## The spill

Filed from `registry/candidates.md` (US (Montclair, Morristown, Ridgewood / Northern New Jersey), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [events](https://www.bizbestiewalk.com/events), [about](https://www.bizbestiewalk.com/about) and [membership](https://www.bizbestiewalk.com/membership), opened 2026-12-27 morning): "an inclusive community"; "Networking walks, socials, and virtual events for women entrepreneurs in New Jersey"; "Since May 2025, over 1,000 women entrepreneurs across North Jersey have joined us". Events page: "Women entrepreneurs ages 18+ are welcome." Directory membership $192/year; Community membership $396/year; "Membership fees are non-refundable."; enrollment reopens in 2027. Biz Bestie Walk LLC. U: dated upcoming events (events list did not render).

Additional notes from backfill:
- "Women entrepreneurs ages 18+ are welcome." Events list did not render.
- Career stages (2026-12-29): BizBestie Walk says "networking community for women entrepreneurs in NJ." (`founder`). Source: https://www.bizbestiewalk.com/

Logo on file: `registry/logos/bizbestie-walk.png`.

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

- From first-touch notes (unverified): dated upcoming events (events list did not render).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
