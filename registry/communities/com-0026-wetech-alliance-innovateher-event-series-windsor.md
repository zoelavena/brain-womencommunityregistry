---
id: com-0026
type: community
name: "WEtech Alliance — InnovateHER event series, Windsor"
url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
regions: [CA-ON]
cities: [Windsor, Windsor-Essex]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "InnovateHER: Art & AI Event ticket"
    kind: event-ticket
    amount: 31.59
    currency: CAD
    period: per-event
    basis: observed
career_stages: [founder]
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.facebook.com/WEtechAlliance
  - https://www.instagram.com/wetechalliance
  - https://www.twitter.com/WETECHALLIANCE
  - https://www.youtube.com/user/WetechAlliance
event_platforms:
  - platform: own-site
    url: https://www.wetech-alliance.com/events/
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/wetech-alliance-8544424203
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    note: "Confirmed on official page (https://www.wetech-alliance.com/event/innovateher-art-ai-event/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-01
      title: "InnovateHER: Art & AI Event (October 2026; exact day not stated on page)"
      url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
      city: Windsor
next_event:
  date: 2027-01-07
  url: https://www.wetech-alliance.com/event/we-spark-after-dark-networking-4/
  title: "WE-SPARK After Dark Networking"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: InnovateHER: Art & AI Event (WEtech Alliance event page) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wetech-alliance.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.ca/o/wetech-alliance-8544424203
    kind: event-listing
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
contact_url: https://www.wetech-alliance.com/contact/
newsletter_url: https://www.wetech-alliance.com/techitout/
---

# WEtech Alliance — InnovateHER event series, Windsor

## The spill

Filed from `registry/candidates.md` (CA-ON (Windsor-Essex), found 2026-12-08) during the December 2026 candidate clean-up.

V (official event page, opened 2026-12-08 afternoon): WEtech Alliance event for women and women-identifying entrepreneurs, Nov 20 (2026 per Invest WindsorEssex listing in search), 1:00–4:00 pm, Art Gallery of Windsor, cost $31.59; keynote by Camp Tech's Avery Swartz on AI boundaries, a fireside chat with WEtech CEO Yvonne Pilon, networking. "powered by Workforce WindsorEssex, in partnership with Communitech." U: whether InnovateHER is an ongoing program or one event; no InnovateHER program page opened. **Scope question:** an innovation hub's women's event, not a community of its own unless Zoe says the hub program counts.

Additional notes from backfill:
- Career stages (2026-12-29): WEtech Alliance — InnovateHER event series, Windsor says "connect with a community of growth minded women and women-identifying entrepreneurs over small bites and refreshments" (`founder`). Source: https://www.wetech-alliance.com/event/innovateher-art-ai-event/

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

- From first-touch notes (unverified): whether InnovateHER is an ongoing program or one event; no InnovateHER program page opened.
