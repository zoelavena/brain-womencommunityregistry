---
id: com-0179
type: community
name: "No Code Girl"
url: https://luma.com/t8h0130t
regions: [US-CA]
cities: ["Santa Monica", "Los Angeles and Santa Monica"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [software-engineering, data-ai]
access:
  join_route: application
socials:
  - https://www.instagram.com/nocodegirl
event_platforms:
  - platform: Luma
    url: https://luma.com/t8h0130t
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/t8h0130t
    note: "Mentioned briefly on https://luma.com/t8h0130t on 2026-12-31, without full program details or schedule."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/pricing
    note: "Confirmed on official page (https://luma.com/pricing) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-20
      title: "No Code Girl: November Coworking Session (IRL)"
      url: https://luma.com/t8h0130t
      city: "Santa Monica"
next_event:
  date: 2027-01-09
  city: "Santa Monica"
  url: https://luma.com/mfjh2irx
  title: "No Code Girl: Sunset & Vision Set (Plan Your 2027)"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles women in data and product search; No Code Girl: Holiday Wine Social for Female Founders, Wed 16 Dec 2026, Santa Monica, from USD 29 (stayhappening aggregator, search only) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/t8h0130t
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/t8h0130t
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://luma.com/nocodegirl?k=c
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://luma.com/t8h0130t
    kind: event-listing
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://luma.com/t8h0130t
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/discover
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/pricing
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
---

# No Code Girl

## The spill

Filed from `registry/candidates.md` (US (Los Angeles and Santa Monica), found 2026-12-16) during the December 2026 candidate clean-up.

V (community-run Luma pages, opened 2026-12-16 morning): Luma describes it as "AI & systems for women who want to work smarter, not harder"; a November "Members-only: Coworking Session (IRL)" in Santa Monica (past) invited people to "meet other No Code Girls" and work on AI ideas; "No Code Girl: Build your MVP with Stencil" at The KINN, Los Angeles (past), was beginner friendly, "No coding experience required". Hosted by Karen Manga; a search excerpt of her Substack calls it an AI newsletter for non-technical women. Own site not found. Borderline: community or one person's newsletter and event series. U: membership, cost, dates of the past events.

Additional notes from backfill:
- Registration shows "Request to Join". No ticket price shown. Describes itself as a community for girls building with AI.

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

- From first-touch notes (unverified): membership, cost, dates of the past events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
