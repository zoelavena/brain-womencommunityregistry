---
id: com-0236
type: community
name: "The WICT Network: Southern California"
url: https://www.socalwict.org/
regions: [US-CA]
cities: ["Beverly Hills"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [tech-leadership]
socials:
  - https://www.instagram.com/wictsocal
  - https://www.linkedin.com/groups/90502/
  - https://www.facebook.com/WICTSoCal
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/29098101817
offers:
  - type: newsletter
    claim: "Monthly newsletter"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.socalwict.org/
    note: "Confirmed on official page (https://www.socalwict.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-02-19
  city: "Beverly Hills"
  url: https://www.eventbrite.com/e/31st-annual-lea-awards-celebrating-leadership-excellence-advocacy-tickets-2005497623378
  title: "31st Annual LEA Awards: Celebrating Leadership, Excellence & Advocacy"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: lawomenleaders.org Los Angeles directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.socalwict.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/31st-annual-lea-awards-celebrating-leadership-excellence-advocacy-tickets-2005497623378
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.socalwict.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.socalwict.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/29098101817
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.socalwict.org/about-membership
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
join_url: https://www.socalwict.org/about-membership
newsletter_url: https://us5.list-manage.com/survey?u=68e93eaf9fb2148830bfe8e1a&amp;id=6268ff50da&amp;attribution=false
---

# The WICT Network: Southern California

## The spill

Filed from `registry/candidates.md` (US (Southern California: Los Angeles, Beverly Hills), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://www.socalwict.org/), opened 2026-12-23 morning through the page reader): "At The WICT Network: Southern California, we are more than just a professional network—we are a catalyst for career growth, leadership development and industry influence." "Our 2,400+ membership reach"; members "diverse, 86% female and 14% male", from media, entertainment and technology companies. Podcast "WICT Wisdom"; LEA Awards. Event announced: Friday, February 19, 2027, 11:00 AM–2:00 PM, Beverly Hills Hotel; general admission $306, early bird $256 through January 15, 2027. Media and technology industry network; borderline: industry field (media, entertainment, telecom), tech-adjacent?

Additional notes from backfill:
- Event promoted is Friday, February 19, 2027, outside the events window. Its tickets: General Admission regular $306, early bird $256; WICT Members regular $289, early bird $239 (currency not stated).

Logo on file: `registry/logos/the-wict-network-southern-california.png`.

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
