---
id: com-0193
type: community
name: "Professional Women of Williamson County (PWOW)"
url: https://www.pwownetwork.org/
org_type: registered-charity
regions: [US-TX]
cities: [Austin]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/PWOWTX
  - https://www.linkedin.com/company/professional-women-of-williamson-county/
  - https://www.instagram.com/pwowtx
event_platforms:
  - platform: own-site
    url: https://www.pwownetwork.org/events
offers:
  - type: networking-events
    claim: "Monthly luncheons (last Wednesday of most months)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pwownetwork.org/
    note: "Confirmed on official page (https://www.pwownetwork.org/) on 2026-12-31."
  - type: networking-events
    claim: "Quarterly networking events"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pwownetwork.org/
    note: "Confirmed on official page (https://www.pwownetwork.org/) on 2026-12-31."
  - type: scholarships
    claim: "Annual Scholarship Luncheon"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pwownetwork.org/
    note: "Confirmed on official page (https://www.pwownetwork.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: austinwomenleaders.org Texas directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.pwownetwork.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.pwownetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.pwownetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.pwownetwork.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pwownetwork.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pwownetwork.org/event-6927663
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
who_can_join: women-focused-open-to-all
join_url: https://www.pwownetwork.org/join
contact_url: https://www.pwownetwork.org/Contact
---

# Professional Women of Williamson County (PWOW)

## The spill

Filed from `registry/candidates.md` (US (Williamson County, Texas; Austin metro), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://www.pwownetwork.org/), opened 2026-12-20 morning in a browser at the www address, after https://pwownetwork.org/ failed on plain fetch and through the page reader): 501(c)(3) nonprofit formed in 2007; vision "Educate, empower, and encourage professional women in Williamson County"; mission "to fund scholarships for working women and to serve as a networking organization". Monthly luncheons on the last Wednesday of most months with a guest speaker; Scholarship Luncheon in April; quarterly evening networking events. Next listed: January Empower Luncheon, Wed 27 Jan 2027, 11:30 AM, East Williamson County Higher Education Center, Hutto. Three membership levels (Individual, Small Business, Corporate), with member pricing on events. U: membership cost (not stated on the homepage).

Additional notes from backfill:
- Members get member pricing on lunches; no amounts shown. Listed luncheon is January 27, 2027, outside the events window. Scholarship totals are awards given, not prices.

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

- From first-touch notes (unverified): membership cost (not stated on the homepage).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
