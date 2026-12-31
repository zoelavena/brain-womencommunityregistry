---
id: com-0097
type: community
name: "DivInc — Women in Tech Accelerator"
url: https://divinc.org/active-accelerators/women-in-tech
regions: [US-TX]
cities: [Austin]
reach: local
format: in-person
cost_model: unverified
career_stages: [student, founder]
top_career_stage: student
sectors: [tech]
focus_areas: [tech-entrepreneurship]
access:
  join_route: application
offers:
  - type: courses-training
    claim: "Women in Tech Accelerator"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      duration: "10-week program, including two in-person weeks in Austin, Texas"
      intake: "Begins September 21st, 2026; applications closed Friday, September 4"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://divinc.org/active-accelerators/women-in-tech
    note: "Confirmed on official page (https://divinc.org/active-accelerators/women-in-tech) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin women founders search on Luma; DivInc Women in Tech Accelerator: Demo Day, Fri 11 Dec 2026, 1–5pm CST, Indeed Tower, Austin (Luma, opened) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://divinc.org/active-accelerators/women-in-tech
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://divinc.org/internships
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://divinc.org/active-accelerators/women-in-tech
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://divinc.org/active-accelerators/women-in-tech
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://divinc.org/internships
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://divinc.org/about
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0097-coh-001
    name: "Women in Tech Accelerator"
    kind: program
    city: Austin
    closes_date: 2026-09-04
    starts_date: 2026-09-21
    cycle_status: started
    source_url: https://divinc.org/active-accelerators/women-in-tech
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
org_type: nonprofit
contact_url: https://divinc.org/contact-us
---

# DivInc — Women in Tech Accelerator

## The spill

Filed from `registry/candidates.md` (US (Austin; also Houston), found 2026-12-19) during the December 2026 candidate clean-up.

V (community-run [Luma event page](https://luma.com/f2yhk0cd) and official [program page](https://divinc.org/active-accelerators/women-in-tech), opened 2026-12-19 morning): "DivInc's Women in Tech Accelerator identifies and supports innovative women-led startups across any industry. Through this intensive 10-week program, we work hand in hand with women founders as they build thriving companies, unlock capital readiness, and amplify women's voices in the tech ecosystem. Free to participate. 0% equity taken." Began September 21st, 2026, with two in-person weeks in Austin, including kickoff and Demo Day. Applications closed Friday, September 4. DivInc also lists a Women's Accelerator. U: whether alumni stay connected as a community. Borderline: an accelerator program, not an ongoing community?

Additional notes from backfill:
- Applications are closed. No price or equity terms shown.
- Career stages (2026-12-29): DivInc — Women in Tech Accelerator says "designed to connect emerging student talent from minority serving institutions with innovative startup companies" (`student`). Source: https://divinc.org/internships
- Career stages (2026-12-29): DivInc — Women in Tech Accelerator says "We are intentional about supporting the whole founder, not just the company." (`founder`). Source: https://divinc.org/active-accelerators/women-in-tech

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

- From first-touch notes (unverified): whether alumni stay connected as a community.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
