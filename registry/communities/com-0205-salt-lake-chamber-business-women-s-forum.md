---
id: com-0205
type: community
name: "Salt Lake Chamber — Business Women's Forum"
url: https://slchamber.com/signature-programs/business-womens-forum/
org_type: nonprofit
regions: [US-UT]
cities: ["Salt Lake City"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech, cross-industry]
focus_areas: [data-ai]
event_platforms:
  - platform: own-site
    url: https://slchamber.com/events-programs/
offers:
  - type: networking-events
    claim: "Annual Meeting"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://slchamber.com/signature-programs/business-womens-forum/
    note: "Confirmed on official page (https://slchamber.com/signature-programs/business-womens-forum/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-26
  url: https://business.slchamber.com/events/details/business-women-s-forum-2026-from-buzzword-to-tool-how-women-business-leaders-are-actually-using-ai-15866?calendarMonth=2026-10-01
  title: "Generations of Generosity: How Giving Back Strengthens Businesses and Communities"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: utwomenleaders.org Utah women's business networking directory (hosted by the Utah Chapter of the Women Leaders Association; list in an embedded altlink.org iframe), read in a browser; first touch 2026-12-12 on its own page (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://slchamber.com/signature-programs/business-womens-forum/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://slchamber.com/signature-programs/business-womens-forum/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://slchamber.com/signature-programs/business-womens-forum/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://slchamber.com/events-programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://slchamber.com/how-to-use-the-community-calendar/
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
join_url: https://slchamber.com/membership/
contact_url: https://business.slchamber.com/contact
---

# Salt Lake Chamber — Business Women's Forum

## The spill

Filed from `registry/candidates.md` (US (Salt Lake City, Utah), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [BWF page](https://slchamber.com/signature-programs/business-womens-forum/), opened 2026-12-12 morning): "The Business Women's Forum (BWF), a program of the Salt Lake Chamber, helps local businesswomen develop professionally and personally, and provides networking opportunities through a series of bi-monthly luncheons and mixers." Each event has a local speaker, roundtable discussions and a nonprofit spotlight; a listed panel is "From Buzzword to Tool: How Women Business Leaders Are Actually Using AI" (date not shown in the text read). The chamber also runs the Women & Business Conference and ATHENA Awards Luncheon. U: cost, event dates.

Additional notes from backfill:
- Page has a membership 'Application' link; whether joining is selective is not stated.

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

- From first-touch notes (unverified): cost, event dates.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
