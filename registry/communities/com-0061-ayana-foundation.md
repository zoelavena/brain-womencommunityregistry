---
id: com-0061
type: community
name: "Ayana Foundation"
url: https://ayana.org/
org_type: registered-charity
regions: [US-CA]
cost_model: unverified
sectors: [tech]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://ayana.org/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ayana.org/
    note: "Mentioned briefly on https://ayana.org/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Chloe & Cocktails Presented by Ayana Foundation & JP Morgan, Tue 13 Oct 2026, LA, with Chloe Capital ([Tech Week](https://www.tech-week.com/calendar/la/events/chloe-and-cocktails-presented-by-ayana-foundation-and-jp-morgan-2b315f78-6873-4cb4-875a-b985ac1395ab)) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://ayana.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://ayana.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://ayana.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ayana.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ayana.org/submit-event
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
---

# Ayana Foundation

## The spill

Filed from `registry/candidates.md` (US (California 501(c)(3); LA dinners; Austin Tech Week page), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [about](https://ayana.org/about) and [community](https://ayana.org/community) pages, opened 2026-12-24 through a page reader because the site renders by script): "501(c)(3) foundation registered in the state of California", founded 2024; focus "First-time women founders raising pre-seed to Series A". Community page: "A curated network of high-growth women founders"; "Events, dinners, and gatherings across the US"; a community directory. U: how to join, cost.

Additional notes from backfill:
- Homepage is a page index for a hub for women-led startups. No prices or dated events shown.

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

- From first-touch notes (unverified): how to join, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
