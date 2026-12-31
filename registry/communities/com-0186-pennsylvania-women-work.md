---
id: com-0186
type: community
name: "Pennsylvania Women Work"
url: https://www.pawomenwork.org/
regions: [US-PA]
format: hybrid
cost_model: unverified
career_stages: [early-career, career-changer, returner]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/PAWomenWork/
  - https://www.linkedin.com/company/pennsylvania-women-work/
  - https://instagram.com/pa_womenwork
  - https://www.youtube.com/channel/UCRO9vqLioPRyiWkAQRw5AAA
event_platforms:
  - platform: own-site
    url: https://www.pawomenwork.org/events/
offers:
  - type: networking-events
    claim: "New Choices"
    delivered: verified
    schedule:
      frequency: cohort-based
      session_length: "Five-day virtual workshop"
    program_structure:
      intake: "Twice monthly throughout the year"
      meeting_frequency: not-stated
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pawomenwork.org/
    note: "Confirmed on official page (https://www.pawomenwork.org/) on 2026-12-31."
  - type: networking-events
    claim: "3 Cups of Coffee"
    delivered: verified
    schedule:
      frequency: not-stated
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pawomenwork.org/
    note: "Confirmed on official page (https://www.pawomenwork.org/) on 2026-12-31."
next_event:
  date: 2027-01-11
  url: https://www.pawomenwork.org/event/new-choices-44/
  title: "New Choices"
outcomes_claimed:
  - claim: "Graduates have an average 80% placement rate into new or better employment, paid training, or educational programs"
    kind: placements
    as_of: 2026-12-29
    claimed_at: https://www.pawomenwork.org/
  - claim: "More than 225 professional mentoring relationships are created each year through the 3 Cups of Coffee program"
    kind: other
    as_of: 2026-12-29
    claimed_at: https://www.pawomenwork.org/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: pawomenleaders.org Pennsylvania directory (opened) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.pawomenwork.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.pawomenwork.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pawomenwork.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pawomenwork.org/events/photo/page/2/?shortcode=58058c59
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
contact_url: https://www.pawomenwork.org/contact-us/
---

# Pennsylvania Women Work

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh and Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([homepage](https://www.pawomenwork.org/), [job search assistance](https://www.pawomenwork.org/job-search-assistance/) and [participant services](https://www.pawomenwork.org/participant-services/); opened 2026-12-29 morning): Pittsburgh-based organization helping women advance in their careers. Job search coaching, New Choices five-day virtual workshops, 3 Cups of Coffee mentoring, RISE for New Americans and ReWork for people re-entering the workforce; additional participant services include mock interviews and transportation assistance. Next listed program starts 11 Jan 2027. U: cost.

Additional notes from backfill:
- Career stages come from the New Choices description: people beginning their career, re-entering after a break, moving up, or changing careers. The homepage invites established professionals to lend their skills but does not name a senior audience for its programs. Also lists A Closer Look: New Year Goal Setting on 19 Jan 2027 and Financial Wellness Series – Making Budgets Work on 22 Jan 2027.
- Career stages (2026-12-29): Pennsylvania Women Work says "Our ReWork program provides the skills and resources needed for individuals re-entering the workforce to thrive." (`returner`). Source: https://www.pawomenwork.org/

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
