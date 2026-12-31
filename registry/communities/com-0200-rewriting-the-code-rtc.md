---
id: com-0200
type: community
name: "Rewriting the Code (RTC)"
url: https://rewritingthecode.org/
regions: [US]
cities: [Paris]
reach: international
format: in-person
cost_model: free
price_tiers:
  - name: Membership
    kind: dues-tier
    amount: 0
    includes: "'Join Now For Free'"
    basis: claimed
career_stages: [student, early-career]
top_career_stage: early-career
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/rewritingthecode
  - https://www.instagram.com/rewritingthecode
  - https://www.tiktok.com/@rewritingthecode
  - https://www.linkedin.com/company/rewriting-the-code/
  - https://www.youtube.com/c/RewritingTheCode
event_platforms:
  - platform: own-site
    url: https://rewritingthecode.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rewritingthecode.org/
    note: "Confirmed on official page (https://rewritingthecode.org/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rewritingthecode.org/events/
    note: "Confirmed on official page (https://rewritingthecode.org/events/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-03-09
  city: Paris
  url: https://rewritingthecode.org/events/
  title: "2027 Spring Insight - Global Markets Paris, France"
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: shikha-16/Women-in-Technology (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rewritingthecode.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://rewritingthecode.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://rewritingthecode.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://rewritingthecode.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://rewritingthecode.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://rewritingthecode.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rewritingthecode.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rewritingthecode.org/virtual-career-summit/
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
org_type: nonprofit
who_can_join: women-and-gender-diverse
join_url: https://rewritingthecode.org/join-us/
contact_url: https://rewritingthecode.org/contact/
---

# Rewriting the Code (RTC)

## The spill

Filed from `registry/candidates.md` (US (online, global; HQ unverified), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://rewritingthecode.org/) and [join page](https://rewritingthecode.org/join-us/), opened 2026-12-24): "where 58,000+ women from university through early career find their people"; student and early-career communities, affinity groups, summits; "Join for free"; Slack community. Open to university students through the first six years in tech; people with more experience can join as mentors or speakers.

Additional notes from backfill:
- Page describes students and early-career professionals.
- Career stages (2026-12-29): Rewriting the Code (RTC) says "RTC is a 501(c)(3) nonprofit organization empowering a free community of 50,000+ university and early career women in tech." (`student`). Source: https://rewritingthecode.org/
- Career stages (2026-12-29): Rewriting the Code (RTC) says "a free community of 50,000+ university and early career women in tech." (`early-career`). Source: https://rewritingthecode.org/

Logo on file: `registry/logos/rewriting-the-code-rtc.svg`.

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
