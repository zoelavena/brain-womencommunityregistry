---
id: com-0271
type: community
name: "Women in Big Data (WiBD) — Bay Area chapter"
url: https://www.womeninbigdata.org/
org_type: chapter
regions: [US-CA]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, tech-entrepreneurship, tech-leadership]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womeninbigdata.org/
    note: "Confirmed on official page (https://www.womeninbigdata.org/) on 2026-12-31."
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womeninbigdata.org/
    note: "Mentioned briefly on https://www.womeninbigdata.org/ on 2026-12-31, without full program details or schedule."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womeninbigdata.org/events/
    note: "Confirmed on official page (https://www.womeninbigdata.org/events/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women in data search; WiBD Bay Area 10-Year Innovation Summit, Fri 8 May 2026 (blog recap); co-host of WxAI's 12 Nov 2026 evening; Meet & Greet coffee chats in Sunnyvale/Cupertino/Mountain View (Eventbrite organizer page, search only) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womeninbigdata.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womeninbigdata.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womeninbigdata.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womeninbigdata.org/membership/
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
join_url: https://www.womeninbigdata.org/membership/
contact_url: https://www.womeninbigdata.org/contact-us/
newsletter_url: https://www.womeninbigdata.org/newsletter/
---

# Women in Big Data (WiBD) — Bay Area chapter

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [summit recap](https://www.womeninbigdata.org/building-the-future-together-reflections-from-the-wibd-bay-area-10-year-innovation-summit/), opened 2026-12-11 morning): the summit "brought together nearly 100 attendees", with mentoring sessions, an AI innovation showcase and startup pitches. WiBD calls itself "a global volunteer-led organization operating across 50 cities on five continents" and says "we should offer our programs free of charge, and we still do: mentoring, technical certifications, leadership development, and career skills programs." The Bay Area chapter is "where our global movement began in 2015" (Eventbrite organizer page, search only). Volunteer-led chapter of a nonprofit: same open question as Lean In Calgary. Chapter page on its own site not found; robots.txt fetch hit a captcha (HTTP 202).

Additional notes from backfill:
- Page describes a global mentoring program and 50 chapters; no Bay Area dated events captured.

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
