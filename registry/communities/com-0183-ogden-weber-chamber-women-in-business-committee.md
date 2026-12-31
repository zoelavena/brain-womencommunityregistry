---
id: com-0183
type: community
name: "Ogden-Weber Chamber — Women in Business Committee"
url: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
regions: [US-UT]
cities: [Ogden]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://members.ogdenweberchamber.com/events/calendar/
offers:
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
    note: "Confirmed on official page (https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
    note: "Confirmed on official page (https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah chamber women's network search; Women in Business networking and gift-exchange breakfast, Tue 15 Dec 2026, 8:00am, Jeremiah's Lodge and Garden (luncheon schedule) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ogdenweberchamber.com/committees/spikers/spiker-event-request/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ogdenweberchamber.com/who-we-are/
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
org_type: nonprofit
join_url: https://members.ogdenweberchamber.com/member/newmemberapp/
contact_url: https://www.ogdenweberchamber.com/contact-us/
---

# Ogden-Weber Chamber — Women in Business Committee

## The spill

Filed from `registry/candidates.md` (US (Ogden, Utah; outside the three named Silicon Slopes cities), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [luncheons page](https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/), opened 2026-12-11 morning): monthly luncheons "every fourth Tuesday" with speakers and roundtables, "for local businesswomen and men"; an ATHENA luncheon (19 Feb 2026). The 23rd Women Empowered Leadership Conference, 27 Oct 2026, was seen in search only. U: cost. Chamber women's network, primary (Zoe, 2026-12-09).

Additional notes from backfill:
- Shows a 2027 lunch schedule (January 26 onward), upcoming and outside the 12-month window.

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

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
