---
id: com-0153
type: community
name: "Loudoun Chamber — Business Women of Loudoun Committee"
url: https://www.loudounchamber.org/business-women-of-loudoun/
regions: [US-VA]
reach: provincial-state
format: hybrid
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.loudounchamber.org/events/
offers:
  - type: volunteering
    claim: "Committee meetings (1st Friday of each month)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.loudounchamber.org/business-women-of-loudoun/
    note: "Confirmed on official page (https://www.loudounchamber.org/business-women-of-loudoun/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-02-05
  url: https://www.loudounchamber.org/community-leadership-awards/
  title: "Annual Meeting & Community Leadership Awards"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: washingtonwomenleaders.org DC directory and vawomenleaders.org Virginia directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.loudounchamber.org/business-women-of-loudoun/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.loudounchamber.org/business-women-of-loudoun/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.loudounchamber.org/events/policymaker-january-committee-meeting/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.loudounchamber.org/business-women-of-loudoun/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.loudounchamber.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.loudounchamber.org/events/january-business-breakfast/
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
join_url: https://www.loudounchamber.org/membership-options/
contact_url: https://www.loudounchamber.org/contact-us/
---

# Loudoun Chamber — Business Women of Loudoun Committee

## The spill

Filed from `registry/candidates.md` (US (Loudoun County, Virginia), found 2026-12-23) during the December 2026 candidate clean-up.

V (official chamber [committee page](https://www.loudounchamber.org/business-women-of-loudoun/), opened 2026-12-23 morning through the page reader): mission "To be the catalyst of business growth by expanding networks, empowering through education, and enriching our community." Committee meetings "1st Friday of each month", 9:00–10:00 a.m., in person with virtual option; "All guests are welcome." U: cost. A women's network run by a chamber of commerce (Zoe, 2026-12-09).

Additional notes from backfill:
- All guests are welcome. No prices shown.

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-VA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
