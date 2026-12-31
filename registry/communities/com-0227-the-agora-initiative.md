---
id: com-0227
type: community
name: "The Agora Initiative"
url: https://luma.com/r32bv71i
regions: [US-DC, US-MD, US-VA]
cities: ["Washington, DC", "Washington DC"]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Agora Spring Showcase 2026 ticket"
    kind: event-ticket
    amount: 300
    period: per-event
    includes: "Currency not stated"
    basis: claimed
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
event_platforms:
  - platform: Luma
    url: https://luma.com/r32bv71i
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/r32bv71i
    note: "Confirmed on official page (https://luma.com/r32bv71i) on 2026-12-31."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/r32bv71i
    note: "Confirmed on official page (https://luma.com/r32bv71i) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-05-13
      title: "Agora Spring Showcase 2026"
      url: https://luma.com/r32bv71i
      city: "Washington, DC"
next_event:
  date: 2026-12-29
  city: "Washington, DC"
  url: https://luma.com/reading-4pam
  title: "WRITING RHYTHMS DC PARTY"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC women founders search; Agora Spring Showcase 2026, its 4th pitch event, with Vital Voices Global Partnership (Luma, opened; past) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/r32bv71i
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/r32bv71i
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://luma.com/dc?k=p
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://luma.com/r32bv71i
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

# The Agora Initiative

## The spill

Filed from `registry/candidates.md` (US (Washington DC, Maryland and Virginia: the DMV), found 2026-12-15) during the December 2026 candidate clean-up.

V (Luma event page, opened 2026-12-15; own site not found): "where female founders in the DMV meet to access capital, community, and connections"; a venture challenge with a "$10K grant awardee" chosen by an investor committee; showcase ticket $300. Women's business, primary. U: membership, cost beyond the showcase, who runs it.

Additional notes from backfill:
- Registration shows "Request to Join".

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

- From first-touch notes (unverified): membership, cost beyond the showcase, who runs it.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-DC, US-MD, US-VA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
