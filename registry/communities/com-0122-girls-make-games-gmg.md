---
id: com-0122
type: community
name: "Girls Make Games (GMG)"
url: https://www.girlsmakegames.com/
regions: [US-CA, US-WA]
format: hybrid
cost_model: free
price_tiers:
  - name: "GMG Workshops"
    kind: program-fee
    amount: 0
    includes: "'Pre-register for Free GMG Workshops'"
    basis: claimed
who_can_join: women-and-gender-diverse
career_stages: [student]
top_career_stage: student
sectors: [tech]
focus_areas: [software-engineering]
socials:
  - https://www.youtube.com/@GirlsMakeGames
  - https://www.facebook.com/girlsmakegames
  - https://www.instagram.com/girlsmakegames
  - https://www.linkedin.com/company/girls-make-games/
  - https://medium.com/@girlsmakegames
offers:
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.girlsmakegames.com/
    note: "Confirmed on official page (https://www.girlsmakegames.com/) on 2026-12-31."
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.girlsmakegames.com/
    note: "Confirmed on official page (https://www.girlsmakegames.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area girls STEM search; 2026 in-person summer camps (search result, then own page) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.girlsmakegames.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.girlsmakegames.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.girlsmakegames.com/launchpad
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.girlsmakegames.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsmakegames.com/games
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.girlsmakegames.com/launchpad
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
contact_url: https://www.girlsmakegames.com/contact
---

# Girls Make Games (GMG)

## The spill

Filed from `registry/candidates.md` (US (Bay Area, CA; also Los Angeles and Redmond, WA), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [2026 summer camps page](https://www.girlsmakegames.com/2026-summer-camps), opened 2026-12-17 morning): three-week game development camps, "Open to girls and non-binary kids ages 8-18 years old"; July 6–24, 2026; flagship camps in "Redmond, WA / Bay Area, CA / Los Angeles, CA"; "$2,300 for 3 weeks (LA camp - $0 for 3 weeks; Courtesy of the Girls Make Games Scholarship Fund)". Also lists a Summer Fellowship [18+], game jams and an online safety program (not opened). Girls' program, so primary. U: exact Bay Area venue, organization form (the nav names LearnDistrict Inc.).

Additional notes from backfill:
- Summer camps run 3 weeks; camp prices not shown. Audience is girls.
- Career stages (2026-12-29): Girls Make Games (GMG) says "access and support to girls and non-binary students all around the world through summer camps" (`student`). Source: https://www.girlsmakegames.com/launchpad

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

- From first-touch notes (unverified): exact Bay Area venue, organization form (the nav names LearnDistrict Inc.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA, US-WA]`. Previous value: `[US]` (filed 2026-12-31).
