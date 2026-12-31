---
id: com-0300
type: community
name: "Women's Networking Alliance (WNA)"
url: https://www.womensnetworkingalliance.com/
regions: [US-CA, US-CO]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women entrepreneurs search; Fall Mixer & Small Business Summit, Fri 2 Oct 2026, 1350 North First Street, San Jose (event page) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womensnetworkingalliance.com/
    kind: official-site
    accessed: 2026-12-11
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Women's Networking Alliance (WNA)

## The spill

Filed from `registry/candidates.md` (US (San Jose / Silicon Valley; chapters elsewhere, e.g. Castle Rock, CO), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womensnetworkingalliance.com/) and [Fall Mixer page](https://www.womensnetworkingalliance.com/fall-mixer), opened 2026-12-11 morning): "Relationship-First Networking for Women Business Owners"; "Small chapters, one seat per industry, no quotas"; a member search by chapter. The summit is "Built for women small business owners", but "everyone is welcome to attend". The page calls the summit both the 19th (header) and the 18th annual. U: membership dues, chapter list. Women's business community, primary.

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

- Skipped on 2026-12-31: robots.txt Disallow: / for *.
- From first-touch notes (unverified): membership dues, chapter list.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA, US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
