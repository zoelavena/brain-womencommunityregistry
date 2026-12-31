---
id: com-0009
type: community
name: WinSETT Centre
aliases: [WinSETT]
url: https://winsett.ca/
org_type: nonprofit
founded: 2010
regions: [CA-AB, CA]
cities: [Calgary]
reach: national
format: hybrid
cost_model: paid
price_notes: "No individual membership path was found on the official about, contact or Leadership Program pages opened on 2026-12-06. The site sells programs through a cart, and the Leadership Program page offers a price list download; dollar amounts were not recorded from a public page."
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
who_can_join: women-focused-open-to-all
career_stages: []
sectors: [stem, tech]
focus_areas: [tech-leadership, engineering, science-research]
access:
  join_route: not-stated
  selective: not-stated
  waitlist: not-stated
contact_url: https://winsett.ca/contact/
socials:
  - https://www.linkedin.com/company/11237614/
  - https://www.twitter.com/WinSETTCentre
  - https://www.instagram.com/winsettcentre
offers:
  - type: leadership-program
    claim: A Leadership Program of professional development sessions for women and under-represented people in science, engineering, trades and technology throughout Canada, including Skill Builders and day-long workshops
    claimed_at: https://winsett.ca/leadership-program/
    delivered: unchecked
    checked: 2026-12-06
    verified_by: assistant
    note: "Described on the official about page (since 2010, flagship Leadership Program to leaders across Canada) and in more detail on the Leadership Program page. Upcoming session dates and prices were not taken from a public listing; a price-list download was offered but not opened."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep; official about and contact pages opened the same day, Leadership Program page opened when filing after Zoe's community-identity decision
sources:
  - url: https://winsett.ca/about-us/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, url, org_type, founded, regions, reach, who_can_join, sectors, focus_areas, offers]
    verified_by: assistant
  - url: https://winsett.ca/contact/
    kind: official-site
    accessed: 2026-12-06
    supports: [regions, cities, contact_url]
    verified_by: assistant
  - url: https://winsett.ca/leadership-program/
    kind: official-site
    accessed: 2026-12-06
    supports: [reach, who_can_join, sectors, focus_areas, cost_model, price_notes, offers]
    verified_by: assistant
  - url: https://winsett.ca/leadership-program/
    kind: official-site
    accessed: 2026-12-25
    supports: [cost_terms, access, offers]
    verified_by: assistant
  - url: https://winsett.ca/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# WinSETT Centre

Not tech-specific; in scope under the community-identity rule (Zoe, 2026-12-06). See [[decisions]].

## The spill

WinSETT is a Calgary nonprofit, going back to 2010, that works to advance under-represented people — they mention women and gender non-conforming people — in science, engineering, trades and technology. Their official contact page uses a Calgary PO box. The flagship offer is a Leadership Program of professional development, described as reaching leaders across Canada, with Skill Builders and day-long workshops.

This one looks more like a training provider than a club you join. I couldn't find a membership path on the about, contact or Leadership Program pages. Programs are sold through a cart, and there's a price-list download I didn't open, so I don't have dollar amounts to file. Cost is recorded as paid-per-program, not as a membership.

I filed the status as unverified because no dated event from the last six months was logged.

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
- `sectors: [stem, tech]` fits SETT (science, engineering, trades and technology) reasonably well. Trades has no vocabulary value of its own. `focus_areas` uses `tech-leadership` (for the Leadership Program), `engineering` and `science-research`; none of those is a perfect match for trades.
- `who_can_join` is `women-focused-open-to-all` because the official pages centre women and under-represented people, including gender non-conforming people, not a women-only membership.
- `format: hybrid` is a holding value. The pages opened do not say whether Skill Builders and day-long workshops are in person, online or both, even though they are offered throughout Canada.
- Program prices were not filed. A price-list download was offered and not opened.
- Status is `unverified` because no dated event was logged.

## Career stages backfill (2026-12-29)

- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

## People backfill (2026-12-31)

- **People backfill (2026-12-31):** Checked the official homepage and linked pages. The delivery team is listed as facilitators, not as speakers, coaches, mentors or city ambassadors, so they were not recorded. The three lists are empty.
