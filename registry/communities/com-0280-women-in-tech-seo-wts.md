---
id: com-0280
type: community
name: "Women in Tech SEO (WTS)"
url: https://www.womenintechseo.com/
regions: [US-PA]
cities: [Philadelphia, "WTSFest Philadelphia"]
reach: international
format: in-person
cost_model: free
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/techseowomen/
  - https://www.linkedin.com/company/techseowomen/
  - https://www.instagram.com/womenintechseo/
  - https://www.tiktok.com/@techseowomen
event_platforms:
  - platform: own-site
    url: https://www.womenintechseo.com/conference/philadelphia
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenintechseo.com/
    note: "Confirmed on official page (https://www.womenintechseo.com/) on 2026-12-31."
next_event:
  date: 2027-09-28
  city: Philadelphia
  url: https://www.womenintechseo.com/conference/philadelphia
  title: "WTSFest Philadelphia 2027"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Philadelphia women in tech community search (WTSFest Philadelphia) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenintechseo.com/
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://www.womenintechseo.com/about
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenintechseo.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenintechseo.com/conference/philadelphia
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenintechseo.com/conference/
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
join_url: https://www.womenintechseo.com/join/
newsletter_url: https://www.womenintechseo.com/newsletter/
---

# Women in Tech SEO (WTS)

## The spill

Filed from `registry/candidates.md` (US / global (WTSFest Philadelphia), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [about](https://www.womenintechseo.com/about) and [WTSFest Philadelphia](https://www.womenintechseo.com/conference/philadelphia), opened 2026-12-28 morning): "a free global community" of SEOs and marketers; "a community centering people of marginalised genders in marketing and tech." WTSFest Philadelphia 2027, Tuesday, September 28th 2027, Convene, 30 S 17th Street, Philadelphia. The conference page calls WTSFest "a community".

Additional notes from backfill:
- The about page says it is a free global community. Conference ticket price was not captured.

Logo on file: `registry/logos/women-in-tech-seo-wts.png`.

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
