---
id: com-0198
type: community
name: "Renaissance Women's Business Center (San Francisco SoMa)"
url: https://rencenter.org/san-francisco-soma-wbc/
regions: [US-CA]
cities: ["San Francisco"]
reach: local
format: hybrid
cost_model: unverified
who_can_join: women-focused-open-to-all
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/RenaissanceEntrepreneurshipCenter
  - https://www.twitter.com/RenCenter_
  - https://www.linkedin.com/company/renaissance-entrepreneurship-center/
  - https://www.instagram.com/rencenter
event_platforms:
  - platform: own-site
    url: https://rencenter.org/events/?ical=1
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rencenter.org/events/month/
    note: "Mentioned briefly on https://rencenter.org/events/month/ on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rencenter.org/san-francisco-soma-wbc/
    note: "Confirmed on official page (https://rencenter.org/san-francisco-soma-wbc/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women's business centre search; Women Mean Business: Wrap, Reflect & Rise – A Year-End Business Reset, Thu 17 Dec 2026, 3:30–5pm, El Dorado Latin Fusion, 701 Folsom St, San Francisco, free (its events list) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rencenter.org/san-francisco-soma-wbc/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://rencenter.org/san-francisco-soma-wbc/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://rencenter.org/san-francisco-soma-wbc/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://rencenter.org/san-francisco-soma-wbc/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://rencenter.org/san-francisco-soma-wbc/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rencenter.org/events/month/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rencenter.org/programs-services/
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
contact_url: https://rencenter.org/contact-us/
---

# Renaissance Women's Business Center (San Francisco SoMa)

## The spill

Filed from `registry/candidates.md` (US (San Francisco; serves the Bay Area), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [WBC page](https://rencenter.org/san-francisco-soma-wbc/), opened 2026-12-11 morning): "funded through a cooperative agreement with the U.S. Small Business Administration (SBA), Office of Women's Business Ownership"; "business training, counseling, access to capital and markets"; programs named Start Smart, Business Planning, Business Incubation, Women Mean Business and Coffee and Community; free Zoom workshops through January 2027; a Women's Leadership Council. "Our programs are open to all" while emphasizing women. SBA-funded women's business centre, primary (Zoe, 2026-12-10). Seen in search last run; traced this run.

Additional notes from backfill:
- Listed classes (Jan 12 and Feb 18, 2027) are upcoming, outside the 12-month window.
- Career stages (2026-12-29): Renaissance Women's Business Center (San Francisco SoMa) says "Our programs are open to all and are committed to welcoming entrepreneurs of every background, identity, and experience." (`founder`). Source: https://rencenter.org/san-francisco-soma-wbc/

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
