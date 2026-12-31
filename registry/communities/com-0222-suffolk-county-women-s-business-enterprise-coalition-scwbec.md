---
id: com-0222
type: community
name: "Suffolk County Women's Business Enterprise Coalition (SCWBEC)"
url: https://scwbec.org/
org_type: registered-charity
regions: [US-NY]
cities: ["New York"]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/scwbec
  - https://www.linkedin.com/company/scwbec/
  - https://www.instagram.com/scwbec
  - https://www.youtube.com/@scwbec653
  - https://www.tiktok.com/@scwbec
event_platforms:
  - platform: own-site
    url: https://scwbec.org/event/
offers:
  - type: networking-events
    claim: "Monthly Meeting"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://scwbec.org/
    note: "Confirmed on official page (https://scwbec.org/) on 2026-12-31."
  - type: networking-events
    claim: "Annual Holiday Breakfast"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://scwbec.org/
    note: "Confirmed on official page (https://scwbec.org/) on 2026-12-31."
  - type: newsletter
    claim: "Monthly newsletter"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://scwbec.org/
    note: "Confirmed on official page (https://scwbec.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Westchester and Long Island women's business search; SCWBEC in results beside the LIFE event (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://scwbec.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://scwbec.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://scwbec.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://scwbec.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://scwbec.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://scwbec.org/event/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://scwbec.org/event-category/presentation/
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
join_url: https://scwbec.org/join-scwbec/
---

# Suffolk County Women's Business Enterprise Coalition (SCWBEC)

## The spill

Filed from `registry/candidates.md` (US (Long Island, New York; Suffolk County), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://scwbec.org/), [about](https://scwbec.org/about-us/) as mirrored, [member benefits](https://scwbec.org/member-benefits/) and event pages, opened 2026-12-17 morning): homepage says "SCWBEC is Long Island's premier resource for women-owned businesses — connecting, certifying, and championing 2,000+ members across Suffolk County"; "a non-profit 501(c)(3)". Member benefits: monthly meetings and events, professional development, M/WBE certification connections, a "$2000 Award". Monthly meeting "Expanding Market Access Through NYS MWBE Certification", Thu 14 Jan 2027, Hauppauge, "Register (Free)"; Annual Holiday Breakfast, Thu 10 Dec 2026, Holbrook, early-bird $55. The official [about page](https://scwbec.org/about-us/), opened the same morning: established in 1990; "mission is to empower and connect women business owners across Long Island"; membership for women whose business or residence is on Long Island and who own at least 51% of the business. Founded 1990, mission "to empower and connect women business owners across Long Island". Membership cost not stated on the official pages read (a copy of the site at scwbec-website.vercel.app, not used as a source, says free). Women's business, so primary. U: membership dues.

Additional notes from backfill:
- No prices or dated events shown.
- Career stages (2026-12-29): Suffolk County Women's Business Enterprise Coalition (SCWBEC) says "SCWBEC is Long Island’s premier resource for women-owned businesses — connecting, certifying, and championing 2,000+ members across Suffolk County." (`founder`). Source: https://scwbec.org/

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

- From first-touch notes (unverified): membership dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
