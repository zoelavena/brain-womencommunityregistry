---
id: com-0101
type: community
name: "ElevateHER Network"
url: https://elevatehernetwork.org/
org_type: registered-charity
regions: [US-GA]
cities: [Atlanta]
reach: international
format: hybrid
cost_model: membership
career_stages: [student, mid-career, founder]
top_career_stage: mid-career
sectors: [tech]
focus_areas: [data-ai, tech-leadership]
socials:
  - https://www.instagram.com/elevateher_ai_
  - https://www.linkedin.com/company/elevateher-network/
event_platforms:
  - platform: own-site
    url: https://elevatehernetwork.org/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://elevatehernetwork.org/
    note: "Confirmed on official page (https://elevatehernetwork.org/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://elevatehernetwork.org/become-member/
    note: "Confirmed on official page (https://elevatehernetwork.org/become-member/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://elevatehernetwork.org/
    note: "Confirmed on official page (https://elevatehernetwork.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://elevatehernetwork.org/
    note: "Confirmed on official page (https://elevatehernetwork.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta Black women in tech search (Meetup group \"ElevateHER Network – Women in AI Atlanta\", search only) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://elevatehernetwork.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://elevatehernetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://elevatehernetwork.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://elevatehernetwork.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://elevatehernetwork.org/programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://elevatehernetwork.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://elevatehernetwork.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://elevatehernetwork.org/become-member/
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
price: 120
price_period: year
price_notes: "Observed on 2026-12-31 (https://elevatehernetwork.org/): \"$120 /Year\" (currency not explicitly labeled on page)."
contact_url: https://elevatehernetwork.org/contact/
---

# ElevateHER Network

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://elevatehernetwork.org/), [programs](https://elevatehernetwork.org/programs/) and [events](https://elevatehernetwork.org/events/) pages, opened 2026-12-16 morning): "ElevateHER Network is a 501(c)(3) charitable organization dedicated to advancing women's careers in technology, AI, and leadership." "First-of-its-Kind Global Ecosystem for Women in AI", based in Atlanta per the Meetup excerpt. Programs: Mentorship Program, Networking Circles (virtual and in-person), Career Opportunities & Workshops, Leadership Pathways, volunteering. Events: ElevateHER AI Fall Summit, Fri 16 Oct 2026, 4–9pm, and a "Ring in 2027 with ElevateHER" event (date not read). "Open to women and allies". U: membership cost.

Additional notes from backfill:
- ElevateHER AI Summit listed as Saturday March 28th, 10am to 3pm, with no year, so it is not counted. No prices shown.
- Career stages (2026-12-29): ElevateHER Network says "Women Leaders, Mid-career Professionals, Students & Women Entrepreneurs" (`student`, `founder`). Source: https://elevatehernetwork.org/
- Career stages (2026-12-29): ElevateHER Network says "Specialized coaching and executive mentorship for mid-career women aspiring to director, executive, or board-level positions." (`mid-career`). Source: https://elevatehernetwork.org/programs/
- Career stages (2026-12-29): ElevateHER Network also says "Women Leaders, Mid-career Professionals, Students & Women Entrepreneurs"; this audience wording (women leaders) is recorded only as a note. Source: https://elevatehernetwork.org/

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
