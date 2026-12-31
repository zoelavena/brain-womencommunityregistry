---
id: com-0106
type: community
name: "eWomenNetwork — Central New Jersey Chapter"
url: https://www.ewomennetwork.com/chapters/central-new-jersey-672
org_type: chapter
regions: [US-NJ]
reach: local
format: hybrid
cost_model: unverified
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/eWNCentralNJ
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ewomennetwork.com/event
    note: "Confirmed on official page (https://www.ewomennetwork.com/event) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed as Central New Jersey's Premier Women's Entrepreneur Network (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ewomennetwork.com/chapters/central-new-jersey-672
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/central-new-jersey-672
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/central-new-jersey-672
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/central-new-jersey-672
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/page/opt-in/central-new-jersey-672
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
join_url: https://www.ewomennetwork.com/join-platinum
contact_url: https://www.ewomennetwork.com/contactus
---

# eWomenNetwork — Central New Jersey Chapter

## The spill

Filed from `registry/candidates.md` (US (Central New Jersey), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [chapter page](https://www.ewomennetwork.com/chapters/central-new-jersey-672), opened 2026-12-27 morning): headed "Central New Jersey Chapter" and names a Managing Director. Upcoming local events include Strategic Online Business Introductions on Jan 5, Jan 13, Feb 3 and Feb 11, 2027, a session on Jan 20, 2027, and Accelerated In-Person Networking on Feb 17, 2027. Likely chapter of eWomenNetwork. U: membership cost.

Additional notes from backfill:
- Likely chapter of eWomenNetwork. Chapter page names a Managing Director. Upcoming local events in January and February 2027 are outside the past-12-month window. No chapter prices shown.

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

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
