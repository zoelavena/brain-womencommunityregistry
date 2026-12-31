---
id: com-0158
type: community
name: "Montgomery Women"
url: https://montgomerywomen.org/
org_type: nonprofit
regions: [US-MD]
reach: provincial-state
format: hybrid
cost_model: unverified
focus_areas: [general-tech]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://montgomerywomen.org/
    note: "Confirmed on official page (https://montgomerywomen.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://montgomerywomen.org/
    note: "Confirmed on official page (https://montgomerywomen.org/) on 2026-12-31."
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://montgomerywomen.org/
    note: "Confirmed on official page (https://montgomerywomen.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: washingtonwomenleaders.org DC directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://montgomerywomen.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://montgomerywomen.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://montgomerywomen.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://montgomerywomen.org/membership/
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
join_url: https://montgomerywomen.org/membership/
contact_url: https://montgomerywomen.org/contact/
newsletter_url: https://montgomerywomen.org/newsletter-archive/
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

- From first-touch notes (unverified): dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MD]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
