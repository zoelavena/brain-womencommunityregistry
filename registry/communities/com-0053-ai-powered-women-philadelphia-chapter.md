---
id: com-0053
type: community
name: "AI-Powered Women — Philadelphia chapter"
url: https://www.aipoweredwomen.com/chapters
org_type: chapter
regions: [US-PA]
cities: [Philadelphia]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai]
event_platforms:
  - platform: Luma
    url: https://luma.com/ai-powered-women-philadelphia
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/ai-powered-women-philadelphia
    note: "Confirmed on official page (https://luma.com/ai-powered-women-philadelphia) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-12-01
      title: "AI-Powered Women Philadelphia: LAUNCH NIGHT!"
      url: https://luma.com/sypsgpgs
      city: Philadelphia
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Luma Philadelphia women in tech event search (AI-Powered Women Philadelphia: LAUNCH NIGHT!) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.aipoweredwomen.com/chapters
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://luma.com/sypsgpgs
    kind: event-listing
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://www.aipoweredwomen.com/chapters
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/ai-powered-women-philadelphia
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.aipoweredwomen.com/2026-conference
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
who_can_join: women-focused-open-to-all
join_url: https://www.aipoweredwomen.com/chapters
---

# AI-Powered Women — Philadelphia chapter

## The spill

Filed from `registry/candidates.md` (US (Philadelphia), found 2026-12-28) during the December 2026 candidate clean-up.

V (Luma [launch night](https://luma.com/sypsgpgs) and [chapter calendar](https://luma.com/ai-powered-women-philadelphia), opened 2026-12-28 morning): "the official launch of the Greater Philadelphia chapter of AI-Powered Women", Tuesday, December 1, 2026, Industrious, 901 Market St, Philadelphia. "Welcome to women, men and allies!" The chapters directory page loaded but listed "No chapters found". Likely chapter of AI-Powered Women. Sister row: AI-Powered Women Washington, D.C. chapter.

Additional notes from backfill:
- Likely chapter of AI-Powered Women. Launch night Tuesday, December 1, 2026, Industrious, 901 Market St. The chapter calendar showed no upcoming events. No chapter dues shown.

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

- None as of 2026-12-31.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
