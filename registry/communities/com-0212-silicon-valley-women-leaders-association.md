---
id: com-0212
type: community
name: "Silicon Valley Women Leaders Association"
url: https://svwomenleaders.org/
regions: [US-CA]
reach: provincial-state
format: in-person
cost_model: unverified
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund' and 'View Receipt or Invoice'; terms not stated on the homepage; Members can notify Customer Services of cancellation at any time; cancellation takes effect at the end of the current subscription period."
  free_trial: not-stated
  expensable: receipts-only
career_stages: [returner]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/womenleadersassociation
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://svwomenleaders.org/
    note: "Mentioned briefly on https://svwomenleaders.org/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Silicon Valley women-in-tech search; WomenRising 2026, Wed 16 Dec 2026, 10am–1pm PT, live virtual (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://svwomenleaders.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://svwomenleaders.org/subscriberagreement.html
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://svwomenleaders.org/questions.html
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://svwomenleaders.org/schedule.html
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://svwomenleaders.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://svwomenleaders.org/index.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://svwomenleaders.org/schedule.html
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
org_type: chapter
join_url: https://svwomenleaders.org/schedule.html
---

# Silicon Valley Women Leaders Association

## The spill

Filed from `registry/candidates.md` (US (Silicon Valley; online), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [homepage](https://svwomenleaders.org/index.html), opened 2026-12-10 morning): "A Half-Day Leadership & Empowerment Conference for SV Women", across industries, with speakers from large companies. U: whether there is a membership or only a conference; a San Francisco Women Leaders Association (sfwomenleaders.com) and a New York directory (nywomenleaders.org) appeared in search and were not opened. Undecided: community or conference business.

Additional notes from backfill:
- Career stages (2026-12-29): Silicon Valley Women Leaders Association says "Our career re-entry support, skill refresh programs and workshops teach South Bay returners to frame gaps as strengths" (`returner`). Source: https://svwomenleaders.org/schedule.html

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

- From first-touch notes (unverified): whether there is a membership or only a conference; a San Francisco Women Leaders Association (sfwomenleaders.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
