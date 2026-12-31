---
id: com-0124
type: community
name: "Girls Who Code"
url: https://girlswhocode.com/
regions: [US]
reach: national
cost_model: free
price_tiers:
  - name: Programs
    kind: program-fee
    amount: 0
    period: one-time
    includes: "'Girls Who Code programs are free'; period not stated"
    basis: claimed
career_stages: [student, early-career]
top_career_stage: student
sectors: [tech, stem]
focus_areas: [software-engineering, data-ai, cybersecurity, science-research]
socials:
  - https://www.instagram.com/girlswhocode
  - https://www.youtube.com/user/GirlsWhoCode
  - https://www.facebook.com/GirlsWhoCode
  - https://www.twitter.com/girlswhocode
  - https://www.linkedin.com/school/girlswhocode/
offers:
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://girlswhocode.com/
    note: "Confirmed on official page (https://girlswhocode.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
outcomes_claimed:
  - claim: "Has served 860,000 girls, women, and nonbinary individuals (community's own claim)"
    kind: other
    as_of: 2026-12-25
    claimed_at: https://girlswhocode.com/
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: New York girls' coding search; a free \"Girls Who Code program\" run by the United Cultural Association in Brooklyn, Saturdays from 17 Oct 2026, 1–3pm, 829 63rd St (Eventbrite, opened); Girls Who Code was also named as a partner at the Intrepid Museum day (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://girlswhocode.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://girlswhocode.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://girlswhocode.com/programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://girlswhocode.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlswhocode.com/about-us/strategic-plan
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://girlswhocode.com/programs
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
format: hybrid
contact_url: https://girlswhocode.com/contact-us
---

# Girls Who Code

## The spill

Filed from `registry/candidates.md` (US (national), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [homepage](https://girlswhocode.com/), opened 2026-12-10 morning): Clubs for 3rd–12th graders and Pathways for high school students, with AI, cybersecurity and data science courses. "Girls Who Code programs are free." Says it "has served 860,000 girls, women, and nonbinary individuals" and has "425,000" alumni. Girls' program, so primary. U: headquarters, New York clubs, and whether the United Cultural Association program is an official club.

Additional notes from backfill:
- Career stages (2026-12-29): Girls Who Code says "supporting college-aged students and early career professionals (18-25)" (`student`, `early-career`). Source: https://girlswhocode.com/programs
- Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state early-career.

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

- From first-touch notes (unverified): headquarters, New York clubs, and whether the United Cultural Association program is an official club.
