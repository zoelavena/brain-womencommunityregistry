---
id: com-0018
type: community
name: "Women in Business Medicine Hat"
url: https://wibmedicinehat.com/
org_type: nonprofit
regions: [CA-AB]
cities: ["Medicine Hat"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/wibmedicinehat
  - https://www.facebook.com/WIBMedicineHat
  - https://www.linkedin.com/company/wibmedicinehat/
event_platforms:
  - platform: own-site
    url: https://wibmedicinehat.com/events
offers:
  - type: networking-events
    claim: "Networking lunches"
    delivered: verified
    schedule:
      frequency: irregular
      session_length: "1 hour"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wibmedicinehat.com/
    note: "Confirmed on official page (https://wibmedicinehat.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-20
      title: "Networking lunch at Hometown Culinary Inc. (12–1 PM)"
      url: https://wibmedicinehat.com/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: search for Medicine Hat women-in-business events (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wibmedicinehat.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://wibmedicinehat.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://wibmedicinehat.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://wibmedicinehat.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wibmedicinehat.com/empowerment-day
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers:
  - entry_id: com-0018-spk-001
    name: "Julia Lacey"
    event_date: 2026-11-20
    event_title: "empowerment SERIES"
    source_url: https://wibmedicinehat.com/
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

# Women in Business Medicine Hat

## The spill

Filed from `registry/candidates.md` (CA-AB (Medicine Hat), found 2026-12-08) during the December 2026 candidate clean-up.

V (official homepage, opened 2026-12-08 morning): "Our non-profit society provides networking opportunities to female business professionals in the Medicine Hat region." Names Wine & Cheese ("Thank you to everyone who joined us on March 20"), an Inspire Award Luncheon, and an empowerment series; both event blocks say "NEXT EVENT: STAY TUNED!" No year on the March 20 date. Not tech-specific. **Scope question:** same as SAWIB. **Shortlisted primary (Zoe, 2026-12-08):** women's business communities outside tech count as in scope. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- Also references a March 20 event without year stated; November 20, 2026 (12–1 PM) is explicitly dated.

Logo on file: `registry/logos/women-in-business-medicine-hat.png`.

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
