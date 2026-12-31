---
id: com-0189
type: community
name: "Polka Dot Powerhouse — Lancaster chapter"
url: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
org_type: chapter
regions: [US-PA]
cities: ["Mt. Joy", "PA: Lancaster and Mt. Joy"]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "General Membership"
    kind: dues-tier
    amount: 309
    currency: USD
    period: year
    includes: "Parent membership; first year; renew early for $209 USD"
    basis: claimed
  - name: "The Diamond Collective"
    kind: dues-tier
    amount: 910
    currency: USD
    period: year
    includes: "Parent membership; first year, then renew at $810 USD; includes local or worldwide chapter membership"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "Membership is personal, non-refundable and non-transferable. One-year subscriptions do not auto-renew; members must renew annually."
  free_trial: not-stated
  expensable: not-stated
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/LancasterPADots
event_platforms:
  - platform: own-site
    url: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
offers:
  - type: networking-events
    claim: "Monthly Connection Meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
    note: "Confirmed on official page (https://www.polkadotpowerhouse.com/chapters/lancaster-pa) on 2026-12-31."
  - type: networking-events
    claim: "Breakfast and dinner meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
    note: "Confirmed on official page (https://www.polkadotpowerhouse.com/chapters/lancaster-pa) on 2026-12-31."
next_event:
  date: 2027-01-05
  city: "Mt. Joy"
  url: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
  title: "Lancaster Chapter, In-Person Breakfast Meeting, January 5, 2027 8:30 am"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lancaster women’s networking event search; the chapter’s January 2027 monthly meetings seen on Meetup (not opened) (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://www.polkadotpowerhouse.com/chapters/lancaster-pa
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

# Polka Dot Powerhouse — Lancaster chapter

## The spill

Filed from `registry/candidates.md` (US (Lancaster County, PA: Lancaster and Mt. Joy), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [Lancaster chapter page](https://www.polkadotpowerhouse.com/chapters/lancaster-pa), [membership page](https://www.polkadotpowerhouse.com/join-the-sisterhood/become-a-member) and [renewal page](https://www.polkadotpowerhouse.com/join-the-sisterhood/help/help-articles/membership-renewal/membership-renewal-information), opened 2026-12-30 morning): Lancaster Chapter of Polka Dot Powerhouse, launched August 2017; likely chapter of Polka Dot Powerhouse. Monthly networking connections over breakfast, lunch and dinner for entrepreneurs, employees, people working from home and others; no industry restrictions. One visit without membership is allowed. Parent membership: General $309 USD first year, Diamond Collective $910 USD first year; non-refundable. U: local meal costs on the official page. Sister row: Polka Dot Powerhouse — San Mateo chapter. Primary candidate (proposed).

Additional notes from backfill:
- Polka Dot Powerhouse welcomes women who are entrepreneurs, working for another business, working from home or seeking connections. The parent membership applies to the chapter; membership goes through the parent site. Breakfast and dinner meetings are limited to 15 women. The chapter publishes its own Facebook page; parent accounts were left out.
- The 5 Jan 2027 meeting link on the chapter page has a URL slug containing january-25, so next_event links to the chapter page instead.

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

- From first-touch notes (unverified): local meal costs on the official page.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
