---
id: com-0219
type: community
name: "Staten Island Chamber of Commerce — Leading Ladies Collective"
url: https://www.sichamber.com/leadingladies
regions: [US-NY]
cities: ["New York City"]
reach: provincial-state
format: in-person
cost_model: free
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
  capacity: 12
event_platforms:
  - platform: own-site
    url: https://www.sichamber.com/events
  - platform: own-site
    url: https://www.sichamber.com/events/bota-supper-club-grand-opening-ribbon-cutting
offers:
  - type: networking-events
    claim: "Leading Ladies Collective"
    delivered: verified
    schedule:
      frequency: monthly
    program_structure:
      duration: "Once per month, in person, for six months"
      cohort_size: 12
      meeting_frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.sichamber.com/leadingladies
    note: "Confirmed on official page (https://www.sichamber.com/leadingladies) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Staten Island women in business search; the chamber's news page on the second cohort's closing celebration, Thu 29 Jan 2026 (search only) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.sichamber.com/leadingladies
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.sichamber.com/leadingladies
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.sichamber.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.sichamber.com/join-the-chamber
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.sichamber.com/leadingladies
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.sichamber.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.sichamber.com/events/bota-supper-club-grand-opening-ribbon-cutting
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
org_type: nonprofit
join_url: https://www.sichamber.com/join-the-chamber
contact_url: https://www.sichamber.com/contact
---

# Staten Island Chamber of Commerce — Leading Ladies Collective

## The spill

Filed from `registry/candidates.md` (US (New York City, Staten Island), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [Leading Ladies Collective page](https://www.sichamber.com/leadingladies), opened 2026-12-17 morning through the page reader; plain fetch showed only navigation): "a first-of-its-kind initiative for the organization"; selects "twelve Staten Island women business owners" for monthly in-person sessions for six months on leadership, financial and digital literacy, networking; mentorship from local experts. "Applications for 2027 are open until 12/27/2026." Chamber women's program, so primary (Zoe, 2026-12-09). U: cost to participants.

Additional notes from backfill:
- Program selects twelve Staten Island women business owners. "Applications that pass the initial screening will be evaluated based on selection criteria." Applications for 2027 are open until 12/27/2026. No price shown.
- Career stages (2026-12-29): Staten Island Chamber of Commerce — Leading Ladies Collective says "Built for the passionate and relentless small business owners who never clock out" (`founder`). Source: https://www.sichamber.com/join-the-chamber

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

- From first-touch notes (unverified): cost to participants.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
