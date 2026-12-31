---
id: com-0110
type: community
name: "eWomenNetwork — Los Angeles Chapter"
url: https://www.ewomennetwork.com/chapters/los-angeles-588
org_type: chapter
regions: [US-CA]
cities: ["Calabasas / Los Angeles"]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.ewomennetwork.com/chapters/los-angeles-588, https://www.ewomennetwork.com/event, https://www.ewomennetwork.com/page/opt-in/los-angeles-588)."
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
found_via_note: "directory: lawomenleaders.org Los Angeles directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ewomennetwork.com/chapters/los-angeles-588
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/los-angeles-588
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/los-angeles-588
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/page/opt-in/los-angeles-588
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

# eWomenNetwork — Los Angeles Chapter

## The spill

Filed from `registry/candidates.md` (US (Calabasas / Los Angeles), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [chapter page](https://www.ewomennetwork.com/chapters/los-angeles-588), opened 2026-12-23 morning through the page reader): "Welcome to the Los Angeles Chapter", managing director Julie Spear, Calabasas, CA. Lists "Sales with Ease" on Feb 3, 2027, and national events (2027 PLATINUM Summit, Feb 23–25, 2027, San Diego; 2027 Annual Women's Success Summit, Mar 31, 2027). Unlike the NYC, Brooklyn, SF Bay Area and Westchester chapters noted on 2026-12-21 and 2026-12-22, this chapter names a managing director. U: membership cost, chapter meeting place.

Additional notes from backfill:
- Chapter page shows network-wide items; February 2027 events are outside the events window. No chapter prices shown.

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

- From first-touch notes (unverified): membership cost, chapter meeting place.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
