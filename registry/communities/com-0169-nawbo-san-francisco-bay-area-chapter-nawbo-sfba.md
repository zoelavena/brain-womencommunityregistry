---
id: com-0169
type: community
name: "NAWBO San Francisco Bay Area chapter (NAWBO-SFBA)"
url: https://nawbo.org/events/category/chapter/san-francisco-bay-area
org_type: chapter
regions: [US-CA]
reach: local
format: hybrid
cost_model: unverified
career_stages: [student, founder]
top_career_stage: student
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://nawbo.org/events
offers:
  - type: networking-events
    claim: "Monthly meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo.org/events/category/chapter/san-francisco-bay-area
    note: "Confirmed on official page (https://nawbo.org/events/category/chapter/san-francisco-bay-area) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
next_event:
  date: 2027-01-05
  url: https://nawbo.org/event/ai-learning-lab-exploring-muse-ai-for-your-business-jan-2027/
  title: "AI Learning Lab: Exploring AI for Your Business (Jan 2027)"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: NAWBO-SFBA Virtual Lunch & Learn, Thu 17 Dec 2026 (NAWBO events page, opened); a Holiday Market at One Market Plaza appeared in search only (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbo.org/events/category/chapter/san-francisco-bay-area
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://nawbo.org/events/category/chapter/san-francisco-bay-area
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://nawbo.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://nawbo.org/membership
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://nawbo.org/about
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://nawbo.org/events/category/chapter/san-francisco-bay-area
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo.org/advocacy/news-events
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
join_url: https://nawbo.org/membership
contact_url: https://nawbo.org/contact-us
---

# NAWBO San Francisco Bay Area chapter (NAWBO-SFBA)

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [NAWBO chapter events page](https://nawbo.org/events/category/chapter/san-francisco-bay-area), opened 2026-12-10 morning): one December event listed, the Virtual Lunch & Learn on 17 Dec 2026. The National Association of Women Business Owners chapter for the Bay Area; also a Meetup group (not opened). Women's business, so primary. U: chapter site, dues, what membership offers.

Additional notes from backfill:
- Chapter events listing; no dated events in the window captured.
- Career stages (2026-12-29): NAWBO San Francisco Bay Area chapter (NAWBO-SFBA) says "For students or early-stage entrepreneurs" (`student`). Source: https://nawbo.org/membership
- Career stages (2026-12-29): NAWBO San Francisco Bay Area chapter (NAWBO-SFBA) says "NAWBO seeks full participation in the organization by all business owners who support our mission to empower women entrepreneurs" (`founder`). Source: https://nawbo.org/about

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

- From first-touch notes (unverified): chapter site, dues, what membership offers.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
