---
id: com-0191
type: community
name: "Powered by Women"
url: https://poweredbywomen.com/
regions: [US-CA]
cities: [Denver]
reach: local
format: in-person
cost_model: freemium
price_tiers:
  - name: Starter
    kind: dues-tier
    amount: 0
    includes: "For the founder just getting started"
    basis: claimed
  - name: Growth
    kind: dues-tier
    amount: 39
    period: month
    includes: "Billed monthly; currency not stated"
    basis: claimed
  - name: Scale
    kind: dues-tier
    amount: 99
    period: month
    includes: "Billed monthly; currency not stated"
    basis: claimed
cost_terms:
  refund_note: "Members may cancel their membership at any time."
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://poweredbywomen.com/events/
offers:
  - type: peer-circles
    claim: "Power Partner Circles (virtual)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://poweredbywomen.com/events/
    note: "Confirmed on official page (https://poweredbywomen.com/events/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2026-12-27
  city: Denver
  url: https://poweredbywomen.com/events/matcha-meetup-denver-entrepreneur-speed-networking-roulette-denver-cp24ck4fj1/
  title: "Matcha + Meetup: Denver | Entrepreneur Speed Networking Roulette"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women in tech events search; Startup Pitch & Networking Palo Alto, hosted by Startup Valley, listed on the Powered by Women events pages (search only) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://poweredbywomen.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://poweredbywomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://poweredbywomen.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://poweredbywomen.com/terms/
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://poweredbywomen.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://poweredbywomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://poweredbywomen.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://poweredbywomen.com/about/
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
who_can_join: women-only
join_url: https://dashboard.poweredbywomen.com/register
contact_url: https://poweredbywomen.com/contact-us/
---

# Powered by Women

## The spill

Filed from `registry/candidates.md` (US (Northern California: founded in Sacramento; events listed for San Francisco and Palo Alto), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [about page](https://poweredbywomen.com/about/) and [homepage](https://poweredbywomen.com/), opened 2026-12-17 morning): "Building community for women in business"; founded 2018 as Women of Sacramento, renamed Powered by Women in 2024; "thousands of women across Northern California"; app launched September 2026 that matches members with referral partners, clients and mentors. Membership: free Starter plan; Growth $39 a month or $390 a year; Scale $99 a month or $990 a year. Its events pages list events by other hosts (for example Startup Valley in Palo Alto, Business Minds Events in SF), so they are an events marketplace, not only its own events. Women's business, so primary. U: which events it runs itself in the Bay Area.

Additional notes from backfill:
- Testimonials ignored.
- Career stages (2026-12-29): Powered by Women says "events hosted for women entrepreneurs" (`founder`). Source: https://poweredbywomen.com/

Logo on file: `registry/logos/powered-by-women.svg, powered-by-women-icon.svg`.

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

- From first-touch notes (unverified): which events it runs itself in the Bay Area.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
