---
id: com-0100
type: community
name: EchoHer
url: https://echoher.org/
org_type: registered-charity
regions: [US-CA]
cities: ["San Jose"]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: Community
    kind: dues-tier
    amount: 0
    includes: "'Join the free community'"
    basis: claimed
who_can_join: women-and-gender-diverse
career_stages: [student, founder]
top_career_stage: student
sectors: [tech]
focus_areas: [tech-entrepreneurship]
socials:
  - https://www.instagram.com/echoherorg
  - https://www.linkedin.com/company/echoher/
  - https://www.youtube.com/@EchoHerOrg
  - https://echoherorg.substack.com/
event_platforms:
  - platform: own-site
    url: https://echoher.org/events
  - platform: Luma
    url: https://luma.com/echoher
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://echoher.org/
    note: "Confirmed on official page (https://echoher.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://echoher.org/, https://echoher.org/events, https://luma.com/echoher)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://echoher.org/events
    note: "Confirmed on official page (https://echoher.org/events) on 2026-12-31."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://echoher.org/
    note: "Confirmed on official page (https://echoher.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-10
  city: "San Jose"
  url: https://luma.com/zfy6o08s
  title: "Beyond CES 2027: Hardware Founder Showcase"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Coffee Rave for AI Builders, Mon 5 Oct 2026, SF ([Tech Week](https://www.tech-week.com/calendar/sf/events/coffee-rave-for-ai-builders-729327e7-adb9-47b8-b22d-92750c1ea95f)); also Women-Led Startups Pitch & Network (6 Oct, SF), Builders Beyond Barriers (5 Oct, SF) and Founders & Investors Pitch Jam (12 Oct, LA) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://echoher.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://echoher.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://echoher.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/echoher
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://echoher.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://echoher.org/programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://echoher.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://echoher.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://echoher.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/echoher
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://echoher.org/membership
contact_url: https://echoher.org/contact
newsletter_url: https://echoherorg.substack.com/
---

# EchoHer

## The spill

Filed from `registry/candidates.md` (US (San Francisco and Los Angeles events at Tech Week; "Cities and growing"), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://echoher.org/) and [membership page](https://echoher.org/membership), opened 2026-12-24): "a 501(c)(3) nonprofit supporting women and non-binary founders with education, community, and non-dilutive grants"; the homepage also calls it "a volunteer-run 501(c)(3) nonprofit". Membership: free community; Connect USD 299/year or 29/month; Circle USD 699/year or 69/month; Patron Circle USD 1,500/year or 129/month. Founder Fellowship grants of USD 3,000–10,000; founder dinners, mentorship, pitch nights. The Tech Week description calls it "a non-profit organization dedicated to empowering women and non-binary founders and funders" with "monthly events, co-working opportunities". U: home city.

Additional notes from backfill:
- Founder Fellowship grants of $3,000-$10,000 are grants, not prices. EchoHer Gala 2027 early bird tickets are on sale; no amount or date on this page. No dated events in the window.
- Career stages (2026-12-29): EchoHer says "Entrepreneurship, AI, and leadership education for students through company visits, mentorship, and conversations with founders and community leaders." (`student`). Source: https://echoher.org/programs
- Career stages (2026-12-29): EchoHer says "A 501(c)(3) nonprofit supporting women and non-binary founders with education, community, and non-dilutive grants." (`founder`). Source: https://echoher.org/

Logo on file: `registry/logos/echoher.png`.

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

- From first-touch notes (unverified): home city.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
