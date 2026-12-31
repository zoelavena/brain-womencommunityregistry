---
id: com-0304
type: community
name: "York County Economic Alliance — Women’s Business Center Organization (WBCO)"
url: https://www.yceapa.org/events/wbco-athena/
regions: [US-PA]
cities: [York]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "WBCO Membership"
    kind: dues-tier
    amount: 300
    period: year
    includes: "January–December 2026; luncheons, networking and mentorship; currency not stated"
    basis: claimed
  - name: "WBCO prorated membership"
    kind: dues-tier
    amount: 150
    period: one-time
    includes: "September–December 2026; currency not stated"
    basis: claimed
  - name: "Non-WBCO member luncheon"
    kind: event-ticket
    amount: 40
    period: per-event
    includes: "currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selective: not-stated
event_platforms:
  - platform: own-site
    url: http://business.ycea-pa.org/events/mc/34-33-12-31-32-28-36-30-42-29-35-39-45?q=wbco&c=&Lookahead=360%C2%A0
offers:
  - type: networking-events
    claim: "Educational Lunches"
    delivered: members-only
    schedule:
      frequency: monthly
      session_length: "90 minutes"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.yceapa.org/events/wbco-athena/
    note: "Confirmed on official page (https://www.yceapa.org/events/wbco-athena/) on 2026-12-31, gated behind membership/portal."
  - type: mentorship
    claim: "Mentorship Program"
    delivered: verified
    program_structure:
      cohort_size: 10
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.yceapa.org/events/wbco-athena/
    note: "Confirmed on official page (https://www.yceapa.org/events/wbco-athena/) on 2026-12-31."
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: York chamber women event search; Regional Women's Business Mixer on the Green, 23 Sep 2026; also in the pawomenleaders.org directory (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.yceapa.org/events/wbco-athena/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.yceapa.org/events/member-ribbon-cuttings/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.yceapa.org/who-we-are/join-our-team/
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
join_url: https://www.yceapa.org/who-we-are/join-our-team/
---

# York County Economic Alliance — Women’s Business Center Organization (WBCO)

## The spill

Filed from `registry/candidates.md` (US (York, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.yceapa.org/events/wbco-athena/), [page 2](https://www.yceapa.org/wbco-membership-application/), opened 2026-12-31 morning): a program of the York County Economic Alliance providing professional development, education, advocacy and mentorship to women in business. Monthly educational luncheons on the second Tuesday; membership $300 per person for January–December 2026, prorated $150 for September–December 2026; non-members $40 per luncheon. Also offers a mentorship program and points to woman-owned business grants. YCEA says membership is over 100 women. The pages read do not say it receives SBA funding. U: 2027 membership price, cancellation terms. Primary candidate (proposed).

Additional notes from backfill:
- The two official pages describe different luncheon seasons: September through May on the main page, and January–June and October–December on the membership application.
- The first mentoring cohort, with 10 participants, launched in an unspecified year.
- No dated upcoming WBCO events were found on the YCEA pages that loaded; the business.ycea-pa.org event pages returned a browser challenge.
- Social accounts on the pages belong to the host organization as a whole and were not recorded as accounts of this program.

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

- From first-touch notes (unverified): 2027 membership price, cancellation terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
