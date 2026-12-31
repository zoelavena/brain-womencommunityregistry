---
id: com-0076
type: community
name: "Business and Professional Women of Colorado (BPW Colorado)"
url: https://www.bpwcolorado.org/
org_type: chapter
regions: [US-CO]
reach: local
format: hybrid
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/BPWColorado
  - https://www.linkedin.com/company/bpwcolorado/
event_platforms:
  - platform: own-site
    url: https://www.bpwcolorado.org/Events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.bpwcolorado.org/
    note: "Confirmed on official page (https://www.bpwcolorado.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-28
      title: "NFBPWC Environment & Sustainable Development Committee (Zoom)"
      url: https://www.bpwcolorado.org/event-6942412
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.bpwcolorado.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.bpwcolorado.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.bpwcolorado.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.bpwcolorado.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.bpwcolorado.org/Events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.bpwcolorado.org/event-6963771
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
join_url: https://www.bpwcolorado.org/page-1075173
---

# Business and Professional Women of Colorado (BPW Colorado)

## The spill

Filed from `registry/candidates.md` (US (Colorado, statewide; Denver and Boulder local chapters in the directory), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://www.bpwcolorado.org/), opened 2026-12-20 morning): "Business and Professional Women Colorado (BPW Colorado) is a leader for women's rights. We advocate for women's equity and support each other's personal and professional growth through networking opportunities, professional programs, and more." Affiliated with NFBPWC and BPW International; "For over 100 years". Upcoming events listed: NFBPWC committee meeting, 28 Dec 2026 (Zoom); "BPWCO hosts Cyberbullying Lunch and Learn", 29 Jan 2027 (Zoom). The directory's Denver and Boulder chapter pages returned 404. U: membership cost, local chapter pages.

Additional notes from backfill:
- The January 29, 2027 lunch and learn is outside the events window.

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

- From first-touch notes (unverified): membership cost, local chapter pages.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
