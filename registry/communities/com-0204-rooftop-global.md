---
id: com-0204
type: community
name: "Rooftop Global"
url: https://rooftop.global/
regions: [US-WA]
cities: [Seattle]
reach: international
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [tech-entrepreneurship]
socials:
  - https://www.linkedin.com/company/rooftopglobal/
  - https://rooftopviews.substack.com/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rooftop.global/
    note: "Confirmed on official page (https://rooftop.global/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rooftop.global/
    note: "Confirmed on official page (https://rooftop.global/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle women in tech search (GeekWire calendar); AI Ladies Build + Show Night, Tue 15 Dec 2026, 5–8pm, Seattle, approval required (community-run [Luma page](https://luma.com/r9zm3caa), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rooftop.global/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://rooftop.global/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://rooftop.global/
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
newsletter_url: https://rooftopviews.substack.com/
---

# Rooftop Global

## The spill

Filed from `registry/candidates.md` (US (Seattle; global), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://rooftop.global/) and its Luma page, opened 2026-12-13 morning): "a global community focused on building the skills, visibility, connection, and influence of women across emerging tech, entrepreneurship, and investing"; local events and meetups (Seattle, New York, Paris, Brussels), learning cohorts, and founder and funder events; "More than 550 women in tech are involved in Seattle"; started in 2023 as "a token-gated Discord". U: cost.

Additional notes from backfill:
- Page describes local events, learning cohorts and founder and funder events, with no dates or prices. Event announcements go out on LinkedIn, which was not opened.

Logo on file: `registry/logos/rooftop-global.png`.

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

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
