---
id: com-0112
type: community
name: "Female Founder Collective (FFC)"
url: https://femalefoundercollective.com/
regions: [US]
cities: ["Tech Week labs in SF and LA"]
reach: local
format: in-person
cost_model: unverified
cost_terms:
  refund_note: "To cancel before renewal, submit a request through the Chargebee Portal at least 15 days before the scheduled renewal date."
career_stages: [founder]
sectors: [tech]
focus_areas: [software-engineering, tech-entrepreneurship]
socials:
  - https://www.instagram.com/thefemalefoundercollective
  - https://www.facebook.com/thefemalefoundercollective
  - https://www.linkedin.com/company/the-female-founder-collective/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://femalefoundercollective.com/)."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://femalefoundercollective.com/
    note: "Confirmed on official page (https://femalefoundercollective.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://femalefoundercollective.com/)."
  - type: grants-funding
    claim: "Grants, pitch competitions or funding access described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://femalefoundercollective.com/
    note: "Confirmed on official page (https://femalefoundercollective.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Vibe Code Lab: Build with AI by Female Founder Collective x Vibe Code Mama, Thu 15 Oct 2026, LA ([Tech Week](https://www.tech-week.com/calendar/la/events/vibe-code-lab-build-with-ai-by-female-founder-collective-x-vibe-code-mama-5f859713-4c5d-4855-8fa9-c56700846756)); also a virtual Voice Build Lab, 8 Oct 2026 (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://femalefoundercollective.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://femalefoundercollective.com/terms-and-conditions
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://femalefoundercollective.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://femalefoundercollective.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://femalefoundercollective.com/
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
contact_url: https://femalefoundercollective.com/contact-us
---

# Female Founder Collective (FFC)

## The spill

Filed from `registry/candidates.md` (US (location not stated; Tech Week labs in SF and LA), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://femalefoundercollective.com/) and [The 10th House membership page](https://the10thhouse.femalefoundercollective.com/), opened 2026-12-24): "A founder-first accelerator and private membership for female founders actively building and scale businesses across Fashion, Beauty, Health & Wellness, CPG, and Technology." The 10th House membership gives "ongoing access to a community of ambitious founders, expert-led programming", with a 6-week accelerator, cohorts, mentorship and events; Winter '27 applications closed, Spring '27 waitlist. Also runs an FFC Foundation with cash grants. Not affiliated with the VC firm Founder Collective (per its homepage). U: price, home city. Decision: accelerator and paid membership, a community?

Additional notes from backfill:
- 'Session 1 of Founder's Operating Manual starts May 19th' has no year, so it is not counted. VIP membership is named with no price. No prices shown.
- Career stages (2026-12-29): Female Founder Collective (FFC) says "A founder-first accelerator and private membership for female founders actively building and scale businesses across Fashion" (`founder`). Source: https://femalefoundercollective.com/

Logo on file: `registry/logos/female-founder-collective-ffc.svg`.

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

- From first-touch notes (unverified): price, home city.
