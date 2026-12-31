---
id: com-0130
type: community
name: "HAYVN Entrepreneurial Women's Collective (EWC)"
url: https://hayvn.com/ewc_entrepreneur_women/
regions: [US-CT]
cities: ["Darien / Old Greenwich"]
reach: provincial-state
format: in-person
cost_model: paid
price_tiers:
  - name: "Monthly meeting, HAYVN member early bird"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "'$25 Early Bird (ends one week prior to event)'; currency not stated"
    basis: claimed
  - name: "Monthly meeting, HAYVN member"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "'$35 (one week leading up to event)'; currency not stated"
    basis: claimed
  - name: "Monthly meeting, non-HAYVN member general admission"
    kind: event-ticket
    amount: 50
    period: per-event
    includes: "'General Admission: $50'; currency not stated"
    basis: claimed
career_stages: [founder]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://hayvn.com/events/
  - platform: own-site
    url: https://hayvn.com/podcasts-and-more/webinars/
  - platform: Humanitix
    url: https://events.humanitix.com/host/hayvn-coworking
offers:
  - type: networking-events
    claim: "Monthly meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://hayvn.com/ewc_entrepreneur_women/
    note: "Confirmed on official page (https://hayvn.com/ewc_entrepreneur_women/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
next_event:
  date: 2026-12-29
  url: https://hayvn.com/event/morning-meditation-walk-2026/2026-12-29/
  title: "Morning Meditation & Walk"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Stamford women in tech event search (Nucamp list naming HAYVN HerStory and POWERUp series) and Stamford or Greenwich women founders search (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://hayvn.com/ewc_entrepreneur_women/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://hayvn.com/ewc_entrepreneur_women/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://events.humanitix.com/entrepreneurial-women-s-collective-ewc?accesscode=HAYVNGUEST
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://hayvn.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://hayvn.com/ewc_entrepreneur_women/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://hayvn.com/ewc_entrepreneur_women/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://hayvn.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://hayvn.com/podcasts-and-more/webinars/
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
who_can_join: women-focused-open-to-all
join_url: https://hayvn.com/event-membership/
contact_url: https://hayvn.com/contact-us/
newsletter_url: https://nell3d.substack.com/
---

# HAYVN Entrepreneurial Women's Collective (EWC)

## The spill

Filed from `registry/candidates.md` (US (Darien / Old Greenwich, Fairfield County, CT), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [EWC page](https://hayvn.com/ewc_entrepreneur_women/), opened 2026-12-27 morning): "Bringing Smart, Supportive Women Together"; "Join our monthly meetings at HAYVN." Monthly lunch events and biannual evening socials, featured speakers, member spotlight. Next: January 21, 2027, 12pm–1:30pm, HAYVN Darien; further dates listed through Nov. 18, 2027. Admission: HAYVN members $25 early bird, $35 later; non-members general admission $50. A program of HAYVN coworking. Scope question: a coworking company's women's program.

Additional notes from backfill:
- Program of HAYVN coworking. Next meeting January 21, 2027.
- Career stages (2026-12-29): HAYVN Entrepreneurial Women's Collective (EWC) says "Connect with other female entrepreneurs in the area and promote your business happenings." (`founder`). Source: https://hayvn.com/ewc_entrepreneur_women/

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
