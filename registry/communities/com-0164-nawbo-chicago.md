---
id: com-0164
type: community
name: "NAWBO Chicago"
url: https://nawbo.org/chicago/
regions: [US-IL]
cities: [Chicago]
reach: local
format: in-person
cost_model: free
career_stages: [student, founder]
top_career_stage: student
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://nawbo.org/chicago/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo.org/chicago/
    note: "Confirmed on official page (https://nawbo.org/chicago/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo.org/chicago/
    note: "Confirmed on official page (https://nawbo.org/chicago/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: chicagowomenleaders.org Chicago directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbo.org/chicago/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://nawbo.org/chicago/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://nawbo.org/chicago/membership/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://nawbo.org/chicago/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://nawbo.org/chicago/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/chicago/news-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/chicago/membership/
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
join_url: https://nawbo.org/chicago/membership/
contact_url: https://nawbo.org/chicago/contact/
---

# NAWBO Chicago

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [chapter page](https://nawbo.org/chicago/), opened 2026-12-23 morning through the page reader): "We are A Community of Women Entrepreneurs Committed to Helping Each Other Learn, Grow, and Prosper." Business development training and resources, advocacy, "One-of-A-Kind Mentoring Program". Member spotlights dated Nov 25 and Dec 22, 2026. U: dues, dated events.

Additional notes from backfill:
- Dated items are news posts. Mentions a mentoring program. No prices shown.
- Career stages (2026-12-29): NAWBO Chicago says "For students or early-stage entrepreneurs" (`student`). Source: https://nawbo.org/chicago/membership/
- Career stages (2026-12-29): NAWBO Chicago says "A Community of Women Entrepreneurs Committed to Helping Each Other Learn, Grow, and Prosper." (`founder`). Source: https://nawbo.org/chicago/

Logo on file: `registry/logos/nawbo-chicago.png`.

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

- From first-touch notes (unverified): dues, dated events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
