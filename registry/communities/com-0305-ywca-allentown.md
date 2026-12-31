---
id: com-0305
type: community
name: "YWCA Allentown"
url: https://www.ywcaallentown.org/
org_type: registered-charity
regions: [US-PA]
cities: [Allentown]
reach: local
format: hybrid
cost_model: free
price_tiers:
  - name: WE360
    kind: program-fee
    amount: 0
    period: per-event
    includes: "10-week virtual program; currency not stated"
    basis: claimed
who_can_join: women-focused-open-to-all
career_stages: [founder]
audience_focus: [women-of-colour]
sectors: [tech]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
socials:
  - https://www.facebook.com/YWCAAllentown
  - https://www.instagram.com/ywca_allentown
  - https://www.linkedin.com/company/ywca-allentown
event_platforms:
  - platform: own-site
    url: https://www.ywcaallentown.org/events
offers:
  - type: networking-events
    claim: WE360
    delivered: verified
    schedule:
      frequency: weekly
    program_structure:
      intake: "Winter 2027 class 2027-01-12 to 2027-03-19; applications until December 15"
      pairing: application-based
      meeting_frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ywcaallentown.org/events
    note: "Confirmed on official page (https://www.ywcaallentown.org/events) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2027-01-12
      title: "WE360 Winter 2027 Class"
      url: https://www.ywcaallentown.org/we360
next_event:
  date: 2027-01-12
  url: https://www.ywcaallentown.org/we360
  title: "WE360 Winter 2027 Class"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Allentown girls coding and women technology event search led to its Computer Basics course; WE360 program dates traced through a [listing of the WE360 Business Essentials Program](https://www.thecliftontimes.com/events/yw-we360-business-essentials-program/) (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ywcaallentown.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.ywcaallentown.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ywcaallentown.org/what-we-do
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0305-coh-001
    name: WE360
    kind: program
    starts_date: 2027-01-12
    dates_note: "Winter 2027 class 2027-01-12 to 2027-03-19; applications until December 15"
    cycle_status: unknown
    source_url: https://www.ywcaallentown.org/we360
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
---

# YWCA Allentown

## The spill

Filed from `registry/candidates.md` (US (Allentown, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.ywcaallentown.org/), [page 2](https://www.ywcaallentown.org/we360), [page 3](https://www.ywcaallentown.org/events), [page 4](https://www.ywcaallentown.org/terms-conditions), opened 2026-12-31 morning): a 501(c)(3) local organization working to empower women, especially women and girls of colour; a local YWCA. WE360 is a free 10-week virtual entrepreneurship program, described as a national YWCA program, open to all aspiring entrepreneurs and designed especially for women, particularly women of colour. Winter 2027 class runs 12 Jan to 19 Mar 2027; applications were accepted until 15 Dec. Other programs: New Choices career program, YW Tech Lab (Google Professional Certification in 3 months), Computer Basics and clothing for job seekers. U: cost of programs other than WE360. Local YWCA association; primary candidate (proposed).

Additional notes from backfill:
- Other programs and their details were seen only as summaries on the homepage, except WE360.
- Access describes WE360, which accepts applicants.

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

- From first-touch notes (unverified): cost of programs other than WE360.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
