---
id: com-0299
type: community
name: "Women's Network of York"
url: https://womensnetworkofyork.com/
regions: [US-PA]
cities: [York]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "Yearly Membership"
    kind: dues-tier
    amount: 100
    period: year
    includes: "individual; currency not stated"
    basis: claimed
  - name: "Multi-Person Membership"
    kind: dues-tier
    amount: 150
    period: year
    includes: "up to three people in one organization; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "Membership will not auto-renew; members are notified before the renewal due date. No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selective: not-stated
socials:
  - https://www.facebook.com/wnyork/
  - https://www.linkedin.com/in/women-s-network-of-york-5b023b298
event_platforms:
  - platform: own-site
    url: https://womensnetworkofyork.com/
offers:
  - type: networking-events
    claim: "Monthly Luncheon"
    delivered: verified
    schedule:
      frequency: monthly
      session_length: "1 hour 45 minutes"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womensnetworkofyork.com/
    note: "Confirmed on official page (https://womensnetworkofyork.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2027-01-19
      title: "January 2027 Luncheon"
      url: https://womensnetworkofyork.com/
      city: York
next_event:
  date: 2027-01-19
  city: York
  url: https://womensnetworkofyork.com/
  title: "January 2027 Luncheon"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: York Pennsylvania women's business networking event search; January 2027 Luncheon, 19 Jan 2027; also in the pawomenleaders.org directory (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womensnetworkofyork.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://womensnetworkofyork.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womensnetworkofyork.com/membership/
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
join_url: https://womensnetworkofyork.com/membership/
contact_url: https://womensnetworkofyork.com/contact/
---

# Women's Network of York

## The spill

Filed from `registry/candidates.md` (US (York, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://womensnetworkofyork.com/), [page 2](https://womensnetworkofyork.com/membership/), [page 3](https://womensnetworkofyork.com/about/), opened 2026-12-31 morning): a community for women entrepreneurs founded in 1994. Offers monthly luncheons, workshops, exclusive members-only happy hours, a members-only Facebook group, a member directory, referrals and promotion at luncheons. Yearly Membership $100; Multi-Person Membership $150 for up to three people from one organization. Membership does not auto-renew. Next luncheon 19 Jan 2027 in York. U: cancellation and refund terms, whether volunteer-run. Primary candidate (proposed).

Additional notes from backfill:
- Career stages: the about page describes fellow female entrepreneurs.
- Its LinkedIn account uses a /in/ address but carries the organization's name and is linked from its homepage as the organization's LinkedIn.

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

- From first-touch notes (unverified): cancellation and refund terms, whether volunteer-run.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
