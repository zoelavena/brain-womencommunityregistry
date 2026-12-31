---
id: com-0160
type: community
name: "Mountain Women in Business"
url: https://www.mountainwomeninbusiness.com/
regions: [US-CO]
cities: [Conifer, Bailey, Pine]
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/mountainwomeninbusiness
  - https://www.instagram.com/mountainwomeninbusiness
  - https://www.linkedin.com/company/mountain-women-in-business/
event_platforms:
  - platform: own-site
    url: https://www.mountainwomeninbusiness.com/events
offers:
  - type: networking-events
    claim: "Monthly networking meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.mountainwomeninbusiness.com/
    note: "Confirmed on official page (https://www.mountainwomeninbusiness.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.mountainwomeninbusiness.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.mountainwomeninbusiness.com/events-1/bounties-nye-party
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
org_type: nonprofit
join_url: https://www.mountainwomeninbusiness.com/join-today
contact_url: https://www.mountainwomeninbusiness.com/contact
---

# Mountain Women in Business

## The spill

Filed from `registry/candidates.md` (US (Colorado foothills: Evergreen, Conifer, Bailey, Pine; 285 Corridor), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://www.mountainwomeninbusiness.com/), opened 2026-12-20 morning): "Mountain Women in Business is a community of women entrepreneurs and professionals supporting each other through networking, education, and collaboration across Colorado's mountain and foothill communities." Monthly networking meetings, coffee socials, retreats and workshops; member directory. Events listed include a Community Giving Trees event (11 Dec 2026), a Winter Solstice Workshop (21 Dec 2026, Zoom) and an in-person speaker meeting (7 Jan 2027). U: membership cost.

Additional notes from backfill:
- Career stages (2026-12-29): Mountain Women in Business says "Mountain Women in Business is a community of women entrepreneurs and professionals supporting each other through networking" (`founder`). Source: https://www.mountainwomeninbusiness.com/

Logo on file: `registry/logos/mountain-women-in-business.png`.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
