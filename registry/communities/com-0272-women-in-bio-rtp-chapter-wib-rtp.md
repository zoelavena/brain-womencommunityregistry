---
id: com-0272
type: community
name: "Women In Bio — RTP chapter (WIB-RTP)"
url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
org_type: chapter
regions: [US-NC]
cities: ["Holly Springs", "Research Triangle Park"]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Holiday Celebration, members"
    kind: event-ticket
    amount: 30
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Holiday Celebration, non-members"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Currency not stated"
    basis: claimed
career_stages: [student, founder]
top_career_stage: student
sectors: [tech]
focus_areas: [tech-leadership, science-research]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
    note: "Confirmed on official page (https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
    note: "Confirmed on official page (https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-10
      title: "WIB-RTP: Holiday Celebration"
      url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
      city: "Holly Springs"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: RTP women in life sciences search; WIB-RTP Holiday Celebration, Thu 10 Dec 2026, 6–9pm, Nightingale Rooftop, Holly Springs (WIB event page, opened) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event-search.aspx?hkey=27bf0b74-a873-4a54-91a9-d2bd84fa96be
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx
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
join_url: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx
---

# Women In Bio — RTP chapter (WIB-RTP)

## The spill

Filed from `registry/candidates.md` (US (Research Triangle Park, North Carolina), found 2026-12-15) during the December 2026 candidate clean-up.

V (WIB [event page](https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026), opened 2026-12-15): "Women In Bio is an organization of professionals committed to promoting careers, leadership, and entrepreneurship of all women in the life sciences"; holiday event $30 members and $45 non-members, registration closed; membership gives "access to our video library, mentorship groups, and more". U (LinkedIn showcase and Bluesky, search excerpts only, not opened): founded 2010, MAPS mentorship, a 2026 Summer Bash. Life sciences is tech-adjacent at best; same family as WIB-Greater Boston. Scope question for Zoe.

Additional notes from backfill:
- Page links a refund policy; its terms were not read.
- Career stages (2026-12-29): Women In Bio — RTP chapter (WIB-RTP) says "scientists, students and others who work in the biotechnology and life sciences industries!" (`student`). Source: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx
- Career stages (2026-12-29): Women In Bio — RTP chapter (WIB-RTP) says "Join our vibrant community of entrepreneurs" (`founder`). Source: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx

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

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
