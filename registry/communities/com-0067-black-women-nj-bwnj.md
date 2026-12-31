---
id: com-0067
type: community
name: "Black Women NJ (BWNJ)"
url: https://www.blackwomennj.com/business-hub
regions: [US-NJ]
cities: [North, "Central and South NJ chapters"]
reach: provincial-state
format: hybrid
cost_model: free
price_tiers:
  - name: "New Era Sisterhood"
    kind: dues-tier
    amount: 0
    includes: "'A free membership for Black women across New Jersey'"
    basis: claimed
career_stages: [founder]
audience_focus: [black-women]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/blackwomennj
  - https://www.linkedin.com/company/black-women-new-jersey/
event_platforms:
  - platform: own-site
    url: https://www.blackwomennj.com/upcoming-events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.blackwomennj.com/business-hub
    note: "Confirmed on official page (https://www.blackwomennj.com/business-hub) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed as Black Women NJ Business Hub and as Central, North and South NJ chapters (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.blackwomennj.com/business-hub
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.blackwomennj.com/business-hub
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.blackwomennj.com/business-hub
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.blackwomennj.com/business-hub
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.blackwomennj.com/business-hub
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackwomennj.com/upcoming-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.blackwomennj.com/event-ticket-transfer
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
join_url: https://www.blackwomennj.com/become-a-member
---

# Black Women NJ (BWNJ)

## The spill

Filed from `registry/candidates.md` (US (New Jersey, statewide; North, Central and South NJ chapters), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [Business Hub](https://www.blackwomennj.com/business-hub), [membership plans](https://www.blackwomennj.com/pricing-plans/membership), [upcoming events](https://www.blackwomennj.com/upcoming-events) and [chapters](https://www.blackwomennj.com/chapters), opened 2026-12-27 morning): "a network of over 20,000 women connected through multiple chapters across the state of New Jersey (North NJ, South NJ, and Central NJ)". Business Hub: business directory, Vendor's Network, networking events "designed to connect and empower Black women entrepreneurs and professionals". Membership: "New Era Sisterhood", "A free membership for Black women across New Jersey" (free plan). Upcoming events lists only "Jamaica 2027 Info Session Expected Month April" (virtual). The chapters page seeks Chapter Leaders, County and City Representatives and says inquiries go on a waiting list. The directory's three regional chapter rows point to the same Business Hub page, so one row. U: dated chapter events.

Additional notes from backfill:
- Upcoming events lists only "Jamaica 2027 Info Session Expected Month April", with no full date. Chapters page says chapter leader inquiries go on a waiting list.
- Career stages (2026-12-29): Black Women NJ (BWNJ) says "connect and empower Black women entrepreneurs and professionals and explore business resources tailored to support your growth and success." (`founder`). Source: https://www.blackwomennj.com/business-hub

Logo on file: `registry/logos/black-women-nj-bwnj.png`.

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

- From first-touch notes (unverified): dated chapter events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
