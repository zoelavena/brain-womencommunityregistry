---
id: com-0069
type: community
name: "Blackbird House (Blackbird Collective)"
url: https://www.blackbird.house/
regions: [US-CA]
cities: ["Culver City", "Los Angeles"]
reach: local
format: hybrid
cost_model: unverified
audience_focus: [women-of-colour]
focus_areas: [software-engineering]
socials:
  - https://www.linkedin.com/company/blackbird-collective-pbc/
  - https://www.instagram.com/the.blackbird.house
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.blackbird.house/
    note: "Mentioned briefly on https://www.blackbird.house/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Walking Talking Dollars: Women Founders + Funders Morning Walk, Thu 15 Oct 2026, LA ([Tech Week](https://www.tech-week.com/calendar/la/events/walking-talking-dollars-women-founders-funders-morning-walk-9b5a42a1-55ce-4fa9-b041-bd8daf2b99f3)); also The Blackbird Lounge, Women's Wealth Room: Money, Tech & AI (16 Oct, LA) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.blackbird.house/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.blackbird.house/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.blackbird.house/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackbird.house/private-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackbird.house/membership/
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
join_url: https://www.blackbird.house/membership
contact_url: https://www.blackbird.house/enquire
newsletter_url: https://www.blackbird.house/newsletter
---

# Blackbird House (Blackbird Collective)

## The spill

Filed from `registry/candidates.md` (US (Culver City, Los Angeles), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.blackbird.house/) and [membership page](https://www.blackbird.house/membership/), opened 2026-12-24): "a private work & wellbeing collective for ambitious women of color & allies"; membership tiers include a virtual platform, curated quarterly salons and events; Bower Desk "From $995 Monthly", Founding Visionary Society "From $2475 to $3475 Annually", by application. A members' coworking collective. Culver City from press coverage in search, not from the pages read. U: programming calendar. Decision: coworking membership, a community?

Additional notes from backfill:
- Page says Blackbird has 'five membership opportunities'; no amounts on this page. No dated events shown.

Logo on file: `registry/logos/blackbird-house-blackbird-collective.png`.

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

- From first-touch notes (unverified): programming calendar.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
