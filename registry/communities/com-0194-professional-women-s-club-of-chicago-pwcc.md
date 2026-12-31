---
id: com-0194
type: community
name: "Professional Women's Club of Chicago (PWCC)"
url: https://www.pwcc.org/
regions: [US-IL]
cities: [Chicago]
reach: local
format: hybrid
cost_model: free
sectors: [tech, cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/PWCChicago
  - https://www.linkedin.com/company/professional-womens-club-of-chicago/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pwcc.org/
    note: "Confirmed on official page (https://www.pwcc.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pwcc.org/
    note: "Confirmed on official page (https://www.pwcc.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-16
      title: "Health & Wellness SIG: Annual Wellness Gift Exchange"
      url: https://www.pwcc.org/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: chicagowomenleaders.org Chicago directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.pwcc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.pwcc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.pwcc.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pwcc.org/20262027-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pwcc.org/why-join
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
join_url: https://www.pwcc.org/why-join
contact_url: https://www.pwcc.org/contact
---

# Professional Women's Club of Chicago (PWCC)

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://www.pwcc.org/), opened 2026-12-23 morning through the page reader): "Professional Women's Club of Chicago provides networking connections that support, enrich and inspire women to advance professionally and personally." "PWCC is open to women from all industries and life stages". Monthly speaker-led luncheons, special interest groups, mentorship program. Groups include "TECH CONNECT", finance, attorneys and young professionals. Events listed: PWCC Virtual Info Session, December 14, 2026; PWCC Spotlight Session, December 15, 2026; Health & Wellness SIG gift exchange, December 16, 2026. U: dues.

Additional notes from backfill:
- Page says PWCC is open to women from all industries and life stages. No prices shown.

Logo on file: `registry/logos/professional-womens-club-of-chicago-pwcc.png`.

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

- From first-touch notes (unverified): dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
