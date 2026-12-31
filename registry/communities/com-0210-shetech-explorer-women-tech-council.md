---
id: com-0210
type: community
name: "SheTech Explorer (Women Tech Council)"
url: https://www.shetechexplorer.com/
regions: [US-UT]
cities: [Sandy]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [student]
top_career_stage: student
sectors: [tech]
focus_areas: [tech-leadership]
socials:
  - https://www.facebook.com/shetechexplorer
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.shetechexplorer.com/
    note: "Confirmed on official page (https://www.shetechexplorer.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-03-02
  city: Sandy
  url: https://www.shetechexplorer.com/
  title: "Explorer Day"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: SheTech Explorer Day, Tue 2 Mar 2027, 8am–1pm, Sandy (homepage); the 2026 edition was 24 Feb 2026 (news, not opened) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.shetechexplorer.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/students/explorer-day
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.shetechexplorer.com/students/leadership-board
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
join_url: https://www.shetechexplorer.com/students/leadership-board
contact_url: https://www.shetechexplorer.com/about/contact-us
newsletter_url: https://forms.gle/fobfk6VhPzqoUKzQA
---

# SheTech Explorer (Women Tech Council)

## The spill

Filed from `registry/candidates.md` (US (Sandy and statewide, Utah), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://www.shetechexplorer.com/), opened 2026-12-11 morning): "a hands-on tech conference for high school girls"; "Free for all students"; year-round: a Student Board, a Media Internship, a Thanksgiving Point Internship and a Summer Exploration Internship, and "monthly events". A search excerpt of its Explorer Day page shows "Feb 2027 / 9-1 PM" instead (U). Girls' program run by Women Tech Council, primary.

Additional notes from backfill:
- Hands-on tech conference for high school girls; no date shown.
- Career stages (2026-12-29): SheTech Explorer (Women Tech Council) says "Free for all students" (`student`). Source: https://www.shetechexplorer.com/

Logo on file: `registry/logos/shetech-explorer-women-tech-council.svg`.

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

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
