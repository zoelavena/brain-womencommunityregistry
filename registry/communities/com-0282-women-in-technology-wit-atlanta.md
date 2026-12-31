---
id: com-0282
type: community
name: "Women in Technology (WIT), Atlanta"
url: https://www.mywit.org/
regions: [US-GA]
cities: [Atlanta]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: Membership
    kind: dues-tier
    amount: 0
    includes: "'No membership fees required.'"
    basis: claimed
career_stages: [student, early-career, mid-career, executive]
top_career_stage: executive
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/WIT.GA
  - https://www.instagram.com/witatl
event_platforms:
  - platform: own-site
    url: https://mywit.org/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://mywit.org/
    note: "Confirmed on official page (https://mywit.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women in tech search; WIT Forum, 18 Nov 2026, and the January WIT Forum, 20 Jan 2027 (virtual) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.mywit.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.mywit.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://mywit.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://mywit.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://mywit.org/programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://mywit.org/about-us/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://mywit.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://mywit.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://mywit.org/programs/community-wide-events/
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
---

# Women in Technology (WIT), Atlanta

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://www.mywit.org/), opened 2026-12-15): "We help women explore, pursue, persist, and lead in tech careers"; pre-career programs for middle school, high school and college students; Careers in Action programs for women launching, transitioning to and leading in tech; WIT Forums; "No membership fees required"; a WIT Connect gala and networking event (search excerpt: "Save the date for 2027: Thursday, May 6, 2027"; that page returned 404 at the search URL). Not the same organization as WIT in the DC area. Tech, primary. U: how long it has run.

Additional notes from backfill:
- Listed forum is January 20, 2027, outside the events window. Testimonials ignored.
- Career stages (2026-12-29): Women in Technology (WIT), Atlanta says "Hands-on experiences and mentorship for middle school, high school, and college students." (`student`). Source: https://mywit.org/
- Career stages (2026-12-29): Women in Technology (WIT), Atlanta says "WIT Launch brings small cohorts of early-career women together to learn from mentors" (`early-career`). Source: https://mywit.org/programs/
- Career stages (2026-12-29): Women in Technology (WIT), Atlanta says "from middle schoolers to mid-career professionals to C-suite executives." (`mid-career`, `executive`). Source: https://mywit.org/about-us/
- Career stages (2026-12-29): Women in Technology (WIT), Atlanta also says "We support women and girls at every stage of their technology career journeys — from middle schoolers to mid-career"; this audience wording (girls and school-age audiences) is recorded only as a note. Source: https://mywit.org/about-us/

Logo on file: `registry/logos/women-in-technology-wit-atlanta.svg`.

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

- From first-touch notes (unverified): how long it has run.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
