---
id: com-0003
type: community
name: Monday Girl
aliases: []
url: https://joinmondaygirl.com/
org_type: for-profit
regions: [CA-ON, CA-BC, CA-AB, US]
cities: [Toronto, Vancouver, Calgary, "New York City", "San Francisco", Chicago]
reach: international
format: hybrid
cost_model: membership
price: 21
currency: USD
price_period: month
price_notes: "Official homepage, opened by hand on 2026-12-06: USD $21/month, billed annually. A $250 USD coaching plan, billed annually, and a $50 one-time initiation fee were also listed. Membership is by application."
who_can_join: women-only
sectors: [tech]
focus_areas: [tech-leadership]
join_url: https://joinmondaygirl.com/
offers:
  - type: networking-events
    claim: Exclusive meetups throughout the year for members in flagship cities, including Toronto, Vancouver, Calgary, New York City, San Francisco and Chicago
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage, opened by hand. No public event listing was checked, and membership is by application, so upcoming meetups could not be confirmed from outside."
  - type: online-community
    claim: A digital community and group chat for members
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage. The community is behind membership, so it could not be checked from outside."
  - type: career-coaching
    claim: Personalized career coaching, including 1:1 executive coaching on a $250 USD annual credits plan
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage as part of the $250 USD annual plan. Not checkable from outside."
  - type: mentorship
    claim: Office hours with mentors
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage. Not checkable from outside."
  - type: workshops
    claim: Virtual workshops and Q&A sessions
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage. Not checkable from outside."
  - type: resource-library
    claim: Digital downloads, templates, and 80+ hours of video content
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage. Not checkable from outside."
  - type: perks-discounts
    claim: Member discount on summit tickets
    claimed_at: https://joinmondaygirl.com/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official homepage. No public summit page was opened."
status: unverified
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep. Official homepage and terms were opened by hand the same day.
sources:
  - url: https://joinmondaygirl.com/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, url, regions, cities, reach, format, cost_model, price, currency, price_period, price_notes, who_can_join, join_url, status, offers]
    verified_by: assistant
  - url: https://joinmondaygirl.com/terms
    kind: official-site
    accessed: 2026-12-06
    supports: [name, org_type, who_can_join]
    verified_by: assistant
---

# Monday Girl

A paid private members club for professional women, with digital programs and in-person meetups in cities including Toronto, Vancouver and Calgary. Zoe decided on 2026-12-06 that tech-adjacent communities like this are in scope; see [[decisions]].

**Terms.** Monday Girl's [terms of service](https://joinmondaygirl.com/terms) (last updated August 2024) ban automated access: they say you may not use any robot, spider, scraper, or other automated means to access or use the services without prior written consent. This record is based only on the official homepage and those terms, each opened by hand, one at a time, on 2026-12-06. Do not script or bulk-fetch this site.

## The spill

Okay, so Monday Girl is a private members club for professional women, not a tech-only room. They call themselves "the first private members club focused on supporting and connecting next-generation leaders." Zoe's call is that this still counts, because women in tech also find community in broader professional networks.

It's a company (Monday Girl Ltd., from their terms), and joining is paid and by application. The public homepage, opened by hand on 2026-12-06, listed USD $21 a month, billed annually, plus a $50 one-time initiation fee, and a $250 USD a year coaching plan. I couldn't see a free tier.

What they say you get: invites to exclusive meetups in flagship cities, including Toronto, Vancouver, Calgary, New York City, San Francisco and Chicago; a digital community and group chat; virtual workshops; mentor office hours; coaching; and a resource library with templates and a large video archive. There's also a member discount on summit tickets. All of that sits behind membership, so I couldn't check any of it from the outside, and I didn't open a public events page.

I filed the status as unverified. The official site was live and openly taking membership applications, with current prices and present-tense meetup invites, but I didn't see a dated event from the last six months, and the validator wants that kind of activity before calling a community active.

One more thing: their terms ban bots and scrapers. Anyone updating this record should only read a page or two the way a person would, never with a script.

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
- `sectors: [tech]` and `focus_areas: [tech-leadership]` are the closest existing vocabulary values, not a perfect fit. Monday Girl is for professional women in general, not a tech or STEM community. Zoe's 2026-12-06 decision brings it in scope; a tech-adjacent or general-professional sector value would be more accurate.
- `who_can_join` is filed as `women-only` from the terms' wording, "a private network for professional women." The pages opened did not say whether trans, non-binary or gender-diverse people, or allies, can join.
- `org_type` is `for-profit` because the terms name Monday Girl Ltd. Whether it is instead a social enterprise was not stated.
- Year founded, a public events calendar, and whether the $21/month plan includes coaching were not on the two pages opened.
- Status is `unverified` because no dated event from the last six months was checked. A live membership offer was on the homepage on 2026-12-06; Zoe can move this to `active` if that is enough, or after a dated event is confirmed by hand.
