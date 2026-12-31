---
id: com-0278
type: community
name: "Women In Product — New York City chapter"
url: https://womenpm.org/join-our-community/new-york-city/
org_type: chapter
regions: [US-NY]
cities: ["New York City"]
reach: local
format: in-person
cost_model: unverified
career_stages: [mid-career]
top_career_stage: mid-career
focus_areas: [software-engineering, product-management]
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenpm.org/join-our-community/
    note: "Confirmed on official page (https://womenpm.org/join-our-community/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenpm.org/join-our-community/new-york-city/
    note: "Confirmed on official page (https://womenpm.org/join-our-community/new-york-city/) on 2026-12-31."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenpm.org/join-our-community/new-york-city/
    note: "Confirmed on official page (https://womenpm.org/join-our-community/new-york-city/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: women-in-product New York search; the parent's homepage lists a November/December Book Club on 8 Dec 2026 (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womenpm.org/join-our-community/new-york-city/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womenpm.org/programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://womenpm.org/join-our-community/new-york-city/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenpm.org/conference/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenpm.org/join-our-community/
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
who_can_join: women-and-gender-diverse
join_url: https://womenpm.org/join-our-community/
contact_url: https://womenpm.org/contact-us/
---

# Women In Product — New York City chapter

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [chapter page](https://womenpm.org/join-our-community/new-york-city/) and [parent homepage](https://womenpm.org/), opened 2026-12-09 afternoon): the chapter aims to "create, educate, and empower a global community of women product managers" in New York City; contact the chapter or subscribe to the newsletter; three chapter leads are named on the page (not recorded); companies can sponsor the chapter. The parent offers The Human Edge, "An 8-week leadership program for mid-career women in product", community events virtually and by chapter, a book club, executive programming for VPs of Product and above, and the WIP Community platform; mailing address P.O. Box 60073, Palo Alto, CA. U: cost, dated New York events. Sister rows: Women in Product Toronto and Vancouver.

Additional notes from backfill:
- Chapter page points to the newsletter for upcoming events.
- Career stages (2026-12-29): Women In Product — New York City chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- Career stages (2026-12-29): Women In Product — New York City chapter also says "and empower a global community of women product managers who build impactful products here in New York City."; this audience wording (product managers) is recorded only as a note. Source: https://womenpm.org/join-our-community/new-york-city/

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

- From first-touch notes (unverified): cost, dated New York events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
