---
id: com-0056
type: community
name: "Atlanta Women in AI"
url: https://www.atlantawomeninai.com/
regions: [US-GA]
cities: [Atlanta]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Monthly meeting admission"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Currency not stated"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.linkedin.com/company/atlanta-women-in-ai/
event_platforms:
  - platform: TicketSpice
    url: https://beckyberrycoach.ticketspice.com/atlanta-women-in-ai-november-12-2026-meeting
offers:
  - type: networking-events
    claim: "Monthly meetings (Alpharetta)"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://atlantawomeninai.com/
    note: "Confirmed on official page (https://atlantawomeninai.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-12
      title: "The Rise of the AI-Enabled Facilitator (next meeting)"
      url: https://www.atlantawomeninai.com/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women in tech search (homepage in results) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.atlantawomeninai.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.atlantawomeninai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://atlantawomeninai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://atlantawomeninai.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://atlantawomeninai.com/event-november-2026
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
contact_url: https://atlantawomeninai.com/contact/
---

# Atlanta Women in AI

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://www.atlantawomeninai.com/), opened 2026-12-15): "a vibrant community of entrepreneurs, tech professionals, engineers, consultants, marketers, and more united by a shared vision: to amplify women's voices in artificial intelligence"; "Celebrating TWO YEARS of community and learning!"; a 2026 meeting calendar of lunch and evening sessions (last on Thu 12 Nov 2026, "Dec — No Meeting Holiday Break"). U: cost, who runs it.

Additional notes from backfill:
- Amounts $25, $50 and $100 are donation options, not prices.

Logo on file: `registry/logos/atlanta-women-in-ai.png`.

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

- From first-touch notes (unverified): cost, who runs it.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
