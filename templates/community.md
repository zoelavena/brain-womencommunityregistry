---
id:                       # next ID is the highest existing com number plus one
type: community
name:
aliases: []
url:
parent_id:
org_type:
founded:
regions: []
cities: []
reach:
format:
cost_model:
price:
currency:
price_period:
price_notes:
who_can_join:
career_stages: []
audience_focus: []
sectors: [tech]
focus_areas: []
members_claimed:
members_claimed_as_of:
chapters_count:
join_url:
contact_url:
newsletter_url:
socials: []
offers:
  - type:
    claim:
    claimed_at:
    delivered: unchecked
    checked:
    verified_by:
    evidence:
    note:
status: unverified
last_verified:
last_verified_by:
added: {{date:YYYY-MM-DD}}
found_via:
found_via_note:
curator_relationship:
sources:
  - url:
    kind: official-site
    accessed: {{date:YYYY-MM-DD}}
    supports: []
    verified_by: assistant
---

# {{title}}

## The spill
<!-- Her voice: the best friend over matcha, full download. Every claim here must be backed by a field above, an event or a review. Gossip about the community, never about a person. See CLAUDE.md, "The spill". -->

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
<!-- Open questions about this community: things to verify, contradictions between sources. -->
