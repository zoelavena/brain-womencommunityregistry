---
id: com-0138
type: community
name: "Ladies Who Launch"
url: https://www.ladieswholaunch.org/
regions: [US]
reach: international
cost_model: free
career_stages: [founder]
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.linkedin.com/company/lwlglobal/
  - https://www.instagram.com/lwlglobal
  - https://www.youtube.com/channel/UCEDF-5Xk4U0GT7xmFZDMLoA
event_platforms:
  - platform: own-site
    url: https://www.ladieswholaunch.org/events
offers:
  - type: newsletter
    claim: "Monthly newsletter"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ladieswholaunch.org/
    note: "Confirmed on official page (https://www.ladieswholaunch.org/) on 2026-12-31."
  - type: grants-funding
    claim: "Annual grant program"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ladieswholaunch.org/
    note: "Confirmed on official page (https://www.ladieswholaunch.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin Latina entrepreneurs search; FUNDED & FEARLESS: Austin 2026, Thu 10 Sep 2026, 6–9pm (event page, opened) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ladieswholaunch.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ladieswholaunch.org/calendar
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
format: hybrid
who_can_join: women-and-gender-diverse
newsletter_url: https://www.ladieswholaunch.org/monthly-newsletter
---

# Ladies Who Launch

## The spill

Filed from `registry/candidates.md` (US (national; Funded & Fearless event in Austin), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.ladieswholaunch.org/) and [Austin event page](https://www.ladieswholaunch.org/events/funded-fearless-austin-2026), opened 2026-12-19 morning): "We inspire, empower, and fund a global community of women and under-resourced entrepreneurs"; signature events, free business tools, a grants database and "our own annual grant program"; events "are always free to attend". The Austin event: founders and experts on funding, AI tools and retail; "tickets are free but an RSVP is required". U: home city, membership (none seen). Borderline: a national events-and-grants organization; community?

Additional notes from backfill:
- Page mentions free access to business tools; no prices or dated events shown.
- Career stages (2026-12-29): Ladies Who Launch says "Resources for Women-Owned Businesses" (`founder`). Source: https://www.ladieswholaunch.org/

Logo on file: `registry/logos/ladies-who-launch.png`.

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

- From first-touch notes (unverified): home city, membership (none seen).
