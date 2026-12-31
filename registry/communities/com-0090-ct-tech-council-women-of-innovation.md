---
id: com-0090
type: community
name: "CT Tech Council — Women of Innovation"
url: https://www.ct.org/womenofinnovation
org_type: professional-association
regions: [US-CT]
cities: [Connecticut]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [tech, stem]
focus_areas: [engineering, science-research]
event_platforms:
  - platform: own-site
    url: https://www.ct.org/copy-of-events
  - platform: own-site
    url: https://www.ct.org/event-details/ai-at-work-in-ct-work-in-the-genai-era-from-ai-pilots-to-ai-native-organizations
  - platform: Tickettailor
    url: https://www.tickettailor.com/events/ctc/1317952
offers:
  - type: conference
    claim: "Women of Innovation Awards event"
    delivered: not-found
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.ct.org/womenofinnovation, https://www.ct.org/copy-of-events, https://www.ct.org/event-details/ai-at-work-in-ct-work-in-the-genai-era-from-ai-pilots-to-ai-native-organizations)."
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-10-27
      title: "21st Women of Innovation Awards Event, Branford"
      url: https://www.ct.org/womenofinnovation
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Hartford women in tech event search (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ct.org/womenofinnovation
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.ct.org/womenofinnovation
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ct.org/copy-of-events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ct.org/womenofinnovation
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ct.org/copy-of-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ct.org/event-details/ai-at-work-in-ct-work-in-the-genai-era-from-ai-pilots-to-ai-native-organizations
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
join_url: https://www.ct.org/membership
contact_url: https://www.ct.org/contact
newsletter_url: https://lp.constantcontactpages.com/su/WvLaAuI
---

# CT Tech Council — Women of Innovation

## The spill

Filed from `registry/candidates.md` (US (Connecticut, statewide), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [Women of Innovation page](https://www.ct.org/womenofinnovation), opened 2026-12-27 morning): "Women of Innovation, a CT Tech Council program, is one of the largest networks of women in technology, science and engineering in Connecticut." Annual awards event; 21st event October 27, 2026, Branford; youth scholarships. Scope question: an awards program of a tech trade association that calls itself a network (compare TechRochester, 2026-12-26).

Additional notes from backfill:
- Scope question: awards program of a tech trade association.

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

- **Regions:** now `[US-CT]`. Previous value: `[US]` (filed 2026-12-31).
