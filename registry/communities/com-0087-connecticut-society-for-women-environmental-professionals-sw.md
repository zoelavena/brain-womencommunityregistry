---
id: com-0087
type: community
name: "Connecticut Society for Women Environmental Professionals (SWEP-CT)"
url: https://www.swep-ct.org/
org_type: chapter
regions: [US-CT]
cities: [Hartford, Connecticut]
reach: local
format: in-person
cost_model: unverified
who_can_join: women-focused-open-to-all
sectors: [stem]
focus_areas: [science-research]
socials:
  - https://www.linkedin.com/company/swep-ct/
event_platforms:
  - platform: own-site
    url: https://www.swep-ct.org/events
offers:
  - type: networking-events
    claim: "SWEP-CT Quarterly Social"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.swep-ct.org/
    note: "Confirmed on official page (https://www.swep-ct.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
next_event:
  date: 2027-01-20
  city: Hartford
  url: https://www.swep-ct.org/event-6953527
  title: "SWEP-CT Quarterly Social"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.swep-ct.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.swep-ct.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.swep-ct.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.swep-ct.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.swep-ct.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.swep-ct.org/event-6953527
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
join_url: https://www.swep-ct.org/join
---

# Connecticut Society for Women Environmental Professionals (SWEP-CT)

## The spill

Filed from `registry/candidates.md` (US (Connecticut, statewide; Hartford), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://www.swep-ct.org/), opened 2026-12-27 morning): "a Chapter of a national non-profit professional association of individuals involved or interested in environmental law, science, business and policy." "Membership is open to all regardless of gender." Professional development, networking, committees, grants. Upcoming: SWEP-CT Quarterly Social, Wednesday, January 20, 2027, Hartford. Likely chapter of SWEP. Scope question: environmental professionals; no precedent row.

Additional notes from backfill:
- Likely chapter of SWEP. Upcoming Quarterly Social Wednesday, January 20, 2027, Hartford. "Membership is open to all regardless of gender." Scope question: environmental professionals.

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
