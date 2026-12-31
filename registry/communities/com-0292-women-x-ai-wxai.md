---
id: com-0292
type: community
name: "WOMEN x AI (WxAI)"
url: https://www.womenxai.com/
regions: [US-CA]
reach: international
format: hybrid
cost_model: free
price_tiers:
  - name: "Free membership"
    kind: dues-tier
    amount: 0
    period: year
    includes: "'Free membership for women shaping the future of AI'; period not stated"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://open.spotify.com/show/6z5zCQ3sfzRo8W1902Znhk
  - https://www.linkedin.com/company/women-x-ai/
  - https://www.instagram.com/women_x_ai
  - https://www.youtube.com/@WOMENxAI
  - https://www.pinterest.com/womenxai
  - https://x.com/Women_X_AI
event_platforms:
  - platform: own-site
    url: https://www.womenxai.com/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenxai.com/events
    note: "Confirmed on official page (https://www.womenxai.com/events) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women in AI and data search; a WxAI evening co-hosted with Women in Big Data, Thu 12 Nov 2026, 5:30–8:30pm, Silicon Valley AI Hub, Menlo Park + virtual (events page seen in search, not opened) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenxai.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenxai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womenxai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.womenxai.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenxai.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenxai.com/membership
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
join_url: https://www.womenxai.com/membership
---

# WOMEN x AI (WxAI)

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area; online, global), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womenxai.com/), opened 2026-12-11 morning): "Free membership for women shaping the future of AI", in three levels (Changemakers, Disruptors, Titans); AI learning, events, speaking opportunities and a podcast; in-person events in the Bay Area and virtual events worldwide. The page shows "1,500+ Global WxAI Members" and also "500+ Global WxAI Members" (conflicting on the same page), "3,000+ Event Attendees" and "32 Events Hosted". Co-founders named: Reut Lazo and Jenny Kay Pollock. robots.txt fetch got a 403.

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

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
