---
id: com-0043
type: community
name: WomenHack
url: https://womenhack.com/
regions: [CA]
cities: ["Calgary has hosted", Toronto, Ottawa, Montreal, "Vancouver listed"]
format: hybrid
cost_model: free
price_tiers:
  - name: "Candidate profile and event attendance"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Candidates attend free by invitation"
    basis: claimed
career_stages: [early-career]
top_career_stage: early-career
sectors: [tech]
focus_areas: [general-tech]
access:
  join_route: invite-only
  selective: not-stated
socials:
  - https://www.facebook.com/womenhack
  - https://www.instagram.com/womenhack
  - https://www.twitter.com/womenhack
  - https://www.linkedin.com/company/womenhack/
event_platforms:
  - platform: own-site
    url: https://womenhack.com/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenhack.com/
    note: "Confirmed on official page (https://womenhack.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: WomenHack Calgary listing seen in search results (found 2026-12-07; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womenhack.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womenhack.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://womenhack.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://womenhack.com/girls-in-tech/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://womenhack.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenhack.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenhack.com/private-hiring-events/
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
who_can_join: women-and-gender-diverse
join_url: https://womenhack.com/my-events/?hx_join=2004492840044
contact_url: https://womenhack.com/contact/
---

# WomenHack

## The spill

Filed from `registry/candidates.md` (CA (Calgary has hosted events; Toronto, Ottawa, Montreal, Vancouver listed), found 2026-12-07) during the December 2026 candidate clean-up.

V (official [About](https://womenhack.com/about/), [Canada guide](https://womenhack.com/women-in-tech/canada/) and [Calgary guide](https://womenhack.com/women-in-tech/calgary/), opened 2026-12-07 night): founded in 2016 in Silicon Valley, "to promote access and transparency into workplaces through our signature events, virtual community, and connect platform". It runs "invite-only hiring events in 220+ cities worldwide — free for candidates, built for companies"; claims "40,000+" women in its community and "23 women in tech hiring events in Calgary since 2019" (its own numbers). Its Calgary page says "There is no WomenHack event scheduled in Calgary right now"; its Canada page lists the next Canadian events in Montreal, Ottawa, Toronto and Vancouver on 26 Jan 2027. A Calgary event dated 22 Dec 2026 appeared in a search result from Eventbrite, but that page returned HTTP 404 and WomenHack's own page lists none, so it is not counted. U: how to join the community, any cost for members. **Scope question:** a company whose product is hiring events plus a community.

Additional notes from backfill:
- Employer seats "from $495" are employer prices, not candidate prices. Listed events (Feb 16, Feb 23) show no year.
- Career stages (2026-12-29): WomenHack says "The WomenHack speed interview format is particularly well-suited for early-career women transitioning from education to the workforce" (`early-career`). Source: https://womenhack.com/girls-in-tech/

Logo on file: `registry/logos/womenhack.svg`.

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

- From first-touch notes (unverified): how to join the community, any cost for members.
