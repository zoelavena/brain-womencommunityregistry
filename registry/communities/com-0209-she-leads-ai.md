---
id: com-0209
type: community
name: "She Leads AI"
url: https://sheleadsai.ai/
regions: [US]
format: hybrid
cost_model: free
price_tiers:
  - name: "Social Saturday"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Weekly gathering at no cost for all women"
    basis: claimed
  - name: "The SLAI Effect (email)"
    kind: dues-tier
    amount: 0
    includes: "At no cost"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai, tech-entrepreneurship]
socials:
  - https://www.linkedin.com/company/she-leads-ai-official/
  - https://www.facebook.com/SheLeadsAI
  - https://www.youtube.com/@SheLeadsAI
  - https://www.instagram.com/she_leads_ai
event_platforms:
  - platform: own-site
    url: https://sheleadsai.ai/events/
offers:
  - type: networking-events
    claim: "Social Saturday"
    delivered: verified
    schedule:
      frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://sheleadsai.ai/
    note: "Confirmed on official page (https://sheleadsai.ai/) on 2026-12-31."
  - type: conference
    claim: "Annual conference"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://sheleadsai.ai/
    note: "Confirmed on official page (https://sheleadsai.ai/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2026-12-30
  url: https://sheleadsai.ai/society/
  title: "The Build, Launch, Scale Lab - Get Clarity Before You Build"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah women in AI event search; CREATE Conference 2026, \"The Human-Centered AI Conference for Women\", 16–18 Oct 2026, Hilton Salt Lake City Center (conference pages in search; not opened) (found 2026-12-18; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://sheleadsai.ai/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://sheleadsai.ai/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://sheleadsai.ai/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://sheleadsai.ai/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://sheleadsai.ai/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://sheleadsai.ai/events/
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
---

# She Leads AI

## The spill

Filed from `registry/candidates.md` (US (online; yearly CREATE Conference in Salt Lake City, Utah), found 2026-12-18) during the December 2026 candidate clean-up.

V (official [homepage](https://sheleadsai.ai/), [Society](https://sheleadsai.ai/society/) and [events](https://sheleadsai.ai/events/) pages, opened 2026-12-18 morning): "She Leads AI is the AI education and community platform for women in human-centered AI, an AI Academy grounded in powerful community", founded and led by Anne Murphy. Offers: Social Saturday, "the weekly gathering at no cost for all women, two hours every Saturday morning", on Zoom; the She Leads AI Society membership, "$787 a year (save 15%)" or "$77 a month", with the ten-workshop Build, Launch, Scale Lab (next cycle kickoff Wed 2 Dec 2026), a 24/7 community on Mighty Networks and a 1:1 onboarding; the Certified AI Educator program; the AI Consulting Accelerator; monthly private Academy alumnae gatherings; the free SLAI Effect newsletter. Upcoming on its events page: Build, Launch, Scale Lab workshops from Wed 30 Dec 2026, Certified AI Educator Launch Meeting Tue 5 Jan 2027. U: whether it has in-person gatherings outside CREATE, base location. Borderline: mostly online, and part academy, part membership community.

Additional notes from backfill:
- Membership (She Leads AI Society) price not shown.

Logo on file: `registry/logos/she-leads-ai.svg, she-leads-ai-icon.png`.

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

- From first-touch notes (unverified): whether it has in-person gatherings outside CREATE, base location.
