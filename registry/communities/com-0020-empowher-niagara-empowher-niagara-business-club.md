---
id: com-0020
type: community
name: "EmpowHER Niagara (EmpowHER Niagara Business Club)"
url: https://www.empowherniagara.com/
regions: [CA-ON]
reach: provincial-state
format: in-person
cost_model: paid
price_tiers:
  - name: "Networking event ticket"
    kind: event-ticket
    amount: 55
    currency: CAD
    period: per-event
    basis: claimed
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/profile.php?id=61550572526293
  - https://www.instagram.com/empowherniagara
event_platforms:
  - platform: own-site
    url: https://www.empowherniagara.com/event
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.empowherniagara.com/
    note: "Confirmed on official page (https://www.empowherniagara.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-29
      title: "EmpowHER Niagara Networking Event"
      url: https://www.empowherniagara.com/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Niagara women-in-business search (Network night) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.empowherniagara.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.empowherniagara.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.empowherniagara.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.empowherniagara.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.empowherniagara.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.empowherniagara.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.empowherniagara.com/event-payment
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
who_can_join: women-focused-open-to-all
join_url: https://www.empowherniagara.com/application
contact_url: https://www.empowherniagara.com/contact-us
---

# EmpowHER Niagara (EmpowHER Niagara Business Club)

## The spill

Filed from `registry/candidates.md` (CA-ON (Niagara Region), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.empowherniagara.com/), opened 2026-12-08 afternoon): "Empowering Women in Business across Niagara." Calls itself "an open, welcoming community for all women who want to network, collaborate," with in-person networking events. **Event:** Network night, 29 Sep 2026, 6:30 PM, Herdner Winery, price $55. U: membership terms of the "Business Club" (not on the page opened). Not tech-specific: women's business (in scope as primary).

Additional notes from backfill:
- Career stages (2026-12-29): EmpowHER Niagara (EmpowHER Niagara Business Club) says "Empowering Business Owners to Thrive" (`founder`). Source: https://www.empowherniagara.com/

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

- From first-touch notes (unverified): membership terms of the "Business Club" (not on the page opened).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
