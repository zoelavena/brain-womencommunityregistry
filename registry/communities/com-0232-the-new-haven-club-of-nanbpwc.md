---
id: com-0232
type: community
name: "The New Haven Club of NANBPWC"
url: https://www.thenewhavenclub.org/
org_type: chapter
regions: [US-CT]
cities: ["New Haven"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [executive, founder]
top_career_stage: executive
sectors: [tech, cross-industry]
focus_areas: [software-engineering, tech-leadership]
event_platforms:
  - platform: own-site
    url: https://www.thenewhavenclub.org/programs-events
offers:
  - type: networking-events
    claim: "Safe Space Sundays, every 4th Sunday on Zoom"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.thenewhavenclub.org/
    note: "Confirmed on official page (https://www.thenewhavenclub.org/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-04-18
      title: "Membership Informational"
      url: https://www.thenewhavenclub.org/
      city: "New Haven"
    - date: 2026-04-21
      title: "Thrive360 (April 21-25, 2026)"
      url: https://www.thenewhavenclub.org/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.thenewhavenclub.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.thenewhavenclub.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.thenewhavenclub.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.thenewhavenclub.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.thenewhavenclub.org/programs-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.thenewhavenclub.org/copy-of-upcoming-events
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
join_url: https://www.thenewhavenclub.org/2026membership
contact_url: https://www.thenewhavenclub.org/blank-5
---

# The New Haven Club of NANBPWC

## The spill

Filed from `registry/candidates.md` (US (New Haven County, CT), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://www.thenewhavenclub.org/) and [membership induction page](https://www.thenewhavenclub.org/2026membership), opened 2026-12-27 morning): "Protecting and Promoting the interests of African American Women in Business and the Professions Since 1944"; "a dynamic, multi-generational group of business owners, corporate executives, educators, and other professionally licensed women". Programming under Leadership, Entrepreneurship, Technology, & Service. Safe Space Sundays "Every 4th Sunday on Zoom"; Membership Informational April 18, 2026; Thrive360 April 21–25, 2026; scholarships due February 1, 2027; youth program. Likely chapter of NANBPWC. U: dues.

Additional notes from backfill:
- Likely chapter of NANBPWC. No dues shown.
- Career stages (2026-12-29): The New Haven Club of NANBPWC says "a dynamic, multi-generational group of business owners, corporate executives, educators, and other professionally licensed women" (`executive`, `founder`). Source: https://www.thenewhavenclub.org/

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
