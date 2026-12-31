---
id: com-0291
type: community
name: "Women Who Do Data (W2D2)"
url: https://www.w2d2.org/
regions: [US]
reach: international
cost_model: free
price_tiers:
  - name: Membership
    kind: dues-tier
    amount: 0
    includes: "'No membership dues or paywalls'"
    basis: claimed
sectors: [tech, stem]
focus_areas: [data-ai, science-research]
access:
  join_route: application
socials:
  - https://www.linkedin.com/company/womenwhododata/
  - https://www.instagram.com/womenwhododata
  - https://medium.com/@womenwhododata
  - https://www.youtube.com/@WomenWhoDoData
event_platforms:
  - platform: own-site
    url: https://www.w2d2.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.w2d2.org/membership
    note: "Confirmed on official page (https://www.w2d2.org/membership) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.w2d2.org/about-us
    note: "Confirmed on official page (https://www.w2d2.org/about-us) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.w2d2.org/
    note: "Confirmed on official page (https://www.w2d2.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-27
      title: "PRISM 2027 Research Project Spotlights + Q&A Session 2"
      url: https://www.w2d2.org/all-events/prism-2027a-qa2
next_event:
  date: 2026-12-27
  url: https://www.w2d2.org/all-events/prism-2027a-qa2
  title: "PRISM 2027 Research Project Spotlights + Q&A Session 2 — W2D2"
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: WWCode legacy list (gravitytrope/wwcode-legacygroups), Women Who Code Data Science spinoff (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.w2d2.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.w2d2.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.w2d2.org/all-events/prism-2027a-qa2
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.w2d2.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.w2d2.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.w2d2.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.w2d2.org/membership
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
format: hybrid
join_url: https://www.w2d2.org/membership
---

# Women Who Do Data (W2D2)

## The spill

Filed from `registry/candidates.md` (US (online, global), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.w2d2.org/) and [membership page](https://www.w2d2.org/membership), opened 2026-12-24): "a global, online community where women and underrepresented professionals build careers in data and AI, with pathways into AI safety"; "500+ members", "50+ countries", "100% free No membership dues or paywalls"; industry projects, a PRISM AI Safety Research Fellowship, a private Discord, learning and mentorship. The legacy list names it as the successor to Women Who Code Data Science and gives only a Discord link.

Additional notes from backfill:
- 'Apply to our flagship PRISM AI Safety Research Fellowship.'

Logo on file: `registry/logos/women-who-do-data-w2d2.png`.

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
