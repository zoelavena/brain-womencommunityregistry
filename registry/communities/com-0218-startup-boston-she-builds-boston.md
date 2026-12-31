---
id: com-0218
type: community
name: "Startup Boston — She Builds Boston"
url: https://www.startupbos.org/
regions: [US-MA]
cities: [Boston]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [tech]
focus_areas: [hardware-engineering, tech-entrepreneurship]
event_platforms:
  - platform: own-site
    url: https://www.startupbos.org/directory/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.startupbos.org/
    note: "Confirmed on official page (https://www.startupbos.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-11
  city: Boston
  url: https://luma.com/oaqdtmbe
  title: "Cofounder Matching: Meet Your Future Founding Team"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Startup Boston's December events list (opened); She Builds Boston, Wed 9 Dec 2026 (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.startupbos.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.startupbos.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/oaqdtmbe
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.startupbos.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.startupbos.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.startupbos.org/directory/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.startupbos.org/sbw2026/side-events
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
join_url: https://www.startupbos.org/join-mailing-list
contact_url: https://www.startupbos.org/contact-us
---

# Startup Boston — She Builds Boston

## The spill

Filed from `registry/candidates.md` (US (Boston), found 2026-12-13) during the December 2026 candidate clean-up.

V (community-run [Luma page](https://luma.com/6843s351) and Startup Boston's [December list](https://www.startupbos.org/post/december-2026-top-startup-events-in-boston), opened 2026-12-13 morning): "a monthly coffee mixer for female founders and women in growth mode", "exclusively for founders and co-founders of tech, hardware, life sciences or product-based startups", plus "female investors" (December list). A program inside Startup Boston, which is not women-specific (see Borderline). Not the same as the building-industry group of the same name (see Out of scope). U: cost.

Additional notes from backfill:
- Homepage does not mention She Builds Boston; it describes the annual Startup Boston Week conference without a date.
- Career stages (2026-12-29): Startup Boston — She Builds Boston says "resources to help founders and teams start and scale their companies." (`founder`). Source: https://www.startupbos.org/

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
