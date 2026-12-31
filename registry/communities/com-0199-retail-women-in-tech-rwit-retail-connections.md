---
id: com-0199
type: community
name: "Retail Women in Tech (RWIT, Retail Connections)"
url: https://retailwomenintech.org/
org_type: registered-charity
regions: [US]
reach: international
cost_model: unverified
who_can_join: women-focused-open-to-all
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/retailwomenintech
  - https://www.linkedin.com/company/retail-women-in-tech/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://retailwomenintech.org/
    note: "Confirmed on official page (https://retailwomenintech.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Retail Rewired: Women Building What's Next, Tue 6 Oct 2026, SF ([Tech Week](https://www.tech-week.com/calendar/sf/events/retail-rewired-women-building-what-s-next-5b9373e4-e426-42f8-8733-26334b697ea9)) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://retailwomenintech.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://retailwomenintech.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://retailwomenintech.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://retailwomenintech.org/our-mission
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

# Retail Women in Tech (RWIT, Retail Connections)

## The spill

Filed from `registry/candidates.md` (US (San Francisco event at Tech Week; "global organization"), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [mission page](https://retailwomenintech.org/), opened 2026-12-24): "Retail Connections (dba) Retail Women inTech is a registered 501(c)(3) non-profit no-paywall global organization"; "We are women and men from every generation... uniting around a shared purpose: unleash talent and get more women sitting at the table where decisions are being made." Mentorship, early-career access, AI readiness, community. Open to all, centres women. The join-us link returned 404. U: how to join, home city.

Additional notes from backfill:
- Page calls itself a 'no-paywall' organization; no membership price is stated. No dated events shown.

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

- From first-touch notes (unverified): how to join, home city.
