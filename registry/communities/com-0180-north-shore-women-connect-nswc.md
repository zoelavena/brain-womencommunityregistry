---
id: com-0180
type: community
name: "North Shore Women Connect (NSWC)"
url: https://www.northshorewomenconnect.org/
org_type: nonprofit
regions: [US-MA]
cities: [Middleton, Newburyport]
reach: local
format: in-person
cost_model: membership
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/northshorewomenconnect
event_platforms:
  - platform: own-site
    url: https://www.northshorewomenconnect.org/events
  - platform: own-site
    url: https://www.northshorewomenconnect.org/Calendar
offers:
  - type: networking-events
    claim: "Monthly meetings and Monthly Monday Mixers"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.northshorewomenconnect.org/
    note: "Confirmed on official page (https://www.northshorewomenconnect.org/) on 2026-12-31."
  - type: scholarships
    claim: "Annual Scholarship Dinner"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.northshorewomenconnect.org/
    note: "Confirmed on official page (https://www.northshorewomenconnect.org/) on 2026-12-31."
  - type: networking-events
    claim: "Annual Membership Fair"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.northshorewomenconnect.org/
    note: "Confirmed on official page (https://www.northshorewomenconnect.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-28
      title: "Monthly Monday Mixer - December 28, 2026"
      url: https://www.northshorewomenconnect.org/event-6813654
      city: Middleton
next_event:
  date: 2026-12-28
  url: https://www.northshorewomenconnect.org/event-6813654
  title: "Monthly Monday Mixer - December 28, 2026"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: mawomenleaders.org Massachusetts women's business networking groups directory (opened 2026-12-19 morning), which names it for Danvers / North Shore (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.northshorewomenconnect.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.northshorewomenconnect.org/Calendar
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
price: 155
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.northshorewomenconnect.org/): \"MEMBERSHIP DUES: ANNUAL MEMBERSHIP: Annual Membership $155.00\" (currency not explicitly labeled on page)."
join_url: https://www.northshorewomenconnect.org/Membership
contact_url: https://www.northshorewomenconnect.org/Contact
---

# North Shore Women Connect (NSWC)

## The spill

Filed from `registry/candidates.md` (US (north of Boston: Danvers, Middleton, Newburyport), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.northshorewomenconnect.org/), opened 2026-12-19 morning): "North Shore Women Connect (NSWC) is a nonprofit women's business organization founded in 1984 and serving the north of Boston communities. Our mission is to foster opportunities for businesswomen to develop professionally and personally through networking, education, and social experiences." Monthly meetings, Monthly Mixers, book clubs, an annual Scholarship Dinner and an Annual Membership Fair. Upcoming: Monthly Monday Mixer, Mon 28 Dec 2026, 5:30pm, Teresa's Italian Eatery, Middleton; book club, 12 Jan 2027, Newburyport; Monthly Monday Mixer, Mon 25 Jan 2027. Membership dues: annual $155; corporate $300 per business. Women's business community outside tech.

Additional notes from backfill:
- Other listed events are in 2027, outside the events window.
- Career stages (2026-12-29): North Shore Women Connect (NSWC) says "Connect with other women entrepreneurs who are highly-motivated professionals while generating business opportunities." (`founder`). Source: https://www.northshorewomenconnect.org/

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

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
