---
id: com-0216
type: community
name: "South Shore Women's Business Network (SSWBN)"
url: https://sswbn.org/
regions: [US-MA]
cities: [Weymouth, Plymouth]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://sswbn.org/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://sswbn.org/
    note: "Confirmed on official page (https://sswbn.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: mawomenleaders.org Massachusetts directory (opened), which names it for Plymouth / South Shore (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://sswbn.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://sswbn.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://sswbn.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://sswbn.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://sswbn.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://sswbn.org/event-recordings/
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
join_url: https://sswbn.org/membership/
contact_url: https://sswbn.org/contact-us/
---

# South Shore Women's Business Network (SSWBN)

## The spill

Filed from `registry/candidates.md` (US (south of Boston: Hanover, Weymouth, Plymouth), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://sswbn.org/) and [membership](https://sswbn.org/membership/) pages, opened 2026-12-19 morning): "a dynamic community of professionals, entrepreneurs, and business leaders"; "For over 30 years, SSWBN has brought together individuals from across industries"; in-person and virtual events. Recent: "Getting connected over Coffee", Thu 17 Dec 2026, 9am, Panera Bread, Hanover. Membership: Individual/Solopreneur $99; additional membership $50; company 5–9 employees about $250; company 10+ employees about $500. Women's business community outside tech. U: upcoming dated events after December.

Additional notes from backfill:
- Listed items dated December 31, 2026 are labelled "TEMPLATE - COPY to CREATE EVENT", so they are not counted as events.
- Career stages (2026-12-29): South Shore Women's Business Network (SSWBN) says "a dynamic community of professionals, entrepreneurs, and business leaders committed to building meaningful connections and supporting one another’s growth." (`founder`). Source: https://sswbn.org/

Logo on file: `registry/logos/south-shore-womens-business-network-sswbn.png`.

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

- From first-touch notes (unverified): upcoming dated events after December.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
