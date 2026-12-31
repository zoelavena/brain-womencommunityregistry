---
id: com-0058
type: community
name: "Austin Indian Women in Business (AIWB)"
url: https://www.aiwbcommunity.com/
org_type: registered-charity
regions: [US-TX]
cities: [Austin]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/austin-indian-women-in-business-non-profit-organization/
  - https://www.youtube.com/@AIWBcommunity
  - https://www.facebook.com/profile.php?id=61558018701524
  - https://www.instagram.com/austin_indian_womeninbusiness
event_platforms:
  - platform: own-site
    url: https://www.aiwbcommunity.com/event
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.aiwbcommunity.com/
    note: "Confirmed on official page (https://www.aiwbcommunity.com/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.aiwbcommunity.com/
    note: "Confirmed on official page (https://www.aiwbcommunity.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.aiwbcommunity.com/
    note: "Confirmed on official page (https://www.aiwbcommunity.com/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-08-02
      title: "AIWB Utsav Mela Event 2026 (listed as '2th AUG')"
      url: https://www.aiwbcommunity.com/
    - date: 2026-08-15
      title: "AIWB Utsav Mela Event 2026-Day2- 15th AUG"
      url: https://www.aiwbcommunity.com/
    - date: 2026-10-04
      title: "AIWB Utsav Mela Event 2026- 4th Oct"
      url: https://www.aiwbcommunity.com/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: austinwomenleaders.org Texas women's business networking groups directory (opened 2026-12-19 morning), which names it for Austin (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.aiwbcommunity.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.aiwbcommunity.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.aiwbcommunity.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.aiwbcommunity.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.aiwbcommunity.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.aiwbcommunity.com/events/aiwb-utsav-mela-event-2026-4th-oct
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
---

# Austin Indian Women in Business (AIWB)

## The spill

Filed from `registry/candidates.md` (US (Austin, Texas; online), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.aiwbcommunity.com/), opened 2026-12-19 morning): "a dynamic and supportive community dedicated to empowering Indian women entrepreneurs, professionals, and mompreneurs in Austin, Texas"; mentorship, skill development, networking, workshops and community events. "AUSTIN INDIAN WOMEN IN BUSINESS INC. is a 501(c)(3) nonprofit organization". Partners named: HEN India and SCORE Austin. Events listed: AIWB Utsav Mela Event 2026 (2 Aug, 15 Aug, 4 Oct). U: membership cost, upcoming events.

Additional notes from backfill:
- Event titles are listed as shown; no separate event links found.
- Career stages (2026-12-29): Austin Indian Women in Business (AIWB) says "dedicated to empowering Indian women entrepreneurs, professionals, and mompreneurs in Austin, Texas." (`founder`). Source: https://www.aiwbcommunity.com/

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

- From first-touch notes (unverified): membership cost, upcoming events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
