---
id: com-0265
type: community
name: "WISDOM (Women In Science Demonstrating Outstanding Merits)"
url: https://www.womenin.science/
org_type: registered-charity
regions: [US-PA]
reach: provincial-state
cost_model: paid
price_tiers:
  - name: "Student attendance, Connecting our Talents"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "WISDOM Industry Professional"
    kind: event-ticket
    amount: 75
    period: per-event
    includes: "ticket only; currency not stated"
    basis: claimed
  - name: "WISDOM Advocate"
    kind: event-ticket
    amount: 100
    period: per-event
    includes: "sponsorship; currency not stated"
    basis: claimed
  - name: "WISDOM Champion"
    kind: event-ticket
    amount: 500
    period: per-event
    includes: "sponsorship; currency not stated"
    basis: claimed
  - name: "WISDOM Ambassador"
    kind: event-ticket
    amount: 1000
    period: per-event
    includes: "sponsorship; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages: [student, career-changer]
top_career_stage: student
sectors: [stem]
focus_areas: [science-research]
socials:
  - https://www.instagram.com/women_in_science/
  - https://www.facebook.com/womenindotscience
  - https://www.linkedin.com/company/womenindotscience/
  - https://www.youtube.com/channel/UCu73Ud9Rnev4qt8dUp50zdw
event_platforms:
  - platform: own-site
    url: https://www.womenin.science/women-in-stem/
offers:
  - type: networking-events
    claim: "Connecting our Talents Women in STEM"
    delivered: verified
    schedule:
      session_length: "6 hours"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenin.science/women-in-stem/
    note: "Confirmed on official page (https://www.womenin.science/women-in-stem/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-10-08
      title: "Connecting our Talents Women in STEM"
      url: https://www.womenin.science/women-in-stem/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lehigh Valley women in technology networking event search; Connecting our Talents Women in STEM, 8 Oct 2026 ([Lehigh University calendar](https://eventscalendar.lehigh.edu/event/wisdom-connecting-our-talents-women-in-stem-in-our-ai-era)) (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenin.science/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenin.science/women-in-stem/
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
format: online
---

# WISDOM (Women In Science Demonstrating Outstanding Merits)

## The spill

Filed from `registry/candidates.md` (US (Lehigh Valley, PA; online), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.womenin.science/), [page 2](https://www.womenin.science/women-in-stem/), [page 3](https://www.womenin.science/share/), [page 4](https://www.womenin.science/include/), opened 2026-12-31 morning): a 501(c)(3) nonprofit that calls itself a community of women in science exploring careers outside academia. Members share their stories; industry organizations can send job openings, internships, mentorships and scholarships for WISDOM to share. Its Connecting our Talents Women in STEM day on 8 Oct 2026 at Lehigh University, was free for female undergraduate and graduate students; industry professional ticket $75, sponsorships $100, $500 and $1,000. It is an independent nonprofit holding an event at the university. U: membership cost, current activity of the opportunity listings, cancellation terms. Not stated as volunteer-run. Primary candidate (proposed).

Additional notes from backfill:
- Career stages: the event page addresses female undergraduate and graduate students; the homepage supports women transitioning from academia to industry. No senior or manager-specific audience is stated.
- The homepage footer shows © 2021, but the event page documents activity in October 2026.

Logo on file: `registry/logos/wisdom-women-in-science-demonstrating-outstanding-merits.svg, wisdom-women-in-science-demonstrating-outstanding-merits-icon.svg`.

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

- From first-touch notes (unverified): membership cost, current activity of the opportunity listings, cancellation terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
