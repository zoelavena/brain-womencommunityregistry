---
id: com-0113
type: community
name: "FoundHER & FundHER"
url: https://luma.com/6q91k5l2
regions: [US-CA]
cities: ["Los Angeles"]
reach: provincial-state
format: in-person
cost_model: paid
price_tiers:
  - name: "February FoundHER and FundHER Lunch ticket"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "Currency not stated"
    basis: claimed
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
socials:
  - https://www.instagram.com/foundherandfundher
  - https://www.youtube.com/@FoundHERFundHER
  - https://www.tiktok.com/@foundherandfundher
event_platforms:
  - platform: Luma
    url: https://luma.com/6q91k5l2
offers:
  - type: networking-events
    claim: "Monthly founder lunches"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://luma.com/6q91k5l2
    note: "Confirmed on official page (https://luma.com/6q91k5l2) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-13
  city: "Los Angeles"
  url: https://luma.com/cvl624hl
  title: "Reset, Refocus & Rise Los Angeles FoundHER & FundHER Lunch"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles women founders search; Women Founders Holiday Lunch (Dec 2026) and the February 2027 \"Know Your Numbers\" lunch (Luma, February page opened) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://luma.com/6q91k5l2
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/6q91k5l2
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/femalefounderandfunder?k=c
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://luma.com/6q91k5l2
    kind: event-listing
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://luma.com/6q91k5l2
    kind: event-listing
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://luma.com/6q91k5l2
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/discover
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/pricing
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
---

# FoundHER & FundHER

## The spill

Filed from `registry/candidates.md` (US (Los Angeles and the San Fernando Valley), found 2026-12-15) during the December 2026 candidate clean-up.

V (community and event pages on Luma, opened 2026-12-15; Luma is a tool, own site not found): "a curated Los Angeles community where women founders and investors build real relationships through monthly lunches, dinners, and educational events"; founder Lisa McCarthy; monthly founder lunches across LA and the San Fernando Valley, Food and Philosophy dinners every other month; February lunch $20 and "Approval Required"; earlier lunch $15; December holiday lunch was free for a one-time offer, "regular paid admission resumes in January 2027"; "slated to expand throughout Orange County, Pasadena, and beyond". Women's business, primary. U: size, membership, whether volunteer-run or a company.

Additional notes from backfill:
- Registration says "Approval Required" and "Your registration is subject to host approval." The listed lunch is in February 2027, outside the events window. Events are "intentionally limited in size"; no capacity number shown.
- Career stages (2026-12-29): FoundHER & FundHER says "Philosophy Dinners for women founders every other month, and educational events for women in business throughout the year." (`founder`). Source: https://luma.com/6q91k5l2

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

- From first-touch notes (unverified): size, membership, whether volunteer-run or a company.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
