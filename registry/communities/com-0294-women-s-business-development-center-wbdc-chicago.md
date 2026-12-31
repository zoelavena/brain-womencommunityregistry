---
id: com-0294
type: community
name: "Women's Business Development Center (WBDC), Chicago"
url: https://www.wbdc.org/
regions: [US-IL]
cities: [Chicago]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago women's business center search (search result only) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wbdc.org/
    kind: official-site
    accessed: 2026-12-15
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Women's Business Development Center (WBDC), Chicago

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://www.wbdc.org/en/), opened in a browser 2026-12-15 after showing no text on plain fetch): "Women's Business Development Center (WBDC)", "founded in 1986"; "While we target women, we proudly serve all business owners"; "Strategic one-on-one and group business advising", cohort workshops and digital learning; public and private contracting help and "WBE and WOSB certifications"; financial education, debt and equity placement, direct lending and "Kiva microlending"; 8 South Michigan Avenue, Chicago; workshops listed for 15, 17 and 21 Dec 2026. U: SBA funding not stated on the homepage, cost. Was a lead earlier this run; now a candidate.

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

- Left unverified on 2026-12-31: official site unreachable (HTTP 307).
- From first-touch notes (unverified): SBA funding not stated on the homepage, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
