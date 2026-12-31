---
id: com-0217
type: community
name: "South Valley Chamber — Women in Business"
url: https://www.southvalleychamber.com/women-in-business/
regions: [US-UT]
reach: provincial-state
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.southvalleychamber.com/women-in-business/
  - platform: own-site
    url: https://business.southvalleychamber.com/events/calendar/?c=35
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.southvalleychamber.com/women-in-business/
    note: "Confirmed on official page (https://www.southvalleychamber.com/women-in-business/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.southvalleychamber.com/women-in-business/
    note: "Confirmed on official page (https://www.southvalleychamber.com/women-in-business/) on 2026-12-31."
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.southvalleychamber.com/women-in-business/
    note: "Confirmed on official page (https://www.southvalleychamber.com/women-in-business/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: utwomenleaders.org Utah women's business networking directory (hosted by the Utah Chapter of the Women Leaders Association; list in an embedded altlink.org iframe), read in a browser; first touch 2026-12-12 on its own page (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.southvalleychamber.com/women-in-business/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.southvalleychamber.com/women-in-business/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.southvalleychamber.com/women-in-business/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://business.southvalleychamber.com/member/newmemberapp
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.southvalleychamber.com/what-we-do/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers:
  - entry_id: com-0217-spk-001
    name: "Kimberly Collins-Peynaud"
    event_date: 2026-02-24
    source_url: https://www.southvalleychamber.com/women-in-business/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0217-spk-002
    name: "Kaitlin Eskelson"
    company: "Visit Salt Lake"
    event_date: 2026-03-24
    source_url: https://www.southvalleychamber.com/women-in-business/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0217-spk-003
    name: "Jenn Drummond"
    event_date: 2026-05-19
    source_url: https://www.southvalleychamber.com/women-in-business/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0217-spk-004
    name: "Lucy Cardenas"
    company: "Red Iguana"
    event_date: 2026-08-25
    source_url: https://www.southvalleychamber.com/women-in-business/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0217-spk-005
    name: "Jenny Groberg"
    company: "BookSmarts Accounting"
    event_date: 2026-11-03
    source_url: https://www.southvalleychamber.com/women-in-business/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
format: online
join_url: https://business.southvalleychamber.com/member/newmemberapp
contact_url: https://business.southvalleychamber.com/contact
newsletter_url: https://lp.constantcontactpages.com/sl/5n1Qr4M
---

# South Valley Chamber — Women in Business

## The spill

Filed from `registry/candidates.md` (US (Sandy / South Salt Lake Valley, Utah), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [WIB page](https://www.southvalleychamber.com/women-in-business/), opened 2026-12-12 morning): WIB "is dedicated to empowering women through meaningful professional development, mentorship opportunities, and initiatives aimed at elevating women in leadership roles". Its 2026 list runs most months (Legislative Day 27 January, a Jr. WIB Graduation 28 April, a Mayors' Panel 22 September, a Holiday Soiree 8 December); it also runs Jr. WIB and an America First Jr. WIB Scholarship Program. U: cost; who Jr. WIB serves.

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

- From first-touch notes (unverified): cost; who Jr.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
