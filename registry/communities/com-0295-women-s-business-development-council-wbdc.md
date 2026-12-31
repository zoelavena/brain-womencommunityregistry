---
id: com-0295
type: community
name: "Women's Business Development Council (WBDC)"
url: https://ctwbdc.org/
regions: [US-CT]
cities: [Connecticut, Stamford]
reach: provincial-state
format: in-person
cost_model: free
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/109841/
  - https://www.instagram.com/ctwbdc
  - https://www.facebook.com/ctwbdc
event_platforms:
  - platform: own-site
    url: https://ctwbdc.org/events/past-events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ctwbdc.org/
    note: "Confirmed on official page (https://ctwbdc.org/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ctwbdc.org/
    note: "Confirmed on official page (https://ctwbdc.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ctwbdc.org/
    note: "Confirmed on official page (https://ctwbdc.org/) on 2026-12-31."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://ctwbdc.org/
    note: "Confirmed on official page (https://ctwbdc.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://ctwbdc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://ctwbdc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://ctwbdc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://ctwbdc.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://ctwbdc.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ctwbdc.org/events/past-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://ctwbdc.org/events/networking-events/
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
contact_url: https://ctwbdc.org/about/contact/
newsletter_url: https://ctwbdc.org/community/subscribe/
---

# Women's Business Development Council (WBDC)

## The spill

Filed from `registry/candidates.md` (US (Connecticut, statewide; Stamford), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://ctwbdc.org/), [SBA Women's Business Centers](https://ctwbdc.org/about/sba-womens-business-center/) and [networking events](https://ctwbdc.org/events/networking-events/), opened 2026-12-27 morning): "Helping Connecticut's women entrepreneurs launch and grow small businesses since 1997". "host to four U.S. Small Business Administration – Office of Women's Business Ownership (OWBO) Women's Business Centers" (Stamford, Waterbury, New London, Hartford). Classes, business advising ("no-cost business advising session"), funding, mentoring, networking, annual gala. Upcoming: Happy Hour Meet Up (Stamford), 1/26/2027. SBA-funded women's business centre.

Additional notes from backfill:
- Hosts four SBA Women's Business Centers. "no-cost business advising session". Upcoming Happy Hour Meet Up (Stamford), 1/26/2027.
- Career stages (2026-12-29): Women's Business Development Council (WBDC) says "Together let's Change Futures for CT Women Entrepreneurs" (`founder`). Source: https://ctwbdc.org/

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
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
