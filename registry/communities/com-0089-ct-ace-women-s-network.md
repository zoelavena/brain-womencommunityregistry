---
id: com-0089
type: community
name: "CT ACE Women's Network"
url: https://www.ctacewomensnetwork.org/
regions: [US-CT]
cities: [Connecticut]
reach: provincial-state
format: in-person
cost_model: membership
price_tiers:
  - name: "Individual Membership"
    kind: dues-tier
    amount: 50
    period: year
    includes: "'$50.00 Every year'; currency not stated"
    basis: claimed
  - name: "Graduate Student Discount"
    kind: dues-tier
    amount: 30
    period: year
    includes: "'Currently Enrolled Graduate Student Discount $30 per year'"
    basis: claimed
  - name: "Life-time Membership"
    kind: dues-tier
    amount: 250
    period: one-time
    includes: "'$250.00 One time'"
    basis: claimed
  - name: "Institutional Membership (GOLD Level Sponsorship)"
    kind: dues-tier
    amount: 1000
    period: year
    includes: "'$1,000.00 Every year'"
    basis: claimed
socials:
  - https://www.facebook.com/ACEWomensNetworkCT
  - https://www.linkedin.com/company/ace-women-s-network-connecticut/
  - https://www.instagram.com/ctacewomens
event_platforms:
  - platform: own-site
    url: https://www.ctacewomensnetwork.org/events
offers:
  - type: conference
    claim: "Annual Conference"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ctacewomensnetwork.org/
    note: "Confirmed on official page (https://www.ctacewomensnetwork.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ctacewomensnetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.ctacewomensnetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ctacewomensnetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.ctacewomensnetwork.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ctacewomensnetwork.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ctacewomensnetwork.org/events/z39h1e41zgfhpbuli8ocrg866z4lx7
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
who_can_join: women-focused-open-to-all
focus_areas: [general-tech]
join_url: https://www.ctacewomensnetwork.org/become-a-member
contact_url: https://www.ctacewomensnetwork.org/contact
---

# CT ACE Women's Network

## The spill

Filed from `registry/candidates.md` (US (Connecticut, statewide), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://www.ctacewomensnetwork.org/) and [become a member](https://www.ctacewomensnetwork.org/become-a-member), opened 2026-12-27 morning): "a network of Women-identified administrators, faculty & professionals in higher education". Annual Conference 2027, March 18, 2027. Individual membership $50/year; graduate student discount $30/year; life-time membership $250; institutional membership $1,000/year. Likely state network of the ACE Women's Network, like NYS ACE Women's Network.

Additional notes from backfill:
- Annual Conference 2027 is March 18, 2027, upcoming. Higher education audience.

Logo on file: `registry/logos/ct-ace-womens-network.png`.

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
