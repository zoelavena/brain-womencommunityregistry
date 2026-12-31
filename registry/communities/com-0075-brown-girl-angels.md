---
id: com-0075
type: community
name: "Brown Girl Angels"
url: https://browngirlangels.com/
regions: [US-NY, US-CA, US-TX]
cities: [Toronto, "New York", Vancouver, "Austin and others"]
reach: international
format: in-person
cost_model: unverified
focus_areas: [general-tech]
access:
  join_route: application
socials:
  - https://substack.com/@browngirlangels
  - https://www.instagram.com/browngirlangels
  - https://www.linkedin.com/company/brown-girl-angels/
  - https://x.com/browngirlangels
  - https://www.youtube.com/@browngirlangels
offers:
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://browngirlangels.com/
    note: "Confirmed on official page (https://browngirlangels.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Behind the Angel Check: A Fireside Chaat, Sat 10 Oct 2026, SF, with Get the Check Podcast ([Tech Week](https://www.tech-week.com/calendar/sf/events/behind-the-angel-check-a-fireside-chaat-8feca166-f84c-4f41-b3f5-0054c319e71a)) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://browngirlangels.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://browngirlangels.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://browngirlangels.com/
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
newsletter_url: https://substack.com/@browngirlangels
---

# Brown Girl Angels

## The spill

Filed from `registry/candidates.md` (US and Canada (Toronto, New York, Vancouver, Bay Area, Austin and others), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://browngirlangels.com/), opened 2026-12-24): "South Asian women investing in South Asian women"; "An angel and venture collective backing early stage companies led by South Asian women." "A members only collective" for accredited investors, by application; "each member decides and writes her own check." Sister brand Brown Girls, Money Moves, whose [community calendar](https://browngirlsmoneymoves.com/bgmm-community-calendar) lists chai, dinners and podcast tapings "city by city". U: cost. Decision: investor collective for accredited angels, a community women can join?

Additional notes from backfill:
- 'Apply For Angel Membership'. Angel membership is for accredited investors. Testimonials ignored. No prices or dated events shown.

Logo on file: `registry/logos/brown-girl-angels.png`.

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY, US-CA, US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
