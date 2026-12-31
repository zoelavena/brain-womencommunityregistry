---
id: com-0235
type: community
name: "The SWELL (Seattle women entrepreneurs leading and lifting)"
url: https://swellincubator.com/
regions: [US-WA]
cities: [Seattle, "SURF Incubator"]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Thursday Drop-in"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Every Thursday, 9:30 to 11:30 AM, at SURF Incubator"
    basis: claimed
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/swellincubator
  - https://www.linkedin.com/company/143002366/
  - https://www.facebook.com/1276163402249893
  - https://www.youtube.com/channel/UClm5Vs_B1X82jsnlCiiJc4g
event_platforms:
  - platform: own-site
    url: https://swellincubator.com/events
  - platform: Luma
    url: https://luma.com/calendar/cal-TfOAX83yUAxlmUc
  - platform: Luma
    url: https://luma.com/theswell-7ty7
  - platform: Luma
    url: https://luma.com/theswell-3o1j
offers:
  - type: networking-events
    claim: "Thursday Drop-in"
    delivered: verified
    schedule:
      frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://swellincubator.com/events
    note: "Confirmed on official page (https://swellincubator.com/events) on 2026-12-31."
  - type: courses-training
    claim: "Rhythm Accelerator"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      duration: "Eight working weeks, Monday and Friday sessions by video"
      intake: "Applications by December 29, 2026; cohort starts Monday, January 11, 2027"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://swellincubator.com/
    note: "Confirmed on official page (https://swellincubator.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-05
  city: Seattle
  url: https://luma.com/theswell-7ty7
  title: "Fundraising for the Rest of Us: Ask Me Anything"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle women founders search (a GeekWire story, 6 Oct 2026, opened, named it); accelerator cohort starts Mon 11 Jan 2027, applications by 29 Dec 2026 (homepage) (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://swellincubator.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://swellincubator.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://swellincubator.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://swellincubator.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://swellincubator.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://swellincubator.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://swellincubator.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/theSWELL?k=c
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0235-coh-001
    name: "Rhythm Accelerator"
    kind: program
    closes_date: 2026-12-29
    starts_date: 2027-01-11
    cycle_status: closed
    source_url: https://swellincubator.com/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
org_type: nonprofit
who_can_join: women-focused-open-to-all
join_url: https://swellincubator.com/join
---

# The SWELL (Seattle women entrepreneurs leading and lifting)

## The spill

Filed from `registry/candidates.md` (US (Seattle; SURF Incubator), found 2026-12-12) during the December 2026 candidate clean-up.

V (official [homepage](https://swellincubator.com/), opened 2026-12-12 morning): "A women's founder community in Seattle"; an eight-week in-person accelerator at SURF Incubator "Open to SWELL members and non-members"; "Built for women founders, open to anyone aligned with the mission"; a podcast. From GeekWire only (U on the official site): "A membership costs $200 a month", 53 members, capped at 75.

Additional notes from backfill:
- Membership tiers "Rise" and "Belong" are named, with no prices shown. The Women in Tech Regatta week, March 22 to 26, 2027, is outside the events window.
- Career stages (2026-12-29): The SWELL (Seattle women entrepreneurs leading and lifting) says "A community for women founders in Seattle" (`founder`). Source: https://swellincubator.com/

Logo on file: `registry/logos/the-swell-seattle-women-entrepreneurs-leading-and-lifting.png`.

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

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
