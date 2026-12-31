---
id: com-0039
type: community
name: "Black Kids Code (Girls)"
url: https://blackkidscode.com/programs/
regions: [CA]
cities: [Toronto, Vancouver, Edmonton, Calgary, "Windsor per the programs page"]
reach: national
format: in-person
cost_model: free
price_tiers:
  - name: "In-person workshops for girls aged 8-17"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Cost: FREE"
    basis: claimed
top_career_stage: student
audience_focus: [black-women]
sectors: [tech]
focus_areas: [software-engineering, hardware-engineering]
socials:
  - https://www.instagram.com/blackkidscode
  - https://www.facebook.com/blackkidscodegirls
  - https://www.twitter.com/blackkidscodeca
event_platforms:
  - platform: own-site
    url: https://blackkidscode.com/workshops/
offers:
  - type: workshops
    claim: "Monthly in-person workshops"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://blackkidscode.com/programs/
    note: "Confirmed on official page (https://blackkidscode.com/programs/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-12
      title: "Creative Coding Lab"
      url: https://blackkidscode.com/programs/
    - date: 2026-11-21
      title: "Python Unlocked"
      url: https://blackkidscode.com/programs/
    - date: 2026-10-24
      title: "In-person workshop (title not captured)"
      url: https://blackkidscode.com/programs/
next_event:
  date: 2027-01-30
  url: https://blackkidscode.com/programs/artificial-intelligence-unleashed/
  title: "Artificial Intelligence Unleashed"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Creative Coding Lab, Sat 12 Dec 2026, Vancouver (an aggregator listing seen in search; the date is confirmed on the programs page) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://blackkidscode.com/programs/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://blackkidscode.com/programs/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://blackkidscode.com/programs/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://blackkidscode.com/programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackkidscode.com/workshops/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackkidscode.com/programs/build-the-web/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors:
  - entry_id: com-0039-cm-001
    name: "Ayobami Ojo (Ayo)"
    role: mentor
    title: "Program Lead, After School & Summer Camp Black Kids Code (Girls)"
    source_url: https://blackkidscode.com/mentors/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0039-cm-002
    name: "Iyimide Shola-Shittu"
    role: mentor
    title: "Toronto Chapter Leader, Black Kids Code (Girls)"
    source_url: https://blackkidscode.com/mentors/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://blackkidscode.com/programs/build-the-web/
contact_url: https://blackkidscode.com/contact-us/
newsletter_url: https://blackkidscode.com/subscribe/
---

# Black Kids Code (Girls)

## The spill

Filed from `registry/candidates.md` (National (Toronto, Vancouver, Edmonton, Calgary, Windsor per the programs page), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [programs page](https://blackkidscode.com/programs/), opened 2026-12-09 morning): "programs designed to equip Black girls with the skills, confidence, and tools to thrive in the digital economy." Monthly in-person workshops for girls aged 8–17, "Cost: FREE": Creative Coding Lab (Toronto, Vancouver) and Precision in Motion, LEGO robotics (Edmonton, Calgary, Windsor), both 12 Dec 2026; past sessions 26 Sep, 24 Oct and 21 Nov 2026. Girls' program (in scope as primary).

Additional notes from backfill:
- Career stages (2026-12-29): Black Kids Code (Girls) also says "safe and encouraged—we empower girls to see themselves as future innovators"; this audience wording (girls and school-age audiences) is recorded only as a note. Source: https://blackkidscode.com/about-us/

Logo on file: `registry/logos/black-kids-code-girls.svg`.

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
