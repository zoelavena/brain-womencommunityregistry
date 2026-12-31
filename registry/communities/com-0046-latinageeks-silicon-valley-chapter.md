---
id: com-0046
type: community
name: "#LatinaGeeks — Silicon Valley Chapter"
url: https://latinageeks.com/chapters/silicon-valley/
org_type: chapter
regions: [US-CA]
cities: ["San Jose to San Francisco"]
reach: local
format: hybrid
cost_model: free
career_stages: [founder]
audience_focus: [latin-identified]
focus_areas: [software-engineering]
event_platforms:
  - platform: own-site
    url: https://latinageeks.com/events/
offers:
  - type: newsletter
    claim: "Monthly newsletter"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://latinageeks.com/chapters/silicon-valley/
    note: "Confirmed on official page (https://latinageeks.com/chapters/silicon-valley/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area Latinas in tech search; Prompt It, Build It: Vibe Coding with #LatinaGeeks, Thu 12 Nov 2026 (chapter page); 2026 #LatinaGeeks Day Celebration: Silicon Valley, Fri 10 Jul 2026, San Jose (event page seen in search, not opened) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://latinageeks.com/chapters/silicon-valley/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://latinageeks.com/chapters/silicon-valley/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://latinageeks.com/about-us/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://latinageeks.com/chapters/silicon-valley/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://latinageeks.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://latinageeks.com/event/women-in-tech-festival-juntas-we-rise/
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
join_url: https://latinageeks.com/member/
contact_url: https://latinageeks.com/contact-us/
---

# #LatinaGeeks — Silicon Valley Chapter

## The spill

Filed from `registry/candidates.md` (US (San Jose to San Francisco), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [chapter page](https://latinageeks.com/chapters/silicon-valley/), opened 2026-12-11 morning): "serves the wider San Francisco Bay Area with a mix of in-person and virtual hands-on workshops"; entrepreneurship programming for Latinas "launching or growing their own ventures"; networking events; an online community on Mighty Networks; a named chapter leadership team; volunteers sought. "Sorry, no event available currently." U: membership cost; whether the chapter is volunteer-run. A chapter of #LatinaGeeks (San Diego outreach named on the page).

Additional notes from backfill:
- Mentions the 2026 Latina Leaders in Tech: Essential Skills Cohort Program, without dates or size.
- Career stages (2026-12-29): #LatinaGeeks — Silicon Valley Chapter says "networking events for Latina tech professionals and business owners." (`founder`). Source: https://latinageeks.com/about-us/

Logo on file: `registry/logos/latinageeks-silicon-valley-chapter.png`.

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

- From first-touch notes (unverified): membership cost; whether the chapter is volunteer-run.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.
