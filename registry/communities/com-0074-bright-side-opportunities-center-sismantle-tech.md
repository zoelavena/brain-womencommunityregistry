---
id: com-0074
type: community
name: "Bright Side Opportunities Center — Sismantle{Tech}"
url: https://www.brightsideopportunities.org/sismantle-tech
regions: [US-PA]
cities: [Lancaster]
reach: local
format: in-person
cost_model: unverified
career_stages: [student]
top_career_stage: student
sectors: [tech]
focus_areas: [cybersecurity, tech-leadership]
event_platforms:
  - platform: own-site
    url: https://www.brightsideopportunities.org/sismantle-tech
offers:
  - type: networking-events
    claim: "Sismantle{Tech}"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "2026 program: 2026-06-22 to 2026-07-31"
      pairing: group
      meeting_frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.brightsideopportunities.org/rental-spaces/events
    note: "Confirmed on official page (https://www.brightsideopportunities.org/rental-spaces/events) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-30
  coverage: partial
  events:
    - date: 2026-06-22
      title: "Sismantle{Tech} 2026 summer program (2026-06-22 to 2026-07-31)"
      url: https://www.brightsideopportunities.org/sismantle-tech
      city: Lancaster
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "search: Lancaster women AI data cybersecurity coding event (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.brightsideopportunities.org/sismantle-tech
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://www.brightsideopportunities.org/sismantle-tech
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.brightsideopportunities.org/rental-spaces/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.brightsideopportunities.org/benefits/membership-cost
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
price_notes: "Checked 2026-12-31: Bright Side Opportunities Center lists facility/fitness membership rates ($275/yr standard), but Sismantle{Tech} program cost was not stated on opened pages."
join_url: https://www.brightsideopportunities.org/benefits/membership-cost
---

# Bright Side Opportunities Center — Sismantle{Tech}

## The spill

Filed from `registry/candidates.md` (US (Lancaster, PA), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [Sismantle{Tech} page](https://www.brightsideopportunities.org/sismantle-tech), opened 2026-12-30 morning): a 6-week summer program for Lancaster County high school girls, run 22 Jun to 31 Jul 2026, weekdays 9am–4pm. Covers cybersecurity basics, tech problem-solving, leadership and financial literacy, with mentors and weekly community-building circles. Participants who complete it earn a $1,500 stipend. U: 2027 dates, participant cost. Girls' program; primary candidate (proposed).

Additional notes from backfill:
- Program of Bright Side Opportunities Center. The $1,500 stipend is paid to participants who complete the program; it is not a fee.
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

- From first-touch notes (unverified): 2027 dates, participant cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
