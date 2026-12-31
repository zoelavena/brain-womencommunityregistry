---
id: com-0131
type: community
name: "HER Collective Utah"
url: https://www.hercollectiveut.com/
regions: [US-UT]
cities: [Lehi]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.hercollectiveut.com/her-upcoming-events/
offers:
  - type: networking-events
    claim: "Monthly networking"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.hercollectiveut.com/
    note: "Confirmed on official page (https://www.hercollectiveut.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah women's business search; The Profit Room, Tue 5 Jan 2027, 12–2pm, HAVN Sanctuary, Lehi (seen only in a LinkedIn search excerpt; LinkedIn not opened) (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.hercollectiveut.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.hercollectiveut.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.hercollectiveut.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.hercollectiveut.com/her-upcoming-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.hercollectiveut.com/member-directory/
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
join_url: https://hercollectiveut.com/packages/
contact_url: https://www.hercollectiveut.com/contact-us/
---

# HER Collective Utah

## The spill

Filed from `registry/candidates.md` (US (Lehi area, Utah), found 2026-12-12) during the December 2026 candidate clean-up.

V (official [homepage](https://www.hercollectiveut.com/), opened 2026-12-12 morning): "a curated Utah based community for ambitious women in business who value meaningful relationships, strategic visibility + opportunities that go beyond traditional networking"; monthly networking events, member listings and member-only perks; "HER Collective Membership" is listed at "Monthly $47". U: the January event (LinkedIn excerpt only), legal form.

Logo on file: `registry/logos/her-collective-utah.png`.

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

- From first-touch notes (unverified): the January event (LinkedIn excerpt only), legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
