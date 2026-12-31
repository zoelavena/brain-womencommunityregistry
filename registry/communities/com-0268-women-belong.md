---
id: com-0268
type: community
name: "Women Belong"
url: https://womenbelong.com/circles/
regions: [US]
cost_model: unverified
access:
  join_route: application
socials:
  - https://www.facebook.com/wearewomenbelong
event_platforms:
  - platform: own-site
    url: https://womenbelong.com/events-calendar/
offers:
  - type: peer-circles
    claim: "Referral networking Circle (two times per month)"
    delivered: unchecked
    schedule:
      frequency: irregular
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: chicagowomenleaders.org Chicago directory (opened; listed as separate Circles: Albany Park, Bucktown, Edgewater, Lincoln Park, Rogers Park, South Side, Deerfield, Libertyville, West Suburban) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womenbelong.com/circles/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womenbelong.com/circles/
    kind: official-site
    accessed: 2026-12-27
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://womenbelong.com/circles/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Women Belong

## The spill

Filed from `registry/candidates.md` (US (Chicago neighbourhoods and suburbs; online circles), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [Circles page](https://womenbelong.com/circles/), opened 2026-12-23 morning through the page reader): "We're a heart-centered networking group that supports women at all stages and levels of their career." Circle meetings "two times per month"; "Membership into a Circle is category exclusive, so there is only one seat available per business category." Guests may attend two times per Circle. Calendar lists Circle meetings on Jan 6, 2027. Footer "© 2026 Women Belong LLC". U: dues. Borderline: referral networking with category exclusivity, and a company (LLC).

Additional notes from backfill:
- Circles meet two times per month; no vocabulary value matches, so irregular is recorded. 'Here is how to apply.'

Logo on file: `registry/logos/women-belong.png`.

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
