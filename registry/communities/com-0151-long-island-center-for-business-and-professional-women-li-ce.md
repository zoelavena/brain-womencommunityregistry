---
id: com-0151
type: community
name: "Long Island Center for Business & Professional Women (LI Center)"
url: https://www.licenter.org/
org_type: nonprofit
regions: [US-NY]
cities: [Melville]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [tech, cross-industry]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/longislandcenter
  - https://www.facebook.com/licenter
event_platforms:
  - platform: own-site
    url: https://www.licenter.org/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.licenter.org/
    note: "Confirmed on official page (https://www.licenter.org/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.licenter.org/, https://www.licenter.org/events, https://www.licenter.org/events/growing-with-intention-leading-your-business-with-confidence-in-the-new-year)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.licenter.org/
    note: "Confirmed on official page (https://www.licenter.org/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-19
      title: "Resilience & the AI Muscle: A Hands-On Workshop for Women Business Owners and Professionals"
      url: https://www.licenter.org/
    - date: 2026-10-29
      title: "Monster Mash Networking Cocktail Party"
      url: https://www.licenter.org/
    - date: 2026-09-16
      title: "What Sales Winners Do Differently Featuring Barbara Fonti"
      url: https://www.licenter.org/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed under Long Island; reached while tracing Long Island women's business searches (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.licenter.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.licenter.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.licenter.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.licenter.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.licenter.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.licenter.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.licenter.org/events/growing-with-intention-leading-your-business-with-confidence-in-the-new-year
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
join_url: https://www.licenter.org/membership
contact_url: https://www.licenter.org/contact
---

# Long Island Center for Business & Professional Women (LI Center)

## The spill

Filed from `registry/candidates.md` (US (Melville, Long Island, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.licenter.org/) and [member benefits](https://www.licenter.org/member-benefits), opened 2026-12-24 morning): "a vibrant community that uplifts, connects, and empowers women across industries"; "50+ Years of Empowerment". Offers "20+ Annual Events" (networking nights, speaker panels, workshops, awards dinners), monthly dinner meetings, free workshops, member contact lists, the Annual Achievers' Awards Gala. Membership: Individual $250, Small Business $600, Corporate $1,100, Large Corporate $1,600, Non-Profit $200, renewing every 12 months. Upcoming: "Growing With Intention: Leading Your Business With Confidence in the New Year", 28 Jan 2027. Past: 19 Nov 2026 AI workshop; 29 Oct 2026 Monster Mash Networking Cocktail Party.

Additional notes from backfill:
- Page says '20+ Annual Events'. January 28, 2027 event is outside the window. A Refund Policy link is present; terms were not on this page. No prices shown.
- Career stages (2026-12-29): Long Island Center for Business & Professional Women (LI Center) says "Resilience & the AI Muscle: A Hands-On Workshop for Women Business Owners and Professionals" (`founder`). Source: https://www.licenter.org/

Logo on file: `registry/logos/long-island-center-for-business-and-professional-women-li-center.png`.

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

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
