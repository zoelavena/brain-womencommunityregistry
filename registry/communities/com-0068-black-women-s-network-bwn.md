---
id: com-0068
type: community
name: "Black Women's Network (BWN)"
url: https://blackwomensnetwork.net/
regions: [US-CA]
cities: [Inglewood, "Los Angeles"]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Monthly meetup ticket (December 12, 2026 holiday brunch)"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Brunch, entertainment, shopping, raffle; currency not stated"
    basis: claimed
career_stages: [founder]
audience_focus: [black-women]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/blackwomensnetwork
  - https://www.facebook.com/blackwomensnetwork
  - https://www.youtube.com/@blackwomensnetwork4477
event_platforms:
  - platform: own-site
    url: https://blackwomensnetwork.net/calendar
offers:
  - type: networking-events
    claim: "Monthly meet-up (second Saturday)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://blackwomensnetwork.net/
    note: "Confirmed on official page (https://blackwomensnetwork.net/) on 2026-12-31."
  - type: conference
    claim: "Annual Networking Forum (4th Saturday in October)"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://blackwomensnetwork.net/
    note: "Confirmed on official page (https://blackwomensnetwork.net/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-12
      title: "BWN's Sparkle Sis Holiday Brunch & Bazaar (monthly meetup)"
      url: https://blackwomensnetwork.net/
      city: Inglewood
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles Black women in tech search (homepage in results) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://blackwomensnetwork.net/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/calendar
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackwomensnetwork.net/join-bwn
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
join_url: https://blackwomensnetwork.net/join-bwn
contact_url: https://blackwomensnetwork.net/contact-us
---

# Black Women's Network (BWN)

## The spill

Filed from `registry/candidates.md` (US (Los Angeles; Inglewood events), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://blackwomensnetwork.net/), [about](https://blackwomensnetwork.net/about) and [join](https://blackwomensnetwork.net/join-bwn) pages, opened 2026-12-16 morning): "Since 1979, Black Women's Network has been a beacon in the greater Los Angeles metropolitan business community that unites and welcomes urban professionals by offering inspiring networking, volunteering and mentoring opportunities to support black female business, career and professional development". Offers listed: entrepreneur networking events, career strategizing seminars, role models and mentor support, a monthly newsletter and a Member Resource Directory. Monthly meet-ups are on the "Second Saturday"; the next listed was BWN's Sparkle Sis Holiday Brunch & Bazaar, Sat 12 Dec 2026, 10am–1pm, Lavender Blue Restaurant, Inglewood, $45. The annual Networking Forum is on the "4th Saturday In OCTOBER". Membership: "regular renewal $65 and Special Membership Rate $55 with discount code". "BWN is governed by a dedicated Board of Directors". Women's business, primary. U: legal form.

Additional notes from backfill:
- Career stages (2026-12-29): Black Women's Network (BWN) says "Black Women's Network Connects Entrepreneurs" (`founder`). Source: https://blackwomensnetwork.net/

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

- From first-touch notes (unverified): legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
