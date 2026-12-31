---
id: com-0285
type: community
name: "Women of Lancaster"
url: https://www.womenoflancaster.com/
regions: [US-PA]
cities: [Holtwood, Lancaster]
reach: local
format: in-person
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Founding Membership"
    kind: dues-tier
    amount: 70
    period: one-time
    includes: "Sale price; original $100; first nine-month term, first 3 months free; new memberships closed until May 2027; currency not stated"
    basis: claimed
  - name: "Fries & Socialize | New Year 2027"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "14 Jan 2027; currency not stated"
    basis: claimed
  - name: "Fries & Socialize | New Year 2027 — members"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "14 Jan 2027; currency not stated"
    basis: claimed
  - name: "New Year Scream Club"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Galentine's Day Speed Friending"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Glamour Shots"
    kind: add-on
    amount: 20
    period: per-event
    includes: "Galentine's Day Speed Friending; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "Paid events: no refunds; transfers may be possible. No cancellation steps or notice window found for membership."
  free_trial: not-stated
  expensable: not-stated
access:
  capacity: 50
  asks_for: "Membership: a short form confirming alignment with the community’s values"
socials:
  - http://www.instagram.com/womenlancasterpa
  - http://tiktok.com/womenoflancaster
event_platforms:
  - platform: own-site
    url: https://www.womenoflancaster.com/
offers:
  - type: networking-events
    claim: "Members-only mingle"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenoflancaster.com/
    note: "Confirmed on official page (https://www.womenoflancaster.com/) on 2026-12-31."
  - type: networking-events
    claim: "Public social events"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenoflancaster.com/
    note: "Confirmed on official page (https://www.womenoflancaster.com/) on 2026-12-31."
next_event:
  date: 2027-01-03
  city: Holtwood
  url: https://www.womenoflancaster.com/services-store/p/jan-3rd-womens-winter-hike
  title: "January Women's Winter Hike"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lancaster women in tech and women’s networking event searches (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenoflancaster.com/
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenoflancaster.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenoflancaster.com/workwithus
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenoflancaster.com/home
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
---

# Women of Lancaster

## The spill

Filed from `registry/candidates.md` (US (Lancaster, PA), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womenoflancaster.com/) and [membership page](https://www.womenoflancaster.com/members), opened 2026-12-30 morning): a social club and community for women 21 and over, including trans women and femme-aligned nonbinary people. Runs friend-making events, hikes, a book club and group trips. Some public events are ticketed; the January winter hike and book club are free. Founding Membership $70 (sale; original $100) for a first nine-month term, capped at 50 women; the banner says new memberships are closed until May 2027. Borderline: social and friendship-focused. Primary candidate (proposed), for Zoe to confirm.

Additional notes from backfill:
- The homepage advertises a first-three-months-free membership, while its banner says new memberships are closed until May 2027. Some evening events are paid and described as no networking. A Discord invite is also published; it is a community chat link and was not recorded as a social account.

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
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
