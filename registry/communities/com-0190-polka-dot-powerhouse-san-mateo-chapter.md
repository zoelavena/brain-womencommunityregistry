---
id: com-0190
type: community
name: "Polka Dot Powerhouse — San Mateo chapter"
url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
org_type: chapter
regions: [US-CA]
cities: ["CA: Belmont and Half Moon Bay"]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
cost_terms:
  refund_note: "Celebration 2027 tickets: cancel using the Ticket Cancellation Form. Refunds are 100% at 240–100 days before the event, 50% at 99–50 days, and none under 50 days; a $50 cancellation fee applies."
event_platforms:
  - platform: own-site
    url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
  - platform: own-site
    url: https://www.polkadotpowerhouse.com/events/celebration-2027/celebration-2027-faq
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
    note: "Confirmed on official page (https://www.polkadotpowerhouse.com/chapters/san-mateo-ca) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: San Mateo County women entrepreneurs networking event search (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/events/celebration-2027/celebration-2027-faq
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, cost_terms]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/events/celebration-2027/celebration-2027-faq
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/join-the-sisterhood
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
join_url: https://www.polkadotpowerhouse.com/join-the-sisterhood
---

# Polka Dot Powerhouse — San Mateo chapter

## The spill

Filed from `registry/candidates.md` (US (San Mateo County, CA: Belmont and Half Moon Bay), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [San Mateo chapter page](https://www.polkadotpowerhouse.com/chapters/san-mateo-ca) and [Join the Sisterhood](https://www.polkadotpowerhouse.com/join-the-sisterhood), opened 2026-12-22 morning): "Welcome to Polka Dot Powerhouse San Mateo — your new home for business, friendship, and fierce support!"; "Launched In: May 2015". In-person lunch and connect meetings in Belmont and Half Moon Bay with speakers: 12 and 14 Jan, 2 and 11 Feb, 2 and 11 Mar, and 8 Apr 2027. General membership "$309 USD" for the first year, "Renew early for $209 USD"; members can attend any chapter meeting worldwide. Polka Dot Powerhouse LLC, Eau Claire, WI. U: guest fees. Borderline: paid membership network run by a company, like earlier paid membership questions.

Additional notes from backfill:
- Listed chapter events are in January through March 2027, outside the events window.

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

- From first-touch notes (unverified): guest fees.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
