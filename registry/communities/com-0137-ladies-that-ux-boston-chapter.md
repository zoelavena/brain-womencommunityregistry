---
id: com-0137
type: community
name: "Ladies that UX — Boston chapter"
url: https://ladiesthatux.com/boston/
org_type: chapter
regions: [US-MA]
cities: [Boston, Cambridge]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [design-ux, science-research]
socials:
  - https://www.instagram.com/ladiesthatux_boston
  - https://join.slack.com/t/ladiesthatuxboston/shared_invite/zt-4jch5494j-S73eY3SPfs9a2c_yDcENzg
  - https://www.linkedin.com/company/ladies-that-ux-boston/
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-WvT0MjA6Hc73MBw
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/17450046215
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ladiesthatux.com/boston/
    note: "Mentioned briefly on https://ladiesthatux.com/boston/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women UX design search; UX in the Age of AI, Thu 19 Nov 2026, EF Education First, Cambridge, hosted by Ladies that UX Boston with UXPA Boston (Luma, search only) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://ladiesthatux.com/boston/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://ladiesthatux.com/boston/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://ladiesthatux.com/boston/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://ladiesthatux.com/boston/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/usr-WvT0MjA6Hc73MBw
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/17450046215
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
contact_url: https://ladiesthatux.com/contact/
---

# Ladies that UX — Boston chapter

## The spill

Filed from `registry/candidates.md` (US (Boston; Cambridge), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [Boston chapter page](https://ladiesthatux.com/boston/), opened 2026-12-19 morning): "A community for women and allies in design, research, and technology." "Our mission is to create an inclusive, engaging community for women and allies across design, research, and technology to connect, share experiences and grow together", and to "strengthen Boston's design community". Two organizers are listed. Same network as the Toronto, Vancouver, Seattle and Salt Lake City chapters. U: dated upcoming events, cost.

Additional notes from backfill:
- Chapter page shows no prices, schedule or dated events.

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

- From first-touch notes (unverified): dated upcoming events, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
