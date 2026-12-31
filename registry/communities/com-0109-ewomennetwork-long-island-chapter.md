---
id: com-0109
type: community
name: "eWomenNetwork — Long Island Chapter"
url: https://www.ewomennetwork.com/chapters/713
org_type: chapter
regions: [US-NY]
reach: local
format: hybrid
cost_model: unverified
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/ewnlongisland
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
offers:
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.ewomennetwork.com/chapters/713, https://www.ewomennetwork.com/event, https://www.ewomennetwork.com/page/opt-in/long-island-713)."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.ewomennetwork.com/chapters/713, https://www.ewomennetwork.com/event, https://www.ewomennetwork.com/page/opt-in/long-island-713)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ewomennetwork.com/event
    note: "Confirmed on official page (https://www.ewomennetwork.com/event) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed under Long Island; also in the Long Island women's business networking event search (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ewomennetwork.com/chapters/713
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/713
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/713
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/713
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/page/opt-in/long-island-713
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
join_url: https://www.ewomennetwork.com/join-platinum
contact_url: https://www.ewomennetwork.com/contactus
---

# eWomenNetwork — Long Island Chapter

## The spill

Filed from `registry/candidates.md` (US (Long Island, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [chapter page](https://www.ewomennetwork.com/chapters/713), opened 2026-12-24 morning): "Long Island's Premier Women's Entrepreneur Network"; a managing director is named, unlike the New York City, Brooklyn and Westchester chapters logged as leads. Upcoming local events: Strategic Online Business Introductions, 13 Jan 2027 (online mastermind "Wisdom Circle", up to 12 entrepreneurs); FOCUS with Donna Drake, 21 Jan 2027; PLATINUM Summit 2027, 23 Feb 2027. U: membership cost.

Additional notes from backfill:
- Upcoming local events listed are January 13, January 21, February 23, May 12 and August 4, 2027, outside the events window. No chapter prices shown.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
