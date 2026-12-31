---
id: com-0072
type: community
name: "Boston Business Women (BBW)"
url: https://bostonbusinesswomen.com/
regions: [US-MA]
cities: [Boston, "New England"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: workshops
    claim: "Weekly Business Support Sessions for Members"
    delivered: verified
    schedule:
      frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://bostonbusinesswomen.com/the-inner-circle-membership/affiliate-program/
    note: "Confirmed on official page (https://bostonbusinesswomen.com/the-inner-circle-membership/affiliate-program/) on 2026-12-31."
  - type: networking-events
    claim: "Quarterly Marketing Strategy Calls (VIP Only)"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://bostonbusinesswomen.com/
    note: "Confirmed on official page (https://bostonbusinesswomen.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women founders search; Wild Wealth Summit, Mon 11 Jan 2027, 9am–5pm, Four Seasons Hotel Boston (homepage banner; Eventbrite in search) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://bostonbusinesswomen.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://bostonbusinesswomen.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://bostonbusinesswomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bostonbusinesswomen.com/events-calendar/category/public-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bostonbusinesswomen.com/the-inner-circle-membership/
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
join_url: https://bostonbusinesswomen.com/the-inner-circle-membership/
contact_url: https://bostonbusinesswomen.com/contact/
---

# Boston Business Women (BBW)

## The spill

Filed from `registry/candidates.md` (US (Boston; New England), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://bostonbusinesswomen.com/) and [Inner Circle page](https://bostonbusinesswomen.com/the-inner-circle-membership/), opened 2026-12-13 morning, through a page reader; plain fetch got HTTP 202): "The #1 networking group for Women in New England"; members promote to "55k+ women entrepreneurs" in its Facebook group, weekly business support sessions, local in-person events and virtual speed networking. Inner Circle prices shown with a Black Friday offer: "$297/year (reg. $497)" or "NOW $24/M"; a higher tier "$797/year (reg. $997)".

Additional notes from backfill:
- Page claims "We host hundreds of events each year" (community's own claim); no dated events or prices shown. Testimonials ignored.
- Career stages (2026-12-29): Boston Business Women (BBW) says "Boston Business Women cultivates growth for female entrepreneurs through networking, events, workshops, and our membership program." (`founder`). Source: https://bostonbusinesswomen.com/

Logo on file: `registry/logos/boston-business-women-bbw.svg`.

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

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
