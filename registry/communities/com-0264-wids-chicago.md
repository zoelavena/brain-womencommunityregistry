---
id: com-0264
type: community
name: "WiDS Chicago"
url: https://widschicago.org/
regions: [US-IL]
cities: [Chicago]
reach: international
format: in-person
cost_model: free
price_tiers:
  - name: "Event ticket"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Ticket Cost: Free!'"
    basis: claimed
sectors: [tech, stem]
focus_areas: [data-ai, science-research]
socials:
  - https://www.linkedin.com/groups/14649018/
  - https://www.instagram.com/widschicago
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/women-in-data-science-chicago-18485710470
offers:
  - type: networking-events
    claim: "Annual in-person event"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://widschicago.org/
    note: "Confirmed on official page (https://widschicago.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-27
      title: "WiDS Chicago event (October 27, 2026)"
      url: https://widschicago.org/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago women in data search; WiDS Chicago regional conference, Tue 27 Oct 2026 (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://widschicago.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://widschicago.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://widschicago.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://widschicago.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/women-in-data-science-chicago-18485710470
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/wids-chicago-burtch-works-know-your-market-own-your-search-tickets-2002148774882
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers:
  - entry_id: com-0264-spk-001
    name: "Sanghamitra Goswami"
    company: Capgemini
    title: "Senior Director, Global Head Gen AI Solutions"
    event_date: 2026-10-27
    event_title: "WiDS Chicago Speakers"
    source_url: https://widschicago.org/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0264-spk-002
    name: "Alice Huang"
    company: "AI 2030 Chicago Women in AI"
    title: "Co-Chair & Program Manager"
    event_date: 2026-10-27
    event_title: "WiDS Chicago Speakers"
    source_url: https://widschicago.org/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0264-spk-003
    name: "Maggie Wolff"
    role: moderator
    event_date: 2026-10-27
    event_title: "WiDS Chicago Speakers"
    source_url: https://widschicago.org/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
---

# WiDS Chicago

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://widschicago.org/), opened 2026-12-15): "a series of networking & educational events including an annual, in-person event that is independently organized by local ambassadors of Women in Data Science Worldwide"; join its LinkedIn group, follow on Eventbrite. Same family as WiDS Puget Sound and WiDS Cambridge. Likely volunteer-run, tertiary question. U: cost.

Logo on file: `registry/logos/wids-chicago.png`.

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

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
