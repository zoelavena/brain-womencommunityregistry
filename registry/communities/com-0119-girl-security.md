---
id: com-0119
type: community
name: "Girl Security"
url: https://girlsecurity.org/
regions: [US]
reach: national
cost_model: unverified
career_stages: [mid-career, career-changer]
focus_areas: [general-tech]
top_career_stage: student
socials:
  - https://www.linkedin.com/company/girl-security/
  - https://www.instagram.com/girlsecurity_
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://girlsecurity.org/programs
    note: "Confirmed on official page (https://girlsecurity.org/programs) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: alamba3890/Women-in-Tech-Resources (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://girlsecurity.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://girlsecurity.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://girlsecurity.org/programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://girlsecurity.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlsecurity.org/programs
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlsecurity.org/about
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
contact_url: https://girlsecurity.org/contact-us
newsletter_url: https://mailchi.mp/girlsecurity/newsletter-sign-up
---

# Girl Security

## The spill

Filed from `registry/candidates.md` (US (national), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://girlsecurity.org/), opened 2026-12-24): "helps girls and young women build meaningful careers and shape the future of national security"; programs, community, Design Lab. Girls' program.

Additional notes from backfill:
- Audience is girls and young women. Latest news items are announcements (November 3, 2026 and July 31, 2026), not events. Impact figures are the community's own claim. No prices shown.
- Career stages (2026-12-29): Girl Security says "We also reserve a small part of our cohort for mid-career mentees who are aged 27+." (`mid-career`). Source: https://girlsecurity.org/programs
- Career stages (2026-12-29): Girl Security says "Mid-Career: For those aged 27+ exploring career changes or seeking specific career advice." (`career-changer`). Source: https://girlsecurity.org/programs
- Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state mid-career.

Logo on file: `registry/logos/girl-security.svg`.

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

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
