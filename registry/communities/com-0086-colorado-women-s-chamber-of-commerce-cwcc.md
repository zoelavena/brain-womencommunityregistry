---
id: com-0086
type: community
name: "Colorado Women's Chamber of Commerce (CWCC)"
url: https://cwcc.org/
regions: [US-CO]
cities: [Denver]
reach: local
format: in-person
cost_model: unverified
career_stages: [senior, founder]
top_career_stage: senior
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/ColoradoWomensChamber
  - https://www.twitter.com/cowomenschamber
  - "https://www.linkedin.com/company/colorado-women's-chamber-of-commerce/"
  - https://www.youtube.com/user/CWCC1624
event_platforms:
  - platform: own-site
    url: https://cwcc.org/events-programs/
  - platform: own-site
    url: https://members.cwcc.org/events
offers:
  - type: peer-circles
    claim: "Monthly peer groups"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://cwcc.org/
    note: "Confirmed on official page (https://cwcc.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Colorado women founders search; Women CEOs Coffee & Networking, CWCC x Mingle Denver, Mon 25 Jan 2027, 8:30–10am, Ambler, 1801 Wewatta St, \"Free to attend\", 21+ ([Eventbrite event page](https://www.eventbrite.com/e/women-ceos-coffee-networking-cwcc-x-mingle-denver-lodo-tickets-2005421563882), opened) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://cwcc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://cwcc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://cwcc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://cwcc.org/events-programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://cwcc.org/about-us/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://cwcc.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cwcc.org/events-programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://cwcc.org/about-us/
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
who_can_join: women-focused-open-to-all
join_url: https://cwcc.org/join-cwcc/
---

# Colorado Women's Chamber of Commerce (CWCC)

## The spill

Filed from `registry/candidates.md` (US (Denver), found 2026-12-14) during the December 2026 candidate clean-up.

V (official [homepage](https://cwcc.org/), opened 2026-12-14 morning): "3,000 + Members", "435 Companies"; offers connections, resources and education for business growth, equity and allyship, policy advocacy, and leadership development with mentorship; "Join more than 3,000 members from the largest corporations to start-ups and solo ventures". U: membership cost.

Additional notes from backfill:
- Membership levels mention discounted pricing on programs and networking events; no amounts shown. Dated items on the homepage are news posts.
- Career stages (2026-12-29): Colorado Women's Chamber of Commerce (CWCC) says "Small group mentoring for senior leaders looking to advance into the C-Suite." (`senior`). Source: https://cwcc.org/events-programs/
- Career stages (2026-12-29): Colorado Women's Chamber of Commerce (CWCC) says "for women, access to resources to grow women-owned businesses" (`founder`). Source: https://cwcc.org/about-us/
- Career stages (2026-12-29): Colorado Women's Chamber of Commerce (CWCC) also says "Development for emerging leaders to lead and influence and gain skills to advance."; this audience wording (emerging leaders) is recorded only as a note. Source: https://cwcc.org/events-programs/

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
