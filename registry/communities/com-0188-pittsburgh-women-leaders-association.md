---
id: com-0188
type: community
name: "Pittsburgh Women Leaders Association"
url: https://pittsburghwomenleaders.org/index.html
org_type: chapter
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: hybrid
cost_model: membership
price_tiers:
  - name: "Professional Membership"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Sale price; page says price returns to $399/year; currency not stated"
    basis: claimed
  - name: "Featured Membership"
    kind: dues-tier
    amount: 495
    period: year
    includes: "All Professional benefits plus added visibility; currency not stated"
    basis: claimed
  - name: "Events-Only & Supporters"
    kind: dues-tier
    amount: 199
    period: year
    includes: "12 monthly sessions; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "The official Cancel or Refund link leads to an auto-renew cancellation page on secure-summit.com; no notice window was found"
  free_trial: "yes"
  expensable: not-stated
career_stages: [returner]
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://pittsburghwomenleaders.org/schedule.html
offers:
  - type: workshops
    claim: "Women Rising sessions"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://pittsburghwomenleaders.org/benefits.html
    note: "Confirmed on official page (https://pittsburghwomenleaders.org/benefits.html) on 2026-12-31."
  - type: workshops
    claim: "HerWealth sessions"
    delivered: verified
    schedule:
      frequency: monthly
      session_length: "1 hour"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://pittsburghwomenleaders.org/benefits.html
    note: "Confirmed on official page (https://pittsburghwomenleaders.org/benefits.html) on 2026-12-31."
next_event:
  date: 2027-01-20
  url: https://pittsburghwomenleaders.org/index.html
  title: "Pittsburgh Women Rising Winter 2027"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh women entrepreneurs and women executives event searches (Pittsburgh Women Rising, 20 Jan 2027) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://pittsburghwomenleaders.org/index.html
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://pittsburghwomenleaders.org/schedule.html
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://pittsburghwomenleaders.org/index.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://pittsburghwomenleaders.org/schedule.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://pittsburghwomenleaders.org/benefits.html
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
join_url: https://pittsburghwomenleaders.org/schedule.html
---

# Pittsburgh Women Leaders Association

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh; online), found 2026-12-29) during the December 2026 candidate clean-up.

V ([homepage](https://pittsburghwomenleaders.org/index.html), [schedule](https://pittsburghwomenleaders.org/schedule.html) and [questions page](https://pittsburghwomenleaders.org/questions.html); opened 2026-12-29 morning): monthly Women Rising sessions and HerWealth sessions, peer Success Teams, recordings and leadership resources for professional women. Professional Membership $199/year, Featured Membership $495/year. Next listed event 20 Jan 2027, virtual. Likely chapter of the Women Leaders Association; sister rows include Denver, Seattle and Salt Lake City Women Leaders Association.

Additional notes from backfill:
- The schedule page advertises a free 14-day trial. The January 2027 conference is listed as Pittsburgh Women Rising Winter 2027, while the homepage text also calls the gathering WomenRising 2026. Speakers are described as senior women executives; the pages do not limit membership to executives. No social account links found on the schedule page.
- Career stages (2026-12-29): Pittsburgh Women Leaders Association says "Our career re-entry support, skill refresh programs and workshops teach members to frame an employment gap as a strength" (`returner`). Source: https://pittsburghwomenleaders.org/schedule.html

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
