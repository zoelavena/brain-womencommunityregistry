---
id: com-0239
type: community
name: "Triangle Women's Network (TWN)"
url: https://www.trianglewomensnetwork.com/
regions: [US-NC]
cities: ["Raleigh and the Triangle", Clayton]
reach: local
format: in-person
cost_model: membership
cost_terms:
  refund_note: "Monthly and annual memberships continue until canceled."
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/TriangleWomensNetwork
  - https://www.youtube.com/@TriangleWomensNetwork
  - https://www.instagram.com/trianglewomensnetwork
  - https://www.linkedin.com/company/trianglewomensnetwork/
event_platforms:
  - platform: own-site
    url: https://www.trianglewomensnetwork.com/calendar
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.trianglewomensnetwork.com/
    note: "Confirmed on official page (https://www.trianglewomensnetwork.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: raleighwomenleaders.org North Carolina women's business networking directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.trianglewomensnetwork.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/join
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/join
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/calendar
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.trianglewomensnetwork.com/join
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
price: 349.99
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.trianglewomensnetwork.com/): \"Annual Membership $349.99\" (currency not explicitly labeled on page)."
join_url: https://www.trianglewomensnetwork.com/join
---

# Triangle Women's Network (TWN)

## The spill

Filed from `registry/candidates.md` (US (Raleigh and the Triangle; Clayton), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://www.trianglewomensnetwork.com/), [about](https://www.trianglewomensnetwork.com/about), [join](https://www.trianglewomensnetwork.com/join) and [events](https://www.trianglewomensnetwork.com/events), opened 2026-12-20 morning): "A Community That Goes Beyond Networking." Began in January 2019 as a Facebook group; monthly in-person "3rd Thurs." meetings from January 2023. Membership: $29.99 a month or $349.99 a year, plus a $20 registration fee. Events page shows a new Clayton meeting "Canceled - Clayton", 11 Nov 2026. U: upcoming events that are not canceled. Borderline: started as a Facebook group; volunteer-run?

Additional notes from backfill:
- Page describes monthly themes and a monthly newsletter; no prices or dated events shown.
- Career stages (2026-12-29): Triangle Women's Network (TWN) says "Whether you're a small business owner" (`founder`). Source: https://www.trianglewomensnetwork.com/join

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

- From first-touch notes (unverified): upcoming events that are not canceled.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
