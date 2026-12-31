---
id: com-0051
type: community
name: "AI After 5"
url: https://aiafter5.com/
regions: [US-CA, US-NY]
cities: ["LA and New York chapters"]
reach: local
format: hybrid
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai]
access:
  join_route: application
socials:
  - https://www.instagram.com/aiafter5
  - https://www.linkedin.com/company/ai-after-5/
event_platforms:
  - platform: own-site
    url: https://aiafter5.com/events
offers:
  - type: networking-events
    claim: "Open drop-ins in every chapter city"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aiafter5.com/
    note: "Confirmed on official page (https://aiafter5.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); AI After 5: Pilates & AI, Sat 17 Oct 2026, LA, \"the Los Angeles launch of AI After 5\" ([Tech Week](https://www.tech-week.com/calendar/la/events/ai-after-5-pilates-and-ai-bf24cdfa-abba-48d5-8b4b-0b869f7c13dd)); named earlier on 2026-12-09 as a collaborator of the Oasis Collective pitch series (out of scope table) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://aiafter5.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://aiafter5.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://aiafter5.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://aiafter5.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://aiafter5.com/what-we-offer
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://aiafter5.com/about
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

# AI After 5

## The spill

Filed from `registry/candidates.md` (US (LA and New York chapters; also London), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://aiafter5.com/) and [membership page](https://aiafter5.com/membership), opened 2026-12-24): "A community of ambitious women Learning & Building with AI"; "London · New York · LA". Free tier (WhatsApp community, newsletter, pay-as-you-go open events); Member USD 149 per quarter; Insider USD 449 per quarter. Masterclasses, builder channel, virtual hackathons, members-only city meetups, monthly open drop-ins "in every chapter city".

Additional notes from backfill:
- 'Apply for Membership'. Press items dated October 6, 2026 and October 29, 2026 are not events. No prices or dated events shown.

Logo on file: `registry/logos/ai-after-5.png`.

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

- **Regions:** now `[US-CA, US-NY]`. Previous value: `[US]` (filed 2026-12-31).
