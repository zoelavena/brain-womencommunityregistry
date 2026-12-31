---
id: com-0206
type: community
name: "Salt Lake City Women Leaders Association"
url: https://slcwomenleaders.org/
org_type: chapter
regions: [US-UT]
cities: ["Salt Lake City"]
reach: local
format: in-person
cost_model: unverified
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund'; terms not stated on the homepage; Members can give notice of cancellation at any time; it takes effect at the end of the current subscription period."
  free_trial: not-stated
  expensable: not-stated
career_stages: [founder, returner]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/womenleadersassociation
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://slcwomenleaders.org/
    note: "Mentioned briefly on https://slcwomenleaders.org/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah women professionals search; WomenRising Fall 2026, Wed 16 Dec 2026, 11am–2pm MT, live virtual (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://slcwomenleaders.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://slcwomenleaders.org/subscriberagreement.html
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://slcwomenleaders.org/questions.html
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://slcwomenleaders.org/questions.html
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://slcwomenleaders.org/schedule.html
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://slcwomenleaders.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://slcwomenleaders.org/index.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://slcwomenleaders.org/schedule.html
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
join_url: https://slcwomenleaders.org/schedule.html
---

# Salt Lake City Women Leaders Association

## The spill

Filed from `registry/candidates.md` (US (Salt Lake City; online), found 2026-12-12) during the December 2026 candidate clean-up.

V (official [homepage](https://slcwomenleaders.org/index.html), opened 2026-12-12 morning): "Chapter of the Women Leaders Association"; "A Half-Day Women's Leadership & Empowerment Conference for SLC" with speakers from large companies. Same family as the Silicon Valley row above and the utwomenleaders.org directory. U: membership or conference only, cost. Undecided: community or conference business.

Additional notes from backfill:
- Career stages (2026-12-29): Salt Lake City Women Leaders Association says "Professional-development and networking association for working women and women business owners" (`founder`). Source: https://slcwomenleaders.org/questions.html
- Career stages (2026-12-29): Salt Lake City Women Leaders Association says "We provide career re-entry support" (`returner`). Source: https://slcwomenleaders.org/schedule.html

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

- From first-touch notes (unverified): membership or conference only, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
