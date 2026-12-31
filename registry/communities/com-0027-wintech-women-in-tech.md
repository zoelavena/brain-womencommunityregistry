---
id: com-0027
type: community
name: "WinTECH (Women in TECH)"
url: https://womenintechcommunity.org/
regions: [CA-ON]
cost_model: free
price_tiers:
  - name: "Community membership"
    kind: dues-tier
    amount: 0
    currency: CAD
    period: year
    includes: "Free Toronto community for women in tech"
    basis: claimed
career_stages: [career-changer]
audience_focus: [newcomers-immigrants]
sectors: [tech]
focus_areas: [tech-leadership]
socials:
  - https://www.linkedin.com/company/wintechcommunity/
  - https://www.instagram.com/wintech_ca
  - https://www.youtube.com/@WinTECH-WomeninTECHCommunity
  - https://www.tiktok.com/@wintechcommunity
event_platforms:
  - platform: own-site
    url: https://womenintechcommunity.org/upcoming-events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenintechcommunity.org/
    note: "Confirmed on official page (https://womenintechcommunity.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-30
      title: "The Power of Mentorship in Building a Successful Career"
      url: https://womenintechcommunity.org/
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-06; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://womenintechcommunity.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womenintechcommunity.org/join-us-at-our-event/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://womenintechcommunity.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://womenintechcommunity.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://womenintechcommunity.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenintechcommunity.org/upcoming-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenintechcommunity.org/join-us-at-our-event/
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
join_url: https://womenintechcommunity.org/join-us-at-our-event/
contact_url: https://womenintechcommunity.org/contact-us/
---

# WinTECH (Women in TECH)

## The spill

Filed from `registry/candidates.md` (CA-ON, found 2026-12-06) during the December 2026 candidate clean-up.

V (homepage): "A free Toronto community where women in tech find mentors, skills and a network"; membership is free through a join form; welcomes career-driven women, "especially BIPOC and immigrant women," and allies; programs include mentorship and career development, leadership and entrepreneurship; listed The Brilliance 2026 on 28 Nov 2026 in Mississauga. U: legal form (has a Donate button, but no registration number seen).

Additional notes from backfill:
- Career stages (2026-12-29): WinTECH (Women in TECH) says "Whether you're looking to transition into tech" (`career-changer`). Source: https://womenintechcommunity.org/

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

- From first-touch notes (unverified): legal form (has a Donate button, but no registration number seen).
