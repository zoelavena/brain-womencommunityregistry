---
id: com-0298
type: community
name: "Women's Enterprise Development Center (WEDC)"
url: https://wedcbiz.org/
org_type: registered-charity
regions: [US-NY]
reach: provincial-state
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/WEDCbiz
  - https://www.twitter.com/wedcbiz
  - "https://www.linkedin.com/company/women's-enterprise-development-center-inc/"
  - https://www.instagram.com/wedcbiz
event_platforms:
  - platform: own-site
    url: https://wedcbiz.org/events/
  - platform: own-site
    url: https://wedcbiz.org/entrepreneur/webinars/
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wedcbiz.org/
    note: "Confirmed on official page (https://wedcbiz.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wedcbiz.org/
    note: "Confirmed on official page (https://wedcbiz.org/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-15
      title: "Laboratorio para el Crecimiento Emprendedor (Westchester)"
      url: https://wedcbiz.org/
    - date: 2026-09-29
      title: "Entrepreneur Growth Lab (Westchester)"
      url: https://wedcbiz.org/
next_event:
  date: 2027-01-05
  url: https://wedcbiz.org/event/talents-into-side-hustle/
  title: "Ready to Turn Your Talents into a Side Hustle?"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed under White Plains / Westchester County; reached while tracing Westchester women's business searches (found 2026-12-21; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wedcbiz.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://wedcbiz.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://wedcbiz.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://wedcbiz.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://wedcbiz.org/entrepreneur/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://wedcbiz.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wedcbiz.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wedcbiz.org/entrepreneur/webinars/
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
---

# Women's Enterprise Development Center (WEDC)

## The spill

Filed from `registry/candidates.md` (US (Westchester County and the Hudson Valley, NY), found 2026-12-21) during the December 2026 candidate clean-up.

V (official [homepage](https://wedcbiz.org/), opened 2026-12-21 morning): "a 501(c)(3) corporation, has been empowering women entrepreneurs to build successful small businesses since 1997 in Westchester County and the Hudson Valley. Our overarching goal is to build a vibrant community of women business owners". "Our programs and services are available to everyone." Programs named: Entrepreneur Growth Lab, workshops, Advanced Business Advisor, webinars, Childcare Business Accelerator, financial assistance, loans, and Spanish-language programs. Listed: Entrepreneur Growth Lab (Westchester), September 29, 2026. U: cost, whether it is an SBA women's business center. Borderline: a training and lending centre that describes a community of women business owners; open to everyone that centres women (Zoe, 2026-12-10).

Additional notes from backfill:
- January and March 2027 programs are outside the events window. No prices shown.
- Career stages (2026-12-29): Women's Enterprise Development Center (WEDC) says "Free programs and services for women and minority entrepreneurs in Westchester, Rockland, Putnam, Duchess, Ulster, Orange, Sullivan Counties." (`founder`). Source: https://wedcbiz.org/entrepreneur/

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

- From first-touch notes (unverified): cost, whether it is an SBA women's business center.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
