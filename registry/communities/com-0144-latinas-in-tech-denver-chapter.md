---
id: com-0144
type: community
name: "Latinas in Tech — Denver chapter"
url: https://luma.com/zufxausw
org_type: chapter
regions: [US-CO]
cities: [Denver]
reach: local
format: in-person
cost_model: unverified
audience_focus: [latin-identified]
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/latinasintechdenver
  - https://www.tiktok.com/@latinasintechdenver
  - https://www.linkedin.com/company/latinas-in-tech-denver/
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-lWU0EB8iqJjyIrc
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/zufxausw
    note: "Mentioned briefly on https://luma.com/zufxausw on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2026-12-31
  city: Denver
  url: https://luma.com/3yse5c9l
  title: "Fever Dream: NYE at Urban Cowboy"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Latinas in Tech Colorado search; LiT Denver presents: Celebración de la Mujer, Wed 27 Mar 2024, Commerce City ([Luma event page](https://luma.com/zufxausw), opened; past event, older than 12 months) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/zufxausw
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/zufxausw
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/denver?k=p
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://luma.com/zufxausw
    kind: event-listing
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://luma.com/zufxausw
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/usr-lWU0EB8iqJjyIrc
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/discover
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

# Latinas in Tech — Denver chapter

## The spill

Filed from `registry/candidates.md` (US (Denver), found 2026-12-14) during the December 2026 candidate clean-up.

V (the chapter's Luma event page, opened 2026-12-14 morning): "Our mission is to connect, support, and empower Latina women working in technology within our Denver community"; "99 Went". A "3rd Annual Latin Heritage Month Kickoff" Luma page was seen in search (not opened, undated). U: events in the last 12 months, cost. Same network as the Latinas in Tech NYC, Utah and Boston rows.

Additional notes from backfill:
- The listed event, "Celebración de la Mujer", is dated Wednesday, March 27 (page text says 2024; event data gives 2024-03-28 UTC), outside the events window.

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

- From first-touch notes (unverified): events in the last 12 months, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.
