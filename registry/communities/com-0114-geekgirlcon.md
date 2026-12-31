---
id: com-0114
type: community
name: GeekGirlCon
url: https://geekgirlcon.com/
org_type: registered-charity
regions: [US-WA]
cities: [Seattle]
reach: local
format: in-person
cost_model: unverified
sectors: [tech, stem]
focus_areas: [science-research]
socials:
  - https://www.facebook.com/geekgirlcon
  - https://www.instagram.com/geekgirlcon
  - https://bsky.app/profile/geekgirlcon.bsky.social
  - https://www.twitch.tv/geekgirlcon
  - https://www.youtube.com/channel/UCoIvEKM8Z904qdU9LQ8fszg
offers:
  - type: conference
    claim: "GeekGirlCon convention"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://geekgirlcon.com/
    note: "Confirmed on official page (https://geekgirlcon.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-24
      title: "GeekGirlCon '26 (October 24 & 25, 2026, Seattle Convention Center)"
      url: https://geekgirlcon.com/
      city: Seattle
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "Seattle women founders events list in search named GeekGirlCon, \"Seattle's yearly convention for women in tech and games, held in October\" (found 2026-12-18; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://geekgirlcon.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://geekgirlcon.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://geekgirlcon.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://geekgirlcon.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://geekgirlcon.com/featured-contributors-join-the-ggc-magic/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://geekgirlcon.com/about-us/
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
join_url: https://geekgirlcon.com/featured-contributors-join-the-ggc-magic/
contact_url: https://geekgirlcon.com/contact-us/
---

# GeekGirlCon

## The spill

Filed from `registry/candidates.md` (US (Seattle), found 2026-12-18) during the December 2026 candidate clean-up.

V (official [homepage](https://geekgirlcon.com/) and [About Us](https://geekgirlcon.com/about-us/), opened 2026-12-18 morning): "GeekGirlCon is an organization that works to empower women and girls to pursue their passions—whether they love science and technology, comics, literature, gaming, or anything else!" Its largest event "is a two-day convention that gives female geeks and their supporters the opportunity to build a community"; "We also bring people together through social media and events in the greater Seattle area." A 501(c)(3) nonprofit (about page). GeekGirlCon '26: October 24 & 25, 2026, Seattle Convention Center (Arch at 800 Pike). Year-round volunteer positions; DIY Science Zone. U: pass prices, membership (none seen). Borderline: a convention-centred nonprofit that calls its attendees a community; open to everyone who supports women in geek culture.

Additional notes from backfill:
- 2026 passes are available; no pass prices shown on the homepage.

Logo on file: `registry/logos/geekgirlcon.png`.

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

- From first-touch notes (unverified): pass prices, membership (none seen).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
