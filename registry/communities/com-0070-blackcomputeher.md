---
id: com-0070
type: community
name: blackcomputeHER
url: https://blackcomputeher.org/
regions: [US-GA]
cities: [Atlanta, "Atlanta leadership intensive"]
reach: local
format: hybrid
cost_model: paid
price_tiers:
  - name: "CEO Series, all four workshops, early registration"
    kind: program-fee
    amount: 100
    includes: "'$100 for all four through Jan 3 (then $200)'; currency not stated; series is in 2027"
    basis: claimed
  - name: "CEO Series, all four workshops, after early registration"
    kind: program-fee
    amount: 200
    includes: "'then $200'; currency not stated"
    basis: claimed
  - name: "CEO Series, one workshop, early rate"
    kind: event-ticket
    amount: 25
    includes: "'or $25 per workshop'; currency not stated"
    basis: claimed
  - name: "CEO Series, one workshop"
    kind: event-ticket
    amount: 50
    includes: "'or $50 per workshop'; currency not stated. The banner also says '$50 each'."
    basis: claimed
cost_terms:
  refund_note: "Cancel membership at any time through the membership platform or by email; cancellation takes effect at the end of the current billing period."
career_stages: [early-career, senior, executive]
top_career_stage: executive
audience_focus: [black-women]
sectors: [tech]
focus_areas: [tech-leadership]
offers:
  - type: conference
    claim: "blackcomputeHER Conference"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://blackcomputeher.org/bch.html
    note: "Confirmed on official page (https://blackcomputeher.org/bch.html) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-06
      title: "(Ended) 2026 Leadership Intensive, November 6-8, Atlanta"
      url: https://blackcomputeher.org/
      city: Atlanta
next_event:
  date: 2027-01-30
  url: https://blackcomputeher.org/ceo.html
  title: "The CEO Series"
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: folkswhocode/awesome-diversity (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://blackcomputeher.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://blackcomputeher.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event, events_12m]
    verified_by: assistant
  - url: https://blackcomputeher.org/terms/
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://blackcomputeher.org/leadership/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://blackcomputeher.org/bch.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackcomputeher.org/ai-summit/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://blackcomputeher.org/membership.html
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
join_url: https://blackcomputeher.org/membership.html
newsletter_url: https://tinyurl.com/bchsignUP-now
---

# blackcomputeHER

## The spill

Filed from `registry/candidates.md` (US (online; Atlanta leadership intensive), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://blackcomputeher.org/bch.html), opened 2026-12-24): computing and tech leadership for Black women; virtual workshop 14 Nov 2026, "$25 standard · Free for members"; 2026 Leadership Intensive 6–8 Nov in Atlanta; a series of 4 virtual workshops from 30 Jan.

Additional notes from backfill:
- Conference is 'now held every two years', which has no frequency value, so irregular is recorded. '(Ended) Pivot Playbook Workshop, November 14, Virtual' has no year, so it is not counted. CEO Series dates are in 2027, outside the window. Membership opens to everyone in 2027; no membership price is shown. Banner says '$50 each' while the rates text says '$25 per workshop' early and '$50 per workshop' later; both amounts are recorded.
- Career stages (2026-12-29): blackcomputeHER says "tech careers, from early-career engineers and designers to executives." (`early-career`, `executive`). Source: https://blackcomputeher.org/leadership/
- Career stages (2026-12-29): blackcomputeHER says "for women in technical roles — senior individual contributors, staff and principal engineers, and engineering managers." (`senior`). Source: https://blackcomputeher.org/leadership/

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

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
