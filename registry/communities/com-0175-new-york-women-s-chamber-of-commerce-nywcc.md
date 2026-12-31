---
id: com-0175
type: community
name: "New York Women's Chamber of Commerce (NYWCC)"
url: https://www.nywcc.org/home
regions: [US-NY]
cities: ["New York City"]
reach: local
format: in-person
cost_model: membership
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/NYWomensCHAMBEROFCOMMERCE
  - https://www.twitter.com/NYWomensChamber
  - https://www.linkedin.com/company/ny-women%27s-chamber-of-commerce/
  - https://www.instagram.com/nywomenschamber
event_platforms:
  - platform: own-site
    url: https://www.nywcc.org/chamber-events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nywcc.org/home
    note: "Confirmed on official page (https://www.nywcc.org/home) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nywcc.org/home
    note: "Confirmed on official page (https://www.nywcc.org/home) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: New York women's business chamber search; its homepage lists webinars on 10 and 11 Dec 2026 and the NYBLACKMBA UpMixer Holiday Soiree, Fri 11 Dec 2026, The Matriarch (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nywcc.org/home
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.nywcc.org/home
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.nywcc.org/home
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.nywcc.org/home
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.nywcc.org/home
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nywcc.org/chamber-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nywcc.org/events/sbu-sales-pride-sales-excellence-for-business-owners-sales-professionals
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
price: 299
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.nywcc.org/home): \"$299/year\" (currency not explicitly labeled on page)."
join_url: https://www.nywcc.org/copy-of-membership
contact_url: https://www.nywcc.org/contact
---

# New York Women's Chamber of Commerce (NYWCC)

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [homepage](https://www.nywcc.org/home), opened 2026-12-09 afternoon): "a membership organization dedicated to assisting women achieve success and economic independence through business ownership and self-employment." "Join the Women's Chamber. Grow your business success through networking events, educational resources and advocacy." It champions women-owned businesses "of all industries"; a member quote names its ContractHER program. Upcoming: Verizon Digital Ready and SBU webinars (10–11 Dec 2026). U: membership cost, founding year. Women's business (primary); it is a women's chamber of its own, not a committee of a general chamber.

Additional notes from backfill:
- Upcoming listings on Dec 29, 2026 and Jan 6, 2027 are outside the 12-month window. Mailing list described as weekly news.
- Career stages (2026-12-29): New York Women's Chamber of Commerce (NYWCC) says "Promoting, Connecting and Opening Doors for Women Entrepreneurs." (`founder`). Source: https://www.nywcc.org/home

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

- From first-touch notes (unverified): membership cost, founding year.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
