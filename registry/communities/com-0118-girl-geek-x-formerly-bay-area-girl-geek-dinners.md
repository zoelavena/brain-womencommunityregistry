---
id: com-0118
type: community
name: "Girl Geek X (formerly Bay Area Girl Geek Dinners)"
url: https://girlgeek.io/
regions: [US-CA]
format: in-person
cost_model: free
price_tiers:
  - name: "Joining Girl Geek X"
    kind: dues-tier
    amount: 0
    includes: "'Join Girl Geek X – it's FREE!'"
    basis: claimed
sectors: [tech]
focus_areas: [tech-entrepreneurship]
socials:
  - https://www.facebook.com/girlgeekx
  - https://www.threads.com/@girlgeekx
  - https://www.instagram.com/girlgeekx
event_platforms:
  - platform: own-site
    url: https://girlgeek.io/attend/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://girlgeek.io/
    note: "Confirmed on official page (https://girlgeek.io/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: maggiewhite/bayareawomenintech (archived; last push 2019), listed as Bay Area Girl Geek Dinners and Bay Area Girls; also erinjerri/women-in-tech-groups (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://girlgeek.io/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://girlgeek.io/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://girlgeek.io/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://girlgeek.io/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlgeek.io/attend/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlgeek.io/conferences/elevate-2026/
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
org_type: nonprofit
join_url: https://girlgeek.io/subscribe/
newsletter_url: https://girlgeek.io/subscribe/
---

# Girl Geek X (formerly Bay Area Girl Geek Dinners)

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area; virtual events), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://girlgeek.io/) and [about](https://girlgeek.io/about/), opened 2026-12-24): "Connecting forward-looking women in tech for over a decade!"; "Hosting 250+ events over the past decade"; ELEVATE conference; "Call for 2027 SF Bay Area Girl Geek Dinners!" (4 Dec 2026); "Join Girl Geek X – it's FREE!". The about page says its co-founder "started Bay Area Girl Geek Dinners in 2008".

Additional notes from backfill:
- Dated items are articles and posts, not events.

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
