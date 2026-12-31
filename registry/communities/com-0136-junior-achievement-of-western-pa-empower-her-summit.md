---
id: com-0136
type: community
name: "Junior Achievement of Western PA — Empower Her Summit"
url: https://www.jawesternpa.org/events/jas-empower-her-summit/
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: in-person
cost_model: free
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.jawesternpa.org/events/jas-empower-her-summit/
offers:
  - type: conference
    claim: "Empower Her Summit"
    delivered: verified
    schedule:
      frequency: annual
    program_structure:
      intake: "Annual summit; next on 2027-03-05"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.jawesternpa.org/events/jas-empower-her-summit/
    note: "Confirmed on official page (https://www.jawesternpa.org/events/jas-empower-her-summit/) on 2026-12-31."
next_event:
  date: 2027-03-05
  city: Pittsburgh
  url: https://www.jawesternpa.org/events/jas-empower-her-summit/
  title: "JA Empower Her Summit presented by PPG"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh girls' STEM events search (JA's Empower Her Summit, 5 Mar 2027) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.jawesternpa.org/events/jas-empower-her-summit/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.jawesternpa.org/events/jas-empower-her-summit/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.jawesternpa.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.jawesternpa.org/programs/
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
contact_url: https://www.jawesternpa.org/contact/
---

# Junior Achievement of Western PA — Empower Her Summit

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh / Western Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([Empower Her Summit page](https://www.jawesternpa.org/events/jas-empower-her-summit/); opened 2026-12-29 morning): leadership and life development workshop exclusively for high school girls from western Pennsylvania and northern West Virginia. Next summit 5 Mar 2027 at Duquesne University; Pittsburgh participants are matched with five workshops. The page says its programs are delivered at no cost to students. A girls' program run by Junior Achievement of Western PA; only this annual event was found.

Additional notes from backfill:
- The social accounts on the page belong to Junior Achievement of Western PA as a whole and were not recorded as accounts of this program.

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
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
