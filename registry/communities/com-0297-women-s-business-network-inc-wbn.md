---
id: com-0297
type: community
name: "Women's Business Network, Inc. (WBN)"
url: https://wbninc.com/
regions: [US-PA]
format: in-person
cost_model: membership
price_tiers:
  - name: "WBN dues – yearly"
    kind: dues-tier
    amount: 225
    period: year
    includes: "Annual dues; currency not stated"
    basis: claimed
  - name: "WBN dues – monthly"
    kind: dues-tier
    amount: 24
    period: month
    includes: "Monthly payment option; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
  asks_for: "Information about the applicant and their business; attend a chapter meeting and be voted in"
  time_to_first: "Up to three chapter meetings or events may be visited before choosing a chapter"
socials:
  - https://www.facebook.com/wbninc/
  - https://www.youtube.com/user/WBNInc
  - https://www.linkedin.com/company/womensbusinessnetworkinc/
  - https://www.instagram.com/wbn_inc
event_platforms:
  - platform: own-site
    url: https://wbninc.com/wbn-event-calendar/
offers:
  - type: networking-events
    claim: "Chapter meetings"
    delivered: verified
    schedule:
      frequency: biweekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wbninc.com/
    note: "Confirmed on official page (https://wbninc.com/) on 2026-12-31."
next_event:
  date: 2027-01-11
  url: https://wbninc.com/
  title: "Lunch and Learn: Planning with Clarity and Purpose"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh women's business network meetings search (South Hills chapter meetings and Lunch and Learn events); also in the pawomenleaders.org directory (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wbninc.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://wbninc.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wbninc.com/wbn-event-calendar/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wbninc.com/chapter-meeting-calendar/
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
join_url: https://wbninc.com/wbn-membership-benefits/
contact_url: https://wbninc.com/contact/
newsletter_url: https://wbninc.com/subscribe-now
---

# Women's Business Network, Inc. (WBN)

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh / Southwestern Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([homepage](https://wbninc.com/), [joining page](https://wbninc.com/join-now-intro/), [membership benefits](https://wbninc.com/wbn-membership-benefits/) and [chapters](https://wbninc.com/chapters/); opened 2026-12-29 morning): supports women business owners and professionals through chapters in Southwestern Pennsylvania; claims 20+ chapters. Chapter meetings, referrals, educational sessions, leadership development and all-chapter events. Dues $225 per year or $24 per month. Prospective members attend up to three meetings and are voted in by a chapter. Local chapters are folded into this regional row. Ligonier and Pittsburgh West are listed as chapters still to be built.

Additional notes from backfill:
- Also listed: Bunches in the Vine – All Chapter Showcase and Networking Night, 4 Feb 2027, Monte Cello's, Pittsburgh (RSVP deadline 31 Jan 2027); Lunch & Learn: Beyond the Blazer, Closet to Confidence, 3 Mar 2027. Leadership Training is held twice a year, in January and July. Visitors may attend up to three meetings before deciding; no price for visiting is stated.
- Career stages (2026-12-29): Women's Business Network, Inc. (WBN) says "WBN is proud to support the growth of women business owners and professionals through WBN’s network of chapters" (`founder`). Source: https://wbninc.com/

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
