---
id: com-0293
type: community
name: "Women X Foundation"
url: https://luma.com/dd29yl9o
regions: [US-MA]
cities: [Boston]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Boston AI Impact Summit 2026 session ticket"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free to attend; each themed session needs a separate free ticket"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/womenx_official
  - https://www.linkedin.com/company/womenx-foundation/
event_platforms:
  - platform: Luma
    url: https://luma.com/dd29yl9o
offers:
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://luma.com/dd29yl9o, https://luma.com/discover, https://luma.com/pricing)."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/dd29yl9o
    note: "Confirmed on official page (https://luma.com/dd29yl9o) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/dd29yl9o
    note: "Confirmed on official page (https://luma.com/dd29yl9o) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-11
      title: "Boston AI Impact Summit 2026"
      url: https://luma.com/dd29yl9o
      city: Boston
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women in AI search; Boston AI Impact Summit 2026, Fri 11 Dec 2026, 1–6pm ET, Boston University Center for Computing & Data Sciences, free (community-run [Luma page](https://luma.com/dd29yl9o), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/dd29yl9o
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/dd29yl9o
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://luma.com/dd29yl9o
    kind: event-listing
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://luma.com/dd29yl9o
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/discover
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/pricing
    kind: event-listing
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

# Women X Foundation

## The spill

Filed from `registry/candidates.md` (US (Boston), found 2026-12-13) during the December 2026 candidate clean-up.

V (its Luma page, opened 2026-12-13 morning): "Women X connects today's female leaders with the next generation of women leaders, creating a community where knowledge, experiences, and opportunities are shared across generations"; the summit had three themed AI sessions and three networking periods. No own site found; a LinkedIn page seen in search (not opened). Not the same as WomenX (womenx.org, opened), which sells courses and fellowships. U: own site, membership, cost.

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

- From first-touch notes (unverified): own site, membership, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
