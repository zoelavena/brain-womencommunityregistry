---
id: com-0192
type: community
name: "Products by Women (Women in Product Hub)"
url: https://productsbywomen.com/
regions: [US-CA]
cities: ["San Francisco"]
reach: local
format: hybrid
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, product-management]
event_platforms:
  - platform: own-site
    url: https://productsbywomen.com/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://productsbywomen.com/, https://productsbywomen.com/events, https://productsbywomen.com/about)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://productsbywomen.com/
    note: "Mentioned briefly on https://productsbywomen.com/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Miro x Products by Women: End-of-Year Social & Game Night, 11 Dec 2026, San Francisco (aggregator only, not opened) (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://productsbywomen.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://productsbywomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://productsbywomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://productsbywomen.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://productsbywomen.com/about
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

# Products by Women (Women in Product Hub)

## The spill

Filed from `registry/candidates.md` (US (San Francisco events; online), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [homepage](https://productsbywomen.com/), opened 2026-12-10 morning): "The community for founders, PMs & tech leaders"; "20,000+ women founders, PMs, designers and technologists"; live workshops (AI Workflow Makeover, Tue 12 Jan 2027, 7pm ET, virtual; Build Your Own AI Interview Coach, Thu 14 Jan 2027, virtual); a job-referral initiative, ReferHer, "in pilot". Also seen as a Meetup group (not opened). U: cost, headquarters, legal form. Not the same as Women In Product (womenpm.org).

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

- From first-touch notes (unverified): cost, headquarters, legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
