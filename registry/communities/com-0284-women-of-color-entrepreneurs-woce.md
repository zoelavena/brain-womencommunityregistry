---
id: com-0284
type: community
name: "Women Of Color Entrepreneurs (WOCE)"
url: https://www.woce.us/
org_type: registered-charity
regions: [US-MA]
cities: ["Boston and Cambridge"]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
audience_focus: [women-of-colour]
sectors: [cross-industry]
focus_areas: [software-engineering]
access:
  join_route: application
socials:
  - https://www.instagram.com/woce_boston
  - https://www.linkedin.com/company/women-of-color-entrepreneurs/
offers:
  - type: peer-circles
    claim: "Cohort program"
    delivered: partial
    schedule:
      frequency: cohort-based
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://boldfounders.co/
    note: "Mentioned briefly on https://boldfounders.co/ on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Monthly peer meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://boldfounders.co/
    note: "Confirmed on official page (https://boldfounders.co/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
outcomes_claimed:
  - claim: "67% of cohort companies experienced a revenue increase last year; $19.2M in revenue contributed to the local economy by cohort companies last year (community's own claim)"
    kind: business-growth
    as_of: 2026-12-25
    claimed_at: https://www.woce.us/
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston Asian women professionals search (a Meetup event page in search, not opened, named WOCE's \"Asian Women Making an Impact\" panel, 25 Mar 2026); WOCE convenings page lists Asian Women Making an Impact 2026, Wed 25 Mar 2026, Boston Foundation, and Startup Party with a Purpose 2026, Wed 7 Oct 2026, Fidelity Labs (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.woce.us/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.woce.us/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://boldfounders.co/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://boldfounders.co/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://boldfounders.co/our-mission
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
---

# Women Of Color Entrepreneurs (WOCE)

## The spill

Filed from `registry/candidates.md` (US (Boston and Cambridge, Massachusetts), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.woce.us/), [apply](https://www.woce.us/apply) and [convenings](https://www.woce.us/convenings) pages, opened 2026-12-19 morning): "Women Of Color Entrepreneurs (WOCE) Supporting Bold Founders Growing their Businesses"; "Peer support builds a community for change." A 501(c)(3) organization, offices at 50 Milk St, Boston and One Broadway, Cambridge; "7 Years Supporting women entrepreneurs in Massachusetts". Cohort program: "We select between 10-15 women entrepreneurs to participate in a new cohort each year. Our eighth cohort will begin in Q1 2027."; 1-on-1 mentor support, tailored programming, access to capital, monthly peer meetings; "Our only cost to you is $100 to reserve your spot." Application deadline for the next cohort: Sunday, November 1, 2026. Startup Party with a Purpose is its annual fundraiser. U: whether non-cohort women can join events. Borderline: a cohort program for women of color entrepreneurs; community or accelerator?

Additional notes from backfill:
- Page says "Apply to Our Cohort Program". No prices shown.
- Career stages (2026-12-29): Women Of Color Entrepreneurs (WOCE) says "Supporting Bold Founders Growing their Businesses" (`founder`). Source: https://boldfounders.co/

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

- From first-touch notes (unverified): whether non-cohort women can join events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
