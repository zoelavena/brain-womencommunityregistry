---
id: com-0134
type: community
name: "International Women's Forum Massachusetts (IWF/MA)"
url: https://www.iwfma.org/
org_type: nonprofit
regions: [US-MA]
cost_model: unverified
focus_areas: [general-tech]
top_career_stage: executive
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: mawomenleaders.org Massachusetts directory (opened), which names it for Massachusetts / Boston (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.iwfma.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# International Women's Forum Massachusetts (IWF/MA)

## The spill

Filed from `registry/candidates.md` (US (Massachusetts; office in Boxborough), found 2026-12-19) during the December 2026 candidate clean-up.

V (official homepage, opened 2026-12-19 morning through a page reader because plain fetch got a Cloudflare "Just a moment..." page): "a community of top women leaders from all sectors of society, from business, government, and not-for-profit organizations, to hospitals, the arts, community organizations, and higher education"; affiliate of the International Women's Forum, "8,400+ preeminent women leaders in 35 countries". Calendar: Women in Transitions – January 2027, 20 Jan 2027; Signature Dine Around, 4 Feb 2027 and 8 Apr 2027. Same network as International Women's Forum Utah (already a row). U: how members join, cost.

Additional notes from backfill:
- Described as a community of top women leaders. Listed events are in 2027, outside the events window. No prices shown.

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

- Skipped on 2026-12-31: robots.txt HTTP 403.
- From first-touch notes (unverified): how members join, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
