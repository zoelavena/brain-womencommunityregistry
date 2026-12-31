---
id: com-0066
type: community
name: "Black Women in Data (BWD)"
url: https://www.blackwomenindata.com/
regions: [US]
format: in-person
cost_model: freemium
price_tiers:
  - name: Foundation
    kind: dues-tier
    amount: 0
    includes: Free
    basis: claimed
  - name: Blueprint
    kind: dues-tier
    amount: 20
    period: month
    includes: "Currency not stated"
    basis: claimed
  - name: Legacy
    kind: dues-tier
    amount: 60
    period: month
    includes: "Currency not stated"
    basis: claimed
career_stages: [senior, executive]
top_career_stage: executive
audience_focus: [black-women]
sectors: [tech]
focus_areas: [data-ai, tech-leadership]
socials:
  - https://www.linkedin.com/company/blackwomenindata/
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.blackwomenindata.com/
    note: "Confirmed on official page (https://www.blackwomenindata.com/) on 2026-12-31."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.blackwomenindata.com/
    note: "Confirmed on official page (https://www.blackwomenindata.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women in data, product and founders search; BWD Summit, 18–20 Sep 2026, Le Meridien Atlanta Perimeter (summit page in results) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.blackwomenindata.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.blackwomenindata.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.blackwomenindata.com/who-we-are
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.blackwomenindata.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackwomenindata.com/2027summit
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackwomenindata.com/bwdmembership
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
join_url: https://www.blackwomenindata.com/bwdmembership
---

# Black Women in Data (BWD)

## The spill

Filed from `registry/candidates.md` (US (summit in Atlanta; location of the organization unverified), found 2026-12-16) during the December 2026 candidate clean-up.

V (browser: official [homepage](https://www.blackwomenindata.com/) and [summit page](https://www.blackwomenindata.com/summit), opened 2026-12-16 morning in the browser; plain fetch got 403): "a professional community for experienced Black women navigating data, analytics, AI, leadership, and organizational complexity." Membership tiers: "Foundation — Free", "Blueprint — $20/month", "Legacy — $60/month". Homepage figures: "1400+ LinkedIn Followers", "500+ Summit Attendees" ("Since 2022"), "900+ Newsletter subscribers". Summit 2026: "SEPTEMBER 18", 19 and 20, 2026 (the page separates the days with vertical bars), "LE MERIDIAN ATLANTA PERIMETER", "DEKALB COUNTY, GEORGIA"; three ticket types (The Leader, The Connector, The Weekender), no prices in the page text. The menu links to "Summit 2027". U: where the organization is based, ticket prices, activity between summits.

Additional notes from backfill:
- Summit 2026 and Summit 2027 are linked without dates on the homepage.
- Career stages (2026-12-29): Black Women in Data (BWD) says "Our BWD community welcomes Black women data leaders, managers" (`senior`). Source: https://www.blackwomenindata.com/who-we-are
- Career stages (2026-12-29): Black Women in Data (BWD) says "managers, directors and vice presidents in many industries across corporate, public and academic sectors." (`executive`). Source: https://www.blackwomenindata.com/who-we-are

Logo on file: `registry/logos/black-women-in-data-bwd.png`.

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

- From first-touch notes (unverified): where the organization is based, ticket prices, activity between summits.
