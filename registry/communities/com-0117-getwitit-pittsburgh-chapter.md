---
id: com-0117
type: community
name: "getWITit — Pittsburgh chapter"
url: https://getwitit.org/chapters/pittsburgh
org_type: chapter
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/getwititpittsburgh/
  - https://www.facebook.com/getwititpittsburgh
event_platforms:
  - platform: own-site
    url: https://getwitit.org/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://getwitit.org/chapters/pittsburgh
    note: "Confirmed on official page (https://getwitit.org/chapters/pittsburgh) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://getwitit.org/chapters/pittsburgh
    note: "Confirmed on official page (https://getwitit.org/chapters/pittsburgh) on 2026-12-31."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://getwitit.org/chapters/pittsburgh
    note: "Confirmed on official page (https://getwitit.org/chapters/pittsburgh) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-09-24
      title: "Building the Future with CMUiii: Women's Pathways to Innovation"
      url: https://getwitit.org/events
      city: Pittsburgh
    - date: 2026-11-05
      title: "Pittsburgh WITCON 2026: Ten Years of Unifying Tech"
      url: https://getwitit.org/events
      city: Pittsburgh
    - date: 2026-12-16
      title: "getWITit PGH: Merry Mentoring"
      url: https://getwitit.org/events
      city: Pittsburgh
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: getWITit Pittsburgh event search (Merry Mentoring); Women in Technology: Perspectives Across Career Stages on Humanitix (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://getwitit.org/chapters/pittsburgh
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://getwitit.org/chapters/pittsburgh
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://getwitit.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://getwitit.org/catalyst-leadership-program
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
---

# getWITit — Pittsburgh chapter

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh), found 2026-12-29) during the December 2026 candidate clean-up.

V ([chapter page](https://getwitit.org/chapters/pittsburgh) and [events](https://getwitit.org/events); opened 2026-12-29 morning): brings together professionals, leaders, allies and aspiring technologists in Pittsburgh; since 2021, claims 2,700+ members. Local community events, newsletter, national Slack, WITCON conference. Likely chapter of getWITit; sister row: getWITit (NY & NJ chapter). Chapter page shows no upcoming events. U: cost.

Additional notes from backfill:
- Likely chapter of getWITit. Only events labelled Pittsburgh on the national events page are recorded. The Catalyst Leadership Development Program is named as an offer but its Pittsburgh schedule was not checked. A LinkedIn admin link and personal LinkedIn links were left out.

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
