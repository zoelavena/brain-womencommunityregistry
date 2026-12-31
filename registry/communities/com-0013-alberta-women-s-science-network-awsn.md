---
id: com-0013
type: community
name: "Alberta Women's Science Network (AWSN)"
url: https://www.awsn.org/
regions: [CA-AB]
cities: [Calgary]
reach: local
format: in-person
cost_model: pay-what-you-can
career_stages: [student]
top_career_stage: student
sectors: [stem]
focus_areas: [science-research]
socials:
  - https://www.facebook.com/AWSN.social
  - https://www.instagram.com/awsnsocial
  - https://www.twitter.com/AWSNSocial
  - "https://www.linkedin.com/company/alberta-women's-science-network/"
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.ca/e/1988710931932
offers:
  - type: networking-events
    claim: "WinSTEM Week"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.awsn.org/
    note: "Confirmed on official page (https://www.awsn.org/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-11
      title: "WinSTEM Week 2026 (Oct 11–17, 2026)"
      url: https://www.awsn.org/
    - date: 2026-10-17
      title: "WinSTEM Week Expo 2026 (ticket by donation)"
      url: https://www.awsn.org/
      city: Calgary
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-06; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.awsn.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.awsn.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.awsn.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.awsn.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.awsn.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.ca/e/winstem-expo-tickets-1988710931932
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.ca/e/winstem-expo-tickets-1988710931932?aff=oddtdtcreator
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
who_can_join: women-and-gender-diverse
newsletter_url: https://www.awsn.org/newsletter-sign-up
---

# Alberta Women's Science Network (AWSN)

## The spill

Filed from `registry/candidates.md` (CA-AB, found 2026-12-06) during the December 2026 candidate clean-up.

Provincial STEM network based in Calgary (Suite 200, 2710 17 Avenue SE). Official homepage and [about](https://www.awsn.org/about-awsn) opened. Verified: WinSTEM Week 11–17 Oct 2026; Expo 17 Oct 2026 in Calgary, tickets by donation; funds host programs. Unverified: how an individual joins, and whether there is a membership fee (no working join/pricing page found; contact is info@awsn.org). Decision: a community women can join, or an umbrella/funder of other groups?

Additional notes from backfill:
- Career stages (2026-12-29): Alberta Women's Science Network (AWSN) says "Whether you are a young aspiring scientist, a student exploring future career paths" (`student`). Source: https://www.awsn.org/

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

- From first-touch notes (unverified): how an individual joins, and whether there is a membership fee (no working join/pricing page found; contact is info@awsn.
