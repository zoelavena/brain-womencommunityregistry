---
id: com-0152
type: community
name: "Longmont Area Chamber — Connecting Longmont Area Women (CLAW)"
url: https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website
org_type: nonprofit
regions: [US-CO]
cities: [Longmont]
reach: provincial-state
format: in-person
cost_model: membership
price_tiers:
  - name: "Group membership, Longmont Chamber members"
    kind: dues-tier
    amount: 100
    period: year
    includes: "Additional membership fee; first visit free; currency not stated"
    basis: claimed
  - name: "Group membership, non-members"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: "yes"
  expensable: not-stated
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: networking-events
    claim: "Women's networking group (2nd and 4th Wednesdays)"
    delivered: unchecked
    schedule:
      frequency: irregular
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-07-22
      title: "LACC Women's Group, Networking Group"
      url: https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory, listed as \"Longmont Area Chamber Women's Group / Networking Group\" (opened); leftover name from 2026-12-20 (found 2026-12-21; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Longmont Area Chamber — Connecting Longmont Area Women (CLAW)

## The spill

Filed from `registry/candidates.md` (US (Longmont, Colorado; Boulder County), found 2026-12-21) during the December 2026 candidate clean-up.

V (official [event detail page](https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website), opened 2026-12-21 morning through the page reader; plain fetch got a Cloudflare check): "the Chamber's newest networking initiative — a Women's Group designed to foster connection, professional growth, and community impact." "The Chamber's only networking group open to both members and non-members". Meets "twice each month on the 2nd and 4th Wednesdays", 11:30 AM–1:00 PM, at Parkway Food Hall, Longmont; one meeting a month has an outside speaker, the other a member spotlight; a yearly philanthropic gift to a local nonprofit. "your first visit is free! $100 annually for Longmont Chamber members $350 annually for non-members". The chamber calendar lists CLAW meetings on Wed 13 Jan, 27 Jan and 10 Feb 2027. The directory link is titled "LACC Women's Group"; the calendar now calls it CLAW. A women's network run by a chamber of commerce (Zoe, 2026-12-09).

Additional notes from backfill:
- Meets twice each month; no vocabulary value matches, so irregular is recorded. Open to members and non-members.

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

- Skipped on 2026-12-31: official site returned HTTP 403 (automated access restricted/blocked).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
