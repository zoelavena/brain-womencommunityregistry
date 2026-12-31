---
id: com-0065
type: community
name: "Black Girls Code"
url: https://www.wearebgc.org/
regions: [US]
reach: national
format: in-person
cost_model: unverified
top_career_stage: student
audience_focus: [black-women]
focus_areas: [general-tech]
socials:
  - https://www.youtube.com/user/BlackGirlsCode
  - https://www.instagram.com/blackgirlscode
  - https://www.linkedin.com/company/black-girls-code/
  - https://www.facebook.com/BlackGirlsCodeOrg
  - https://www.tiktok.com/@blackgirlscode
  - https://x.com/BlackGirlsCode
event_platforms:
  - platform: own-site
    url: https://community.wearebgc.org/events
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/black-girls-code-2943822513
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wearebgc.org/
    note: "Confirmed on official page (https://www.wearebgc.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-18
  url: https://community.wearebgc.org/events/315721
  title: "Activision | Play It Forward: MLK Day of Service"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Black Girls Code New York search; news of its 2026 summer camps in 10 cities (not a source) led to its own news page (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wearebgc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://community.wearebgc.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.wearebgc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wearebgc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wearebgc.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/black-girls-code-2943822513
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://community.wearebgc.org/events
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
---

# Black Girls Code

## The spill

Filed from `registry/candidates.md` (US (national), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [news page](https://www.wearebgc.org/news/international-day-of-the-girl-2026), 10 Oct 2026, opened 2026-12-10 morning): "more than 53,000 learners who have built with Black Girls Code since 2011, through free Code Along episodes on YouTube, hands-on workshops, summer camps in 10 cities, and a College and Careers community for young women 18 and up." Every camp ends with a showcase. Girls' program, so primary. U: which cities host camps, camp cost, New York activity.

Additional notes from backfill:
- Homepage describes workshops and free coding lessons on YouTube; no dated events shown.

Logo on file: `registry/logos/black-girls-code.svg`.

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

- From first-touch notes (unverified): which cities host camps, camp cost, New York activity.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
