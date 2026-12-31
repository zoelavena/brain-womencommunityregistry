---
id: com-0174
type: community
name: "NEW Women's Business Center (NEW-WBC)"
url: https://www.new-wbc.org/
regions: [US-CA]
cities: ["Los Angeles: Van Nuys", "Huntington Park", "East LA"]
format: hybrid
cost_model: free
price_tiers:
  - name: "Remote webinars and on-demand courses"
    kind: program-fee
    amount: 0
    includes: "Free remote webinars and registrations for on-demand courses for members"
    basis: claimed
sectors: [tech, cross-industry]
focus_areas: [data-ai]
offers:
  - type: courses-training
    claim: "On-demand courses"
    delivered: unchecked
    schedule:
      frequency: on-demand
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle women's business center search turned up its webinar \"Ask Your SBA Questions\", Wed 9 Dec 2026 (Eventbrite, search only) (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.new-wbc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# NEW Women's Business Center (NEW-WBC)

## The spill

Filed from `registry/candidates.md` (US (Los Angeles: Van Nuys, Huntington Park, East LA), found 2026-12-12) during the December 2026 candidate clean-up.

V (official [homepage](https://www.new-wbc.org/), opened 2026-12-12 morning, through a page reader; plain fetch got HTTP 403): "NEW-WBC offers free remote webinars and registrations for on-demand courses for every single one of our members"; upcoming Spanish-language workshops in January 2027 (for example, an AI webinar on 14 Jan 2027); headquarters in Van Nuys. Found early: Los Angeles is later in the rollout. U: SBA funding (likely).

Additional notes from backfill:
- Upcoming events listed are in January 2027, outside the events window. Testimonials ignored.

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

- Skipped on 2026-12-31: robots.txt HTTP 403.
- From first-touch notes (unverified): SBA funding (likely).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
