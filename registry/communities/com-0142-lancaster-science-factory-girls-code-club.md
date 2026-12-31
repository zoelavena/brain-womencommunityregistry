---
id: com-0142
type: community
name: "Lancaster Science Factory — Girls Code Club"
url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
regions: [US-PA]
cities: [Lancaster]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Girls Code Club"
    kind: program-fee
    amount: 105
    period: per-event
    includes: "Eight lessons, a branded item and attendance incentives; scholarships available for financial need; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages: [student]
top_career_stage: student
sectors: [tech, stem]
focus_areas: [software-engineering, science-research]
event_platforms:
  - platform: own-site
    url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
  - platform: Blackbaud
    url: https://117990a.blackbaudhosting.com/117990a/packagetickets?tab=3
offers:
  - type: courses-training
    claim: "Girls Code Club"
    delivered: verified
    schedule:
      frequency: cohort-based
      session_length: "90 minutes"
    program_structure:
      intake: "Winter/Spring 2027: Sundays, 2027-01-31 to 2027-05-16; registration open"
      pairing: group
      meeting_frequency: biweekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
    note: "Confirmed on official page (https://lancastersciencefactory.org/stemeducation/girlscodeclub/) on 2026-12-31."
next_event:
  date: 2027-01-31
  url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
  title: "Girls Code Club — Winter/Spring 2027"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lancaster girls STEM coding event search (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/plan-your-visit/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0142-coh-001
    name: "Winter/Spring 2027 cohorts"
    kind: cohort
    starts_date: 2027-01-31
    dates_note: "Winter/Spring 2027: Sundays, 2027-01-31 to 2027-05-16; registration open"
    cycle_status: open
    source_url: https://lancastersciencefactory.org/stemeducation/girlscodeclub/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://lancastersciencefactory.org/membership/
contact_url: https://lancastersciencefactory.org/contact/
newsletter_url: https://lancastersciencefactory.org/contact/newsletter/
---

# Lancaster Science Factory — Girls Code Club

## The spill

Filed from `registry/candidates.md` (US (Lancaster, PA), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [Girls Code Club page](https://lancastersciencefactory.org/stemeducation/girlscodeclub/), opened 2026-12-30 morning): Winter/Spring 2027 coding program for girls ages 8–13, with two Sunday cohorts of eight lessons (31 Jan to 16 May 2027) on robots, micro:bits and coding basics. $105 per participant; scholarships for families with financial needs. U: cancellation terms for this program. Science centre girls' program; primary candidate (proposed).

Additional notes from backfill:
- Program of The Lancaster Science Factory. The Science Factory is at 454 New Holland Avenue, Lancaster; the program page itself does not name the city next to the cohorts.
- Most lessons are two weeks apart; the gap between 14 March and 4 April 2027 is three weeks.
- Social accounts on the pages belong to the host organization as a whole and were not recorded as accounts of this program.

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

- From first-touch notes (unverified): cancellation terms for this program.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
