---
id: com-0158
type: community
name: "Montgomery Women"
url: https://montgomerywomen.org/
org_type: nonprofit
regions: [US]
reach: provincial-state
format: hybrid
cost_model: unverified
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: washingtonwomenleaders.org DC directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://montgomerywomen.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Montgomery Women

## The spill

Filed from `registry/candidates.md` (US (Montgomery County, Maryland), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://montgomerywomen.org/), opened 2026-12-23 morning through the page reader): "Advancing women in Montgomery County who aspire to leadership positions in the political arena as well as in the business, nonprofit, educational, civic, and governmental sectors." Nonpartisan; educational programs, networking, mentorship, scholarship fund. Events: First Friday Power Breakfast, January 8, February 5 (virtual) and March 5, 2027 (Silver Diner Rockville). U: dues. Borderline: leadership and political focus.

Additional notes from backfill:
- Listed events are in January through March 2027, outside the events window.

Logo on file: `registry/logos/montgomery-women.svg`.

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): dues.
