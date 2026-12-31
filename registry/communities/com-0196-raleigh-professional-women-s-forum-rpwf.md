---
id: com-0196
type: community
name: "Raleigh Professional Women's Forum (RPWF)"
url: https://rpwf.net/
regions: [US-NC]
cities: [Raleigh]
reach: local
format: in-person
cost_model: membership
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/raleighprofwf
  - https://www.linkedin.com/company/rpwf/
event_platforms:
  - platform: own-site
    url: https://rpwf.net/events/
  - platform: own-site
    url: https://rpwf.net/events/?past_events=1
offers:
  - type: networking-events
    claim: "Monthly luncheons"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rpwf.net/
    note: "Confirmed on official page (https://rpwf.net/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-14
  url: https://rpwf.net/event/jan-14-luncheon-lights-phone-action/
  title: "Jan. 14 2027 Luncheon: New Year, New Visibility: Lights, Phone, Action!"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Raleigh Black women professionals search (about page in results) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rpwf.net/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://rpwf.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://rpwf.net/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://rpwf.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://rpwf.net/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rpwf.net/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rpwf.net/events/?past_events=1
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
price: 400
price_period: year
price_notes: "Observed on 2026-12-31 (https://rpwf.net/): \"$400 per year\" (currency not explicitly labeled on page)."
join_url: https://rpwf.net/join/
contact_url: https://rpwf.net/contact-us/
newsletter_url: https://rpwf.net/?page_id=603
---

# Raleigh Professional Women's Forum (RPWF)

## The spill

Filed from `registry/candidates.md` (US (Raleigh), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://rpwf.net/) and [about page](https://rpwf.net/about-us/), opened 2026-12-20 morning): founded in 1988; "RPWF is a Raleigh-area forum for established professional women". Monthly luncheons with speakers and "structured mentorship both ways". Upcoming: luncheons on 14 Jan 2027 and 11 Feb 2027, 11:45 am. U: membership cost (the join page returned 404).

Additional notes from backfill:
- Listed luncheons are in January, February and March 2027, outside the events window.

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

- From first-touch notes (unverified): membership cost (the join page returned 404).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
