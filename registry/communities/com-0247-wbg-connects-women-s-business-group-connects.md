---
id: com-0247
type: community
name: "WBG Connects (Women's Business Group Connects)"
url: https://www.wbgconnects.org/
org_type: nonprofit
regions: [US-MA]
cities: [MetroWest]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/wbgconnects
  - https://www.linkedin.com/company/womensbusinessgroupconnects/
event_platforms:
  - platform: own-site
    url: https://www.wbgconnects.org/upcoming-events
offers:
  - type: newsletter
    claim: "Monthly newsletter"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wbgconnects.org/
    note: "Confirmed on official page (https://www.wbgconnects.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: mawomenleaders.org Massachusetts directory (opened), which names it for Greater Boston (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wbgconnects.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wbgconnects.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wbgconnects.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wbgconnects.org/become-a-member
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.wbgconnects.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wbgconnects.org/upcoming-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wbgconnects.org/summit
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
join_url: https://www.wbgconnects.org/become-a-member
contact_url: https://www.wbgconnects.org/contact
---

# WBG Connects (Women's Business Group Connects)

## The spill

Filed from `registry/candidates.md` (US (Greater Boston; MetroWest), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.wbgconnects.org/) and [membership](https://www.wbgconnects.org/become-a-member) pages, opened 2026-12-19 morning): "a boutique non-profit networking community of professional business women in Greater Boston with a goal to build high quality relationships through connections"; "an exclusively female-driven networking environment"; menu says "Celebrating Over 20 Years". A 501(c)(6) non-profit (membership page). Cultural programs, volunteer opportunities, professional skills workshops, book club. Upcoming: 2027 Kick Off Meeting, Mon 11 Jan 2027, 12–1pm EST, Zoom. Members join by application. U: membership cost.

Additional notes from backfill:
- Listed event "Events 2027 Kick Off Meeting" is January 11, 2027, outside the events window.
- Career stages (2026-12-29): WBG Connects (Women's Business Group Connects) says "group of women business owners in Greater Boston looking to develop their soft skills" (`founder`). Source: https://www.wbgconnects.org/become-a-member

Logo on file: `registry/logos/wbg-connects-womens-business-group-connects.png`.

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

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
