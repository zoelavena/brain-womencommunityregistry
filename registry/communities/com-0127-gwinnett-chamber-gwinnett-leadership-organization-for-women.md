---
id: com-0127
type: community
name: "Gwinnett Chamber — Gwinnett Leadership Organization for Women (GLOW)"
url: https://gwinnettchamber.org/glow/
regions: [US-GA]
reach: provincial-state
cost_model: unverified
career_stages: [executive]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [tech-leadership]
event_platforms:
  - platform: own-site
    url: https://web.gwinnettchamber.org/events
  - platform: own-site
    url: https://web.gwinnettchamber.org/events?OE=True
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://gwinnettchamber.org/glow/
    note: "Confirmed on official page (https://gwinnettchamber.org/glow/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://gwinnettchamber.org/glow/
    note: "Confirmed on official page (https://gwinnettchamber.org/glow/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta chamber women's network search (GLOW page in results) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://gwinnettchamber.org/glow/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://gwinnettchamber.org/glow/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://gwinnettchamber.org/glow/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://gwinnettchamber.org/glow/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://web.gwinnettchamber.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://gwinnettchamber.org/programs/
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
format: hybrid
join_url: https://gwinnettchamber.org/join-the-chamber/
contact_url: https://gwinnettchamber.org/meet-the-team
---

# Gwinnett Chamber — Gwinnett Leadership Organization for Women (GLOW)

## The spill

Filed from `registry/candidates.md` (US (Gwinnett County and metro Atlanta, Georgia), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [GLOW page](https://gwinnettchamber.org/glow/), opened 2026-12-16 morning): "GLOW empowers women executives and professionals through dynamic programs that combine networking, leadership development, and business growth opportunities in Gwinnett and the metro Atlanta region." Listed events: Sunset Reception Cruise (September 29) and Reception Benefitting Home of Hope at Gwinnett Children's Shelter (December 2); a chamber news item on 26 Oct 2026 reports a GLOW lunch. "Gwinnett County and metro Atlanta professional women who want to build meaningful connections. Attendees should be age 21+." Chamber-run women's network, primary (Zoe 2026-12-09). U: attendee cost, year of the listed dates.

Additional notes from backfill:
- Dates shown (December 4, October 26, October 1, June 17, 2026) sit beside related articles and are not confirmed as event dates, so none are counted. Dollar amounts are sponsorship levels, not prices.
- Career stages (2026-12-29): Gwinnett Chamber — Gwinnett Leadership Organization for Women (GLOW) says "GLOW empowers women executives and professionals through dynamic programs that combine networking" (`executive`). Source: https://gwinnettchamber.org/glow/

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

- From first-touch notes (unverified): attendee cost, year of the listed dates.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
