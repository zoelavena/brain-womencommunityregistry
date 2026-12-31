---
id: com-0141
type: community
name: "Lancaster Science Factory — Girl Scout Programs"
url: https://lancastersciencefactory.org/stemeducation/girlscouts/
regions: [US-PA]
cities: [Lancaster]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Girl Scout visits"
    kind: program-fee
    amount: 0
    period: per-event
    includes: "Free admission for all levels of Girl Scouts and their leaders with proof; currency not stated"
    basis: claimed
  - name: "Scientific Achievement Patches"
    kind: add-on
    amount: 3
    period: one-time
    includes: "Per patch; currency not stated"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "Badge workshops: cancellation received less than one week before the workshop gets a refund of half the registration cost; earlier cancellations get a full refund. Full refund if the Science Factory cancels. Cancellation steps were not stated."
  free_trial: not-stated
  expensable: not-stated
career_stages: [student]
top_career_stage: student
sectors: [tech, stem]
focus_areas: [hardware-engineering, engineering, science-research]
event_platforms:
  - platform: own-site
    url: https://lancastersciencefactory.org/events/
offers:
  - type: workshops
    claim: "Girl Scout badge workshops"
    delivered: verified
    schedule:
      frequency: irregular
      session_length: "1 hour"
    program_structure:
      pairing: group
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lancastersciencefactory.org/stemeducation/girlscouts/
    note: "Confirmed on official page (https://lancastersciencefactory.org/stemeducation/girlscouts/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-30
  coverage: partial
  events:
    - date: 2026-10-17
      title: "Girl Scout Badge Workshops (Robotics)"
      url: https://lancastersciencefactory.org/event/girl-scout-badge-workshops-robotics/2026-12-12/
      city: Lancaster
    - date: 2026-11-14
      title: "Girl Scout Badge Workshops- Mechanical Engineering"
      url: https://lancastersciencefactory.org/event/girl-scout-badge-workshops-mechanical-engineering/2027-01-16/
      city: Lancaster
    - date: 2026-12-12
      title: "Girl Scout Badge Workshops (Robotics)"
      url: https://lancastersciencefactory.org/event/girl-scout-badge-workshops-robotics/2026-12-12/
      city: Lancaster
next_event:
  date: 2027-01-16
  city: Lancaster
  url: https://lancastersciencefactory.org/event/girl-scout-badge-workshops-mechanical-engineering/2027-01-16/
  title: "Girl Scout Badge Workshops- Mechanical Engineering"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lancaster girls STEM coding event search; Girl Scout robotics workshop (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lancastersciencefactory.org/stemeducation/girlscouts/
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/stemeducation/girlscouts/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lancastersciencefactory.org/private-events/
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
join_url: https://lancastersciencefactory.org/membership/
contact_url: https://lancastersciencefactory.org/contact/
newsletter_url: https://lancastersciencefactory.org/contact/newsletter/
---

# Lancaster Science Factory — Girl Scout Programs

## The spill

Filed from `registry/candidates.md` (US (Lancaster, PA), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [Girl Scout Programs page](https://lancastersciencefactory.org/stemeducation/girlscouts/), [robotics workshop page](https://lancastersciencefactory.org/event/girl-scout-badge-workshops-robotics/2026-12-12/) and [mechanical engineering workshop page](https://lancastersciencefactory.org/event/girl-scout-badge-workshops-mechanical-engineering/2027-01-16/), opened 2026-12-30 morning): the Science Factory partners with Girl Scouts to offer free visits to registered Girl Scouts, Scientific Achievement Patches ($3), robotics and mechanical engineering badge workshops for Daisies, Brownies and Juniors, and camp-ins. U: the price of the January 2027 badge workshops. Science centre girls' program; primary candidate (proposed).

Additional notes from backfill:
- Program of The Lancaster Science Factory and a partnership with Girl Scouts; not filed as a Girl Scouts council.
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

- From first-touch notes (unverified): the price of the January 2027 badge workshops.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
