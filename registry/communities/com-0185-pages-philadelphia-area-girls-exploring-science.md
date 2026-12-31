---
id: com-0185
type: community
name: "PAGES (Philadelphia Area Girls Exploring Science)"
url: https://www.pagesprogram.org/about-us
regions: [US-PA]
cities: [Villanova, Philadelphia]
reach: local
format: in-person
cost_model: unverified
sectors: [stem]
focus_areas: [science-research]
socials:
  - https://www.instagram.com/phillypages
  - https://www.facebook.com/p/Philadelphia-Area-Girls-Enjoying-Science-PAGES-100067492790571/
offers:
  - type: conference
    claim: Mini-conferences
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pagesprogram.org/fall2026
    note: "Confirmed on official page (https://www.pagesprogram.org/fall2026) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-11-07
      title: "Fall 2026 Mini-Conference"
      url: https://www.pagesprogram.org/fall2026
      city: Villanova
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Philadelphia girls STEM nonprofit search (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.pagesprogram.org/about-us
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://www.pagesprogram.org/fall2026
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://www.pagesprogram.org/about-us
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pagesprogram.org/fall2026
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers:
  - entry_id: com-0185-spk-001
    name: "Dr. Kelly Zaccheo"
    role: speaker
    event_date_as_published: "Fall 2026"
    source_url: https://www.pagesprogram.org/keynote-speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0185-spk-002
    name: "Cori Dorfmeier"
    role: speaker
    event_date_as_published: "Fall 2025"
    source_url: https://www.pagesprogram.org/keynote-speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0185-spk-003
    name: "Dr. Aimee Eggler"
    role: speaker
    event_date_as_published: "Spring 2023"
    source_url: https://www.pagesprogram.org/keynote-speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
---

# PAGES (Philadelphia Area Girls Exploring Science)

## The spill

Filed from `registry/candidates.md` (US (Philadelphia area; Fall 2026 at Villanova University), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [about](https://www.pagesprogram.org/about-us) and [Fall 2026](https://www.pagesprogram.org/fall2026), opened 2026-12-28 morning): mini-conferences twice a year to increase girls' interest in science and mathematics. "PAGES™ is 100% volunteer-based organization." Fall 2026 Mini-Conference, Saturday, November 7, 2026, Villanova University. Girls' program. Scope question: volunteer-run, so tertiary?

Additional notes from backfill:
- Says mini-conferences twice a year. No vocabulary value means twice a year, so frequency is irregular. Volunteer-based organization.

Logo on file: `registry/logos/pages-philadelphia-area-girls-exploring-science.png`.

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
