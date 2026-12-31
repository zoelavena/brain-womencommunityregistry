---
id: com-0276
type: community
name: "Women In Networking (WIN)"
url: https://win-nc.com/
regions: [US-NC]
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.youtube.com/channel/UCNLXcjScdHDg-NMI2B941rA
  - https://www.facebook.com/WINNetworking
  - https://www.linkedin.com/company/women-in-networking/
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://win-nc.com/
    note: "Confirmed on official page (https://win-nc.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Durham women founders search; Women In Networking Brier Creek: Visitor Day, Wed 14 Oct 2026, 8:15–10:30am, Durham ([Eventbrite event page](https://www.eventbrite.com/e/women-in-networking-brier-creek-visitor-day-tickets-2002585411875), opened) (found 2026-12-14; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://win-nc.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://win-nc.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://win-nc.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://win-nc.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://win-nc.com/leadership/why-join-win/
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
join_url: https://win-nc.com/leadership/why-join-win/
contact_url: https://win-nc.com/home/contact-us/
newsletter_url: https://win-nc.com/leadership/corporate-newsletter/
---

# Women In Networking (WIN)

## The spill

Filed from `registry/candidates.md` (US (North Carolina), found 2026-12-14) during the December 2026 candidate clean-up.

V (official [homepage](https://win-nc.com/), opened 2026-12-14 morning): "empowers professional women and female entrepreneurs to exchange customer referrals, leads, share knowledge and offer support"; local chapters with membership, and a start-a-chapter path. Women's business, primary. U: cost, chapter list.

Additional notes from backfill:
- Page lists chapters and says visitors can attend a meeting; no prices or dated events shown. Testimonials ignored.
- Career stages (2026-12-29): Women In Networking (WIN) says "Networking for women business owners and entrepreneurs" (`founder`). Source: https://win-nc.com/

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

- From first-touch notes (unverified): cost, chapter list.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
