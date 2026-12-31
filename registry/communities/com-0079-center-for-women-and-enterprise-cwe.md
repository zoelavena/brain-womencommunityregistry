---
id: com-0079
type: community
name: "Center for Women & Enterprise (CWE)"
url: https://cweonline.org/
org_type: nonprofit
regions: [US-MA, US-NH, US-RI, US-VT]
cities: [Vermont]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [executive, founder]
focus_areas: [general-tech]
top_career_stage: executive
socials:
  - https://www.facebook.com/CenterforWomenandEnterprise
  - https://www.linkedin.com/company/center-for-women-&-enterprise/
  - https://www.youtube.com/user/CWETalk
  - https://www.instagram.com/cwetalk
  - https://www.twitter.com/CWEtalk
event_platforms:
  - platform: own-site
    url: https://cweonline.org/about-us/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cweonline.org/
    note: "Confirmed on official page (https://cweonline.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cweonline.org/
    note: "Confirmed on official page (https://cweonline.org/) on 2026-12-31."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cweonline.org/
    note: "Confirmed on official page (https://cweonline.org/) on 2026-12-31."
  - type: resource-library
    claim: "Resource library or on-demand materials described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cweonline.org/
    note: "Confirmed on official page (https://cweonline.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-04-29
  url: https://cweonline.org/events/celebrating-women-who-lift-up-the-world-fundraiser-2026-2
  title: "Celebrating Women Who Lift Up the World Fundraiser 2027"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women's business center search; The Business Summit 2026 and the Celebrating Women Who Lift Up the World 2027 Gala (named on the homepage; dates not in the text read) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://cweonline.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://cweonline.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://cweonline.org/about-us/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://cweonline.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://cweonline.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://cweonline.org/build-your-business/rural-programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://cweonline.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cweonline.org/about-us/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cweonline.org/about-us/event-celebrating-women-who-lift-up-the-world-2027-gala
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
contact_url: https://cweonline.org/about-us/contact-us
---

# Center for Women & Enterprise (CWE)

## The spill

Filed from `registry/candidates.md` (US (Massachusetts; also New Hampshire, Rhode Island, Vermont), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://cweonline.org/), opened 2026-12-13 morning): "We lift up the women who lift up the world"; centers in Central and Eastern Massachusetts, New Hampshire, Rhode Island and Vermont; workshops, webinars and on-demand courses, a curated experience, certification programs, rural programs and WBE Circles; a nonprofit (Candid Platinum Seal). U: SBA funding (not stated in the text read), cost.

Additional notes from backfill:
- Homepage lists "The Business Summit 2026" and the "Celebrating Women Who Lift Up the World 2027 Gala" without dates.
- Career stages (2026-12-29): Center for Women & Enterprise (CWE) says "As a community of entrepreneurs, corporate executives, and economic development thought leaders" (`executive`). Source: https://cweonline.org/
- Career stages (2026-12-29): Center for Women & Enterprise (CWE) says "Join a supportive network of fellow rural and agricultural business owners." (`founder`). Source: https://cweonline.org/build-your-business/rural-programs

Logo on file: `registry/logos/center-for-women-and-enterprise-cwe.svg, center-for-women-and-enterprise-cwe-icon.svg`.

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

- From first-touch notes (unverified): SBA funding (not stated in the text read), cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA, US-NH, US-RI, US-VT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
