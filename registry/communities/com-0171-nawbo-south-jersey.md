---
id: com-0171
type: community
name: "NAWBO South Jersey"
url: https://www.nawbosouthjersey.org/
org_type: chapter
regions: [US-NJ]
cities: ["Mount Laurel", "South Jersey"]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "Basic Member"
    kind: dues-tier
    amount: 359.4
    period: year
    includes: "'$359.40 per year'; currency not stated"
    basis: claimed
  - name: "Premier Member"
    kind: dues-tier
    amount: 479.4
    period: year
    includes: "'$479.40 per year'; currency not stated"
    basis: claimed
  - name: "Corporate Supporting"
    kind: dues-tier
    amount: 795
    period: year
    includes: "'$795.00 per year'; currency not stated"
    basis: claimed
  - name: "Individual Supporting"
    kind: dues-tier
    amount: 500
    period: year
    includes: "'$500.00 per year'; currency not stated"
    basis: claimed
  - name: NextGen
    kind: dues-tier
    amount: 120
    period: year
    includes: "'$120.00 per year'; students on an entrepreneurship track and women in the first 1-3 years of business startup"
    basis: claimed
  - name: "Application and setup fee"
    kind: initiation-fee
    amount: 100
    period: one-time
    includes: "'Plus one-time application & setup fee of $100'"
    basis: claimed
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/NAWBOSJ
  - https://www.twitter.com/nawbosj
  - https://www.instagram.com/nawbosj
  - https://www.youtube.com/channel/UCVtBCneuaeVzmTuNr8rBKdw
event_platforms:
  - platform: own-site
    url: https://www.nawbosouthjersey.org/program-events/
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/3532281089
offers:
  - type: networking-events
    claim: "Monthly events"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nawbosouthjersey.org/
    note: "Confirmed on official page (https://www.nawbosouthjersey.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
next_event:
  date: 2027-03-03
  city: "Mount Laurel"
  url: https://www.eventbrite.com/e/2027-beyond-the-glass-ceiling-awards-gala-tickets-2005469607582
  title: "2027 Beyond the Glass Ceiling Awards Gala"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nawbosouthjersey.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.nawbosouthjersey.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/2027-beyond-the-glass-ceiling-awards-gala-tickets-2005469607582?aff=oddtdtcreator
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.nawbosouthjersey.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.nawbosouthjersey.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.nawbosouthjersey.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nawbosouthjersey.org/program-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/3532281089
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://www.nawbosouthjersey.org/membership/
contact_url: https://www.nawbosouthjersey.org/contact-us/
newsletter_url: https://www.nawbosouthjersey.org/newsletter/
---

# NAWBO South Jersey

## The spill

Filed from `registry/candidates.md` (US (South Jersey; eight counties), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://www.nawbosouthjersey.org/) and [membership](https://www.nawbosouthjersey.org/membership/), opened 2026-12-27 morning): "The South Jersey Chapter of the National Association of Women Business Owners (NAWBO SJ) was formed in February of 2003"; "support, education, mentoring, and networking opportunities for women business owners". Dues: Basic $359.40/year, Premier $479.40/year, Corporate Supporting $795.00/year, Individual Supporting $500.00/year, NextGen $120.00/year, each "Plus one-time application & setup fee of $100". NextGen covers students on an entrepreneurship track and women "within the first 1-3 years of their business startup". "Monthly Events". 2027 Beyond the Glass Ceiling Awards Gala, Wednesday, March 3, 2027, The Westin Mount Laurel. Likely chapter of NAWBO.

Additional notes from backfill:
- Likely chapter of NAWBO. 2027 Beyond the Glass Ceiling Awards Gala, Wednesday, March 3, 2027, is upcoming and outside the past-12-month count. NextGen tier is for students and early-stage founders.
- Career stages (2026-12-29): NAWBO South Jersey says "NAWBO South Jersey prioritizes meaningful connections, fosters strong partnerships, and advocates for the rights and needs of women entrepreneurs." (`founder`). Source: https://www.nawbosouthjersey.org/

Logo on file: `registry/logos/nawbo-south-jersey.png`.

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

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
