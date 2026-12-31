---
id: com-0213
type: community
name: "Sisters Female Founders"
url: https://femsf.com/
regions: [US-CA]
reach: provincial-state
format: hybrid
cost_model: free
focus_areas: [general-tech]
price_tiers:
  - name: Workshops
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free for members, always"
    basis: claimed
access:
  join_route: application
  selective: selective
event_platforms:
  - platform: own-site
    url: https://femsf.com/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: members-only
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://femsf.com/
    note: "Confirmed on official page (https://femsf.com/) on 2026-12-31, gated behind membership/portal."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://femsf.com/events
    note: "Confirmed on official page (https://femsf.com/events) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Powered by Women name search; Sisters Female Founders events page in results; Sisters Female Founders Breakfast, 16–17 Dec 2026, San Francisco (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://femsf.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://femsf.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://femsf.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://femsf.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://femsf.com/about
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

# Sisters Female Founders

## The spill

Filed from `registry/candidates.md` (US (San Francisco and Silicon Valley; online workshops), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://femsf.com/) and [events page](https://femsf.com/events), opened 2026-12-17 morning): "Sisters is a members-only community for women building early-stage companies. Free workshops, investor intros, advisors, and honest feedback"; join by application, reviewed weekly. "Most gatherings are in San Francisco and across Silicon Valley; workshops are online". Monthly founder breakfasts, monthly hikes, pitch nights and retreats. "Join free"; the community page says "Answer one question a month from what you have actually done. That is the whole membership fee." Says "357 Sisters". Upcoming listed: Sisters Female Founders Breakfast (Wed 16 – Thu 17 Dec 2026) and Sisters Female Founders Hike (Sat 12 Dec 2026), both San Francisco. Women founders community. U: legal form.

Additional notes from backfill:
- Members-only community. "We review: Every Monday, a real person reads every application." Membership price not shown.

Logo on file: `registry/logos/sisters-female-founders.png`.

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

- From first-touch notes (unverified): legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
