---
id: com-0125
type: community
name: Girlstart
url: https://girlstart.org/
regions: [US-TX]
cities: [Austin]
reach: local
format: in-person
cost_model: unverified
top_career_stage: student
sectors: [tech, stem]
focus_areas: [engineering, science-research]
socials:
  - https://www.facebook.com/girlstart
  - https://www.twitter.com/girlstart
  - https://www.instagram.com/iheartgirlstart
  - https://www.youtube.com/channel/UCFI2SuwVcTNgqgHVXftkIhA
  - https://www.linkedin.com/company/girlstart/
event_platforms:
  - platform: own-site
    url: https://girlstart.org/news-events/event-calendar/
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-12
  url: https://girlstart.org/event/dallas-tx-stem-night-garcia-west-dallas-stem-school/
  title: "Dallas, TX: STEM Night @ Garcia West Dallas STEM School"
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston girls STEM search; Boston Girls in STEM Conference, 7 Nov, 10am–3:30pm, Kennedy Middle School, $50 ([event page](https://girlstart.org/event/boston-ma-girls-in-stem-conference-kennedy-middle-school-3/), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://girlstart.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://girlstart.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://girlstart.org/news-events/event-calendar/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://girlstart.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Girlstart

## The spill

Filed from `registry/candidates.md` (US (Austin; Girls in STEM Conferences in Boston and Houston), found 2026-12-13) during the December 2026 candidate clean-up.

V (official event page, opened 2026-12-13 morning; the homepage got a bot challenge): "Empowering girls in Science, Technology, Engineering, and Math"; the conference is for "Girls currently in 4th-8th grades", with "3 workshops led by inspiring women in STEM"; the site menu lists after school, summer camp, STEM Saturdays and other programs. Austin Women in Technology's site (opened) names Girlstart as a community partner. A girls' program. U: the conference year on the page (a search excerpt dates it 2026); headquarters (its event calendar lists Austin events, and AWT names "the local Austin chapters of GirlStart").

Additional notes from backfill:
- Audience is girls in STEM. Amounts shown ($150, $100, $75, $50, monthly) are donation options, not prices.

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

- Skipped on 2026-12-31: robots.txt HTTP 403.
- From first-touch notes (unverified): the conference year on the page (a search excerpt dates it 2026); headquarters (its event calendar lists Austin events, and AWT names "the local Austin chapters of GirlStart").

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
