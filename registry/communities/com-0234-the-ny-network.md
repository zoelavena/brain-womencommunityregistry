---
id: com-0234
type: community
name: "The NY Network"
url: https://thenynetwork.com/
regions: [US-NY]
cities: ["New York", "New York City"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/theNYnetwork
event_platforms:
  - platform: own-site
    url: https://thenynetwork.com/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thenynetwork.com/
    note: "Confirmed on official page (https://thenynetwork.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-13
  city: "New York"
  url: https://thenynetwork.com/event/champagne-breakfast-2027/
  title: "Champagne Breakfast"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened); remaining NYC name from 2026-12-21 (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://thenynetwork.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://thenynetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://thenynetwork.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://thenynetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://thenynetwork.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://thenynetwork.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thenynetwork.com/events/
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
join_url: https://thenynetwork.com/become-a-member/
contact_url: https://thenynetwork.com/contact/
newsletter_url: https://eblast.22graphics.com/h/r/E98D6DC531E522272540EF23F30FEDED/68F673646B14B2D4/popup.js
---

# The NY Network

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [homepage](https://thenynetwork.com/), [Become a Member](https://thenynetwork.com/become-a-member/) and [events](https://thenynetwork.com/events/), opened 2026-12-22 morning): "Established in 2007, theNYnetwork is the premier business network for women in New York", with an "exclusive membership program". "We hold bi-weekly meetings on Wednesdays from 8 AM to 9:30 AM via Zoom"; live events through the year; referrals. "Annual dues of $550 per person". Events listed include Visitors Day, a Lakeside Summer Gathering and the annual Holiday Celebration Networking Event with Elite Manhattan Network on Wednesday, December 2, 2026. Member testimonials describe a "round table business group". U: how members join (sign-up form, then contact). Borderline: referral-style round table, like WENG.

Additional notes from backfill:
- A testimonial says meetings are twice a month; testimonials are not used, so no schedule is recorded. No prices or dated events shown.
- Career stages (2026-12-29): The NY Network says "Our mission is to empower female business leaders and entrepreneurs through our exclusive membership program." (`founder`). Source: https://thenynetwork.com/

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

- From first-touch notes (unverified): how members join (sign-up form, then contact).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
