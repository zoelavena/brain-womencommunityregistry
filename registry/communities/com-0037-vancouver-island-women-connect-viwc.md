---
id: com-0037
type: community
name: "Vancouver Island Women Connect (VIWC)"
url: https://www.viwconnect.com/home
regions: [CA-BC]
reach: provincial-state
format: hybrid
cost_model: membership
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/viwconnect
  - https://www.instagram.com/viwconnect
event_platforms:
  - platform: own-site
    url: https://www.viwconnect.com/event-list
offers:
  - type: conference
    claim: "Annual conference"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.viwconnect.com/home
    note: "Confirmed on official page (https://www.viwconnect.com/home) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Comox Valley women-in-business search; its homepage lists The CV Holiday Social, Thu 10 Dec, The Worthy Room Gallery, and VIWC Speaker Showcase, Fri 29 Jan, virtual (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.viwconnect.com/home
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.viwconnect.com/home
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.viwconnect.com/home
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.viwconnect.com/membership
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.viwconnect.com/home
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.viwconnect.com/event-list
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.viwconnect.com/event-details/comox-valley-women-in-biz-coffee-meet-up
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
who_can_join: women-only
price: 180
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.viwconnect.com/home): \"$180/YEAR\" (currency not explicitly labeled on page)."
join_url: https://www.viwconnect.com/membership
---

# Vancouver Island Women Connect (VIWC)

## The spill

Filed from `registry/candidates.md` (CA-BC (Vancouver Island), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [homepage](https://www.viwconnect.com/home), opened 2026-12-09 morning): "a vibrant community of women" in business on Vancouver Island. Offers: online and in-person events, meet-ups, gatherings and an annual conference; a women-owned business directory; monthly challenges; paid membership with a referral program ("earn 30% commission on every membership"). U: membership price (not shown). Women's business (in scope as primary). robots.txt returned HTTP 403 to a plain request.

Additional notes from backfill:
- Listed events are upcoming in 2027 (Jan 10, Jan 29), outside the 12-month window.
- Career stages (2026-12-29): Vancouver Island Women Connect (VIWC) says "Membership is designed for women entrepreneurs" (`founder`). Source: https://www.viwconnect.com/membership

Logo on file: `registry/logos/vancouver-island-women-connect-viwc.png`.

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

- From first-touch notes (unverified): membership price (not shown).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
