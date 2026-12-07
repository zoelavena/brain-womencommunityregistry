---
id: com-0008
type: community
name: Lean In Toronto
aliases: ["Lean In Canada Toronto", "Toronto Network of Lean In Canada"]
url: https://www.leanincanada.com/toronto/
org_type: chapter
regions: [CA-ON]
cities: [Toronto]
reach: local
format: hybrid
cost_model: free
price_notes: "The official Join a Circle and Upcoming Events pages, opened on 2026-12-06, describe Lean In Connect membership as free. Event or Circle fees, if any, were not stated on the pages opened."
who_can_join: women-only
career_stages: []
sectors: [tech]
focus_areas: [tech-leadership]
join_url: https://www.leanincanada.com/join-a-circle/
offers:
  - type: networking-events
    claim: Speaker events, discussion panels, networking and workshops for the Toronto network
    claimed_at: https://www.leanincanada.com/toronto/
    delivered: unchecked
    checked: 2026-12-06
    verified_by: assistant
    note: "The Toronto page describes speaker events and Circle-based connection. The Upcoming Events page listed an in-person Toronto event, 'Beyond the Hustle,' on 2026-12-09, 6:30-8:30pm ET. No event record has been filed yet, so this is not counted as logged activity for status."
  - type: peer-circles
    claim: Circles, small groups for mentorship, advice, skill-building and support, in person or virtual, facilitated through LeanIn.org
    claimed_at: https://www.leanincanada.com/join-a-circle/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Described on the official Join a Circle page. Circles are requested through LeanIn.org / Lean In Connect. Not checkable from outside without an account."
  - type: online-community
    claim: Lean In Connect, a free platform to find a Canadian Circle, join a city network and see events
    claimed_at: https://www.leanincanada.com/join-a-circle/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Described as free on the official pages. The platform itself was not opened."
status: unverified
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep; official pages were opened through a page reader after a bot challenge on direct requests, then filed after Zoe's community-identity decision the same day
sources:
  - url: https://www.leanincanada.com/toronto/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, aliases, url, org_type, regions, cities, reach, format, who_can_join, offers]
    verified_by: assistant
  - url: https://www.leanincanada.com/join-a-circle/
    kind: official-site
    accessed: 2026-12-06
    supports: [format, cost_model, price_notes, who_can_join, join_url, offers]
    verified_by: assistant
  - url: https://www.leanincanada.com/upcoming-events/
    kind: official-site
    accessed: 2026-12-06
    supports: [regions, cities, offers, cost_model, price_notes]
    verified_by: assistant
---

# Lean In Toronto

Not tech-specific; in scope under the community-identity rule (Zoe, 2026-12-06). See [[decisions]].

There is no parent record yet for Lean In Canada, so `parent_id` is left unset. This is the Toronto network of that national community, run by volunteer executives (names from the team list are not recorded here).

## The spill

Lean In Toronto is the Toronto network of Lean In Canada, a community of professional women. The official Toronto page says it offers speaker events and Circle-based connection, and that volunteer executives run the network. I haven't filed a parent record for Lean In Canada, so this one stands on its own for now.

Circles are small peer groups. The Join a Circle page says they run through LeanIn.org, can be in person or virtual, and are for mentorship, advice, skill-building and support. Lean In Connect, the membership platform, is described as free. I didn't see an event or Circle fee on the pages I opened, and I didn't open the Connect platform itself.

The Upcoming Events page, and the Toronto page, listed a next Toronto event: "Beyond the Hustle," 9 December 2026, 6:30–8:30pm ET, in person in Toronto. I haven't filed an event record for it, so the community status stays unverified until that kind of activity is logged.

Direct requests to the site hit a bot check. The three official pages above were opened through a page reader on 2026-12-06.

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
- Not tech-specific. `sectors: [tech]` and `focus_areas: [tech-leadership]` are the closest existing vocabulary values, not a true fit. This is a professional women's network, not a tech community.
- `who_can_join` is `women-only` from "community of professional women" and "Circles are small groups where women come together." The Toronto page also says it wants a world "where people of every gender can pursue their dreams." That reads as a mission line, not a membership rule, but it should be confirmed.
- `org_type` is `chapter`. A Lean In Canada parent record does not exist yet, so `parent_id` is unset.
- `cost_model` is `free` from the Lean In Connect membership wording. Ticket prices for events were not stated.
- Status is `unverified` because no event record has been logged, even though an upcoming Toronto event on 2026-12-09 was listed on the official pages.
- Team names on the Toronto page were excluded, on purpose.
