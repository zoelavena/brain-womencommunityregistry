---
id: com-0208
type: community
name: "Seattle AWIS (Association for Women in Science, Seattle chapter)"
url: https://seattleawis.org/
org_type: chapter
regions: [US-WA]
cities: [Seattle]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Monthly Events Series"
    kind: event-ticket
    amount: 0
    period: per-event
    basis: claimed
who_can_join: women-focused-open-to-all
sectors: [tech, stem]
focus_areas: [engineering, science-research]
socials:
  - https://www.facebook.com/SeattleAWIS
  - https://www.linkedin.com/company/28184903/
  - https://www.twitter.com/seattleawis
event_platforms:
  - platform: own-site
    url: https://seattleawis.org/events/
  - platform: own-site
    url: https://seattleawis.org/past-events/
offers:
  - type: networking-events
    claim: "Monthly Events Series"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://seattleawis.org/
    note: "Confirmed on official page (https://seattleawis.org/) on 2026-12-31."
  - type: mentorship
    claim: "Group Mentoring Program"
    delivered: verified
    program_structure:
      pairing: group
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://seattleawis.org/
    note: "Confirmed on official page (https://seattleawis.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-20
  city: Seattle
  url: https://seattleawis.org/event/alternative-careers-in-science-panel-discussion-with-science-professionals/
  title: "Alternative Careers in Science – Panel Discussion with Science Professionals"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle women in STEM search; Seattle AWIS Holiday Social, Wed 16 Dec 2026, 6–8pm, Ravenna Brewing Co ([events page](https://seattleawis.org/events/), opened; also its Luma page in search) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://seattleawis.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://seattleawis.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://seattleawis.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://seattleawis.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://seattleawis.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://seattleawis.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://seattleawis.org/past-events/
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
join_url: https://seattleawis.org/membership/
---

# Seattle AWIS (Association for Women in Science, Seattle chapter)

## The spill

Filed from `registry/candidates.md` (US (Seattle), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://seattleawis.org/) and [events page](https://seattleawis.org/events/), opened 2026-12-13 morning): the chapter's mission is "to advance the careers of women in science and technology and promote the participation of girls in the sciences", "since 1985"; a free monthly events series (September to May) that is "open to all"; GEMS (Girls in Engineering Math and Science) for "7th and 8th grade girls at Seattle public schools"; scholarships ("over $250,000" since 1991); a group mentoring program. A chapter of AWIS, a national women-in-STEM association. U: chapter membership cost.

Additional notes from backfill:
- Page says the monthly events series is free and "Events are open to all!" Dated events are on a calendar that was not opened.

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

- From first-touch notes (unverified): chapter membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
