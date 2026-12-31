---
id: com-0062
type: community
name: "Babes In Business Long Island"
url: https://www.babesinbusinessli.com
regions: [US-NY]
cities: ["Bay Shore"]
reach: provincial-state
format: hybrid
cost_model: membership
price_tiers:
  - name: "Trailblazer yearly membership"
    kind: dues-tier
    amount: 400
    period: year
    includes: "'400$' and 'Every year'; currency not stated; 20% off Babes In Business events"
    basis: claimed
  - name: "Empire Builder yearly membership"
    kind: dues-tier
    amount: 750
    period: year
    includes: "'750$' and 'Every year'; currency not stated; 30% off all Babes ticketed events"
    basis: claimed
cost_terms:
  refund_note: "Submit the Cancellation Request Form at least 30 days before the card processing date; cancellation can also be requested by email."
career_stages: [student, founder]
focus_areas: [general-tech]
top_career_stage: student
socials:
  - https://www.facebook.com/babesinbusinesslongisland
  - https://www.instagram.com/babesinbusinesslongisland
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.babesinbusinessli.com/pricing-plans/plans-pricing
    note: "Mentioned briefly on https://www.babesinbusinessli.com/pricing-plans/plans-pricing on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.babesinbusinessli.com/
    note: "Confirmed on official page (https://www.babesinbusinessli.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-09-01
  city: "Bay Shore"
  url: https://www.babesinbusinessli.com/events/amplify-2027-align-success-on-your-own-terms
  title: "AMPLIFY 2027 | ALIGN: Success on Your Own Terms"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed under Long Island (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.babesinbusinessli.com
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com/events/amplify-2027-align-success-on-your-own-terms
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com/pricing-plans/plans-pricing
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com/events/babes-breakfast-club-spirit-soul-studio-38
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.babesinbusinessli.com/pricing-plans/plans-pricing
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
newsletter_url: https://link.interflowcrm.com/widget/form/BkGMRws93iHSGAKcdm60
---

# Babes In Business Long Island

## The spill

Filed from `registry/candidates.md` (US (Long Island, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.babesinbusinessli.com), [memberships on the homepage](https://www.babesinbusinessli.com), and event pages, opened 2026-12-24 morning): "the leading female networking group on Long Island". Offers ticketed networking events, vendor tables, an online business directory, and Babes University, "a day of opportunity, networking, and career exposure for female students of all ages" ("New Dates coming soon"). Membership: Trailblazer $400 a year; Empire Builder $750 a year. Events: Babes Annual Galentine's Party, 10 Feb 2027, The Lovely on Main, West Sayville, $42; AMPLIFY 2027 speaker series panels, incl. "ALIGN: Success on Your Own Terms", 1 Sep 2027, Fire Island Vines, Bay Shore, $27; Babes Breakfast Club sessions and Babe Escape 2027 listed.

Additional notes from backfill:
- Listed ticketed events run from January through November 2027, outside the events window. Babes University is for female students; 'NEW DATES coming soon.'
- Career stages (2026-12-29): Babes In Business Long Island says "Babes University is a day of opportunity, networking, and career exposure for female students of all ages." (`student`). Source: https://www.babesinbusinessli.com
- Career stages (2026-12-29): Babes In Business Long Island says "A Networking Community for female entrepreneurs on Long Island." (`founder`). Source: https://www.babesinbusinessli.com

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

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
