---
id: com-0172
type: community
name: "Network of Executive Women (NEW)"
url: https://networkofexecutivewomen.org/
regions: [US-CT]
cities: [Milford]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "Annual individual membership"
    kind: dues-tier
    amount: 75
    period: year
    includes: "'Annual individual membership dues are $75 per person'; currency not stated"
    basis: claimed
  - name: "Admin fee for members not volunteering"
    kind: add-on
    amount: 50
    period: year
    includes: "'Members who don't hold a board position or participate as volunteers will be subject to a $50 admin fee.'"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "'In the unlikely event that your membership is not approved then the dues will be returned to you.'"
  expensable: stated
  expensable_note: "'Payment of membership dues is deductible for most Network members as an ordinary business expense.'"
career_stages: [senior, executive, founder, returner]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selectivity: selective
  asks_for: "membership application reviewed by the Membership Committee; limited to women in management, professionals or entrepreneurs involved in decision and policy making"
socials:
  - https://www.facebook.com/networkofexecutivewomen
  - https://www.instagram.com/netexecwomen
  - https://www.linkedin.com/company/network-of-executive-women-milford-ct/
event_platforms:
  - platform: own-site
    url: https://networkofexecutivewomen.org/upcoming-events-1
offers:
  - type: networking-events
    claim: "Monthly luncheons"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://networkofexecutivewomen.org/
    note: "Confirmed on official page (https://networkofexecutivewomen.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://networkofexecutivewomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/about
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/upcoming-events-1
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://networkofexecutivewomen.org/about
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
org_type: chapter
contact_url: https://networkofexecutivewomen.org/contact-us
---

# Network of Executive Women (NEW)

## The spill

Filed from `registry/candidates.md` (US (Milford, CT), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://networkofexecutivewomen.org/) and [prospective members](https://networkofexecutivewomen.org/prospective-members), opened 2026-12-27 morning): "Celebrating 45+ Years Of Women Helping Women Succeed! 1979-2026"; "proud to be an affiliate of the Milford Regional Chamber of Commerce"; "a community of women business owners, managers, and professionals". "monthly luncheons (on the first Tuesday of each month)"; upcoming Monthly Luncheon Jan 5, 2027, Stonebridge, Milford. "Annual individual membership dues are $75 per person." "Membership is limited by the ByLaws to women in management, professionals or entrepreneurs who are involved in the decision and policy making". Members not volunteering "will be subject to a $50 admin fee"; members not attending 4+ events may be declined renewal. Application reviewed by the Membership Committee. Dues "deductible for most Network members as an ordinary business expense". Scholarships.

Additional notes from backfill:
- Upcoming Monthly Luncheon Jan 5, 2027. Members not attending 4+ events a year may be declined renewal. Affiliate of the Milford Regional Chamber of Commerce.
- Career stages (2026-12-29): Network of Executive Women (NEW) says "Join the Network of Executive Women and become part of a community of women business owners, managers, and professionals" (`senior`, `executive`, `founder`). Source: https://networkofexecutivewomen.org/
- Career stages (2026-12-29): Network of Executive Women (NEW) says "impact for women seeking to re-enter the workforce or advance their careers." (`returner`). Source: https://networkofexecutivewomen.org/about

Logo on file: `registry/logos/network-of-executive-women-new.png`.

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
