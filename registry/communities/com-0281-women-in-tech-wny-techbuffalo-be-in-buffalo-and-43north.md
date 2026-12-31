---
id: com-0281
type: community
name: "Women in Tech WNY (TechBuffalo, Be in Buffalo and 43North)"
url: https://info.techbuffalo.org/witwny
regions: [US-NY]
cities: ["Buffalo / Western New York"]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Women in Tech WNY conference admission"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Free admission is made possible by our sponsors.'"
    basis: claimed
career_stages: [student]
top_career_stage: student
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/women-in-tech-wny/
  - https://www.instagram.com/womenintechwny
offers:
  - type: conference
    claim: "Women in Tech WNY conference"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://info.techbuffalo.org/witwny
    note: "Confirmed on official page (https://info.techbuffalo.org/witwny) on 2026-12-31."
  - type: networking-events
    claim: "WIT WNY Meetup"
    delivered: verified
    schedule:
      frequency: bi-monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://info.techbuffalo.org/witwny
    note: "Confirmed on official page (https://info.techbuffalo.org/witwny) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Buffalo women in tech event search (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://info.techbuffalo.org/witwny
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://info.techbuffalo.org/witwny
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://info.techbuffalo.org/witwny
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://info.techbuffalo.org/witwny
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

# Women in Tech WNY (TechBuffalo, Be in Buffalo and 43North)

## The spill

Filed from `registry/candidates.md` (US (Buffalo / Western New York), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [Women in Tech WNY page](https://info.techbuffalo.org/witwny) and [TechBuffalo innovation economy page](https://www.techbuffalo.org/buffalo-innovation-economy/), opened 2026-12-26 morning): annual conference, "Women in Tech WNY is back Thursday, March 25, 2027", at Golisano Institute in downtown Buffalo, "For its sixth year"; "Free admission is made possible by our sponsors." "Empowers students, professionals, and community members in tech". TechBuffalo's page: "WIT WNY Meetup: Be in Buffalo, Forge Buffalo, and TechBuffalo, organizers of the Annual March Women in Tech WNY event, host a networking meetup every other month around different topics in tech." Copyright "43North Foundation". Decision: a conference series with bi-monthly meetups run by three tech organizations; community, or a standalone conference (not a community record)?

Additional notes from backfill:
- Next conference Thursday, March 25, 2027, outside the events window. Meetup frequency from "host a networking meetup every other month". Scope question: conference series or community.
- Career stages (2026-12-29): Women in Tech WNY (TechBuffalo, Be in Buffalo and 43North) says "Empowers students, professionals, and community members in tech" (`student`). Source: https://info.techbuffalo.org/witwny

Logo on file: `registry/logos/women-in-tech-wny-techbuffalo-be-in-buffalo-and-43north.png`.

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

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
