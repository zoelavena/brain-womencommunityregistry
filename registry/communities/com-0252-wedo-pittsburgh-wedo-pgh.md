---
id: com-0252
type: community
name: "WEDO Pittsburgh (WEDO PGH)"
url: https://wedopgh.com/
org_type: chapter
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: in-person
cost_model: pay-what-you-can
price_tiers:
  - name: "What do WEDO? – minimum ticket"
    kind: event-ticket
    amount: 5
    currency: USD
    period: per-event
    includes: "Pay what you can"
    basis: claimed
  - name: "What do WEDO? – maximum suggested ticket"
    kind: event-ticket
    amount: 25
    currency: USD
    period: per-event
    includes: "Pay what you can; breakfast, lunch and afternoon drinks and snacks included"
    basis: claimed
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/wedopgh
  - https://www.linkedin.com/company/wedopgh/
  - https://facebook.com/wedopgh
event_platforms:
  - platform: Luma
    url: https://luma.com/wedopgh
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wedopgh.com/
    note: "Mentioned briefly on https://www.wedopgh.com/ on 2026-12-31, without full program details or schedule."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wedopgh.com/
    note: "Confirmed on official page (https://www.wedopgh.com/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wedopgh.com/
    note: "Confirmed on official page (https://www.wedopgh.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-11-19
      title: "What do WEDO?"
      url: https://luma.com/sy1jn8tf
      city: Pittsburgh
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh women founders event search (What do WEDO?, 19 Nov 2026, Luma) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wedopgh.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://luma.com/sy1jn8tf
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.wedopgh.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/wedopgh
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
newsletter_url: https://wedopgh.com/
---

# WEDO Pittsburgh (WEDO PGH)

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh), found 2026-12-29) during the December 2026 candidate clean-up.

V ([WEDO Pittsburgh homepage](https://wedopgh.com/) and its Luma [summit page](https://luma.com/sy1jn8tf); opened 2026-12-29 morning): for women founders at every stage, aspiring entrepreneurs and their supporters. Offers workshops, resources, connections, and a community of peers and mentors. Likely chapter of the Women's Entrepreneurship Day Organization; its Luma page calls it the Pittsburgh chapter of that organization. The 19 Nov 2026 summit was pay what you can, $5–$25.

Additional notes from backfill:
- Likely chapter of the Women's Entrepreneurship Day Organization. The Luma calendar showed no upcoming events. The summit page has a Refund Policy label, but the policy text was not visible. The homepage links to the Facebook account over http; recorded with https.
- Career stages (2026-12-29): WEDO Pittsburgh (WEDO PGH) says "The Women's Entrepreneurship Day Organization is building the world's largest grassroots force for women entrepreneurs." (`founder`). Source: https://www.wedopgh.com/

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
