---
id: com-0052
type: community
name: "AI Snack Club"
url: https://aisnackclub.com/
regions: [US-CA]
cities: ["San Francisco", "IRL meetups incl. Oakland"]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: "Yearly Membership"
    kind: dues-tier
    amount: 216
    period: year
    includes: "Shown with '20% off yearly' at $172.80/year; 14-day free trial; currency not stated"
    basis: claimed
  - name: "Monthly Membership"
    kind: dues-tier
    amount: 18
    period: month
    includes: "7-day free trial; currency not stated"
    basis: claimed
  - name: "I Can Expense This"
    kind: dues-tier
    amount: 500
    period: year
    includes: "For company Learning & Development budgets; 14-day free trial; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: "yes"
  expensable: stated
  refund_note: "Cancel anytime before the next billing cycle."
sectors: [tech]
focus_areas: [data-ai, tech-entrepreneurship, tech-leadership]
socials:
  - https://www.instagram.com/aisnackclub
  - https://aisnackbites.substack.com/
  - https://www.linkedin.com/company/aisnackclub/
  - https://aisnackclub.substack.com/
event_platforms:
  - platform: Luma
    url: https://luma.com/aisnackclub
offers:
  - type: workshops
    claim: "Weekly Bites live sessions (45-60 min)"
    delivered: verified
    schedule:
      frequency: weekly
      session_length: "45-60 min"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aisnackclub.com/
    note: "Confirmed on official page (https://aisnackclub.com/) on 2026-12-31."
  - type: peer-circles
    claim: "Monthly Cohorts"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aisnackclub.com/
    note: "Confirmed on official page (https://aisnackclub.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-08
  url: https://luma.com/aisnack-308g
  title: "Monthly AI Ethics Round Table Discussion"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Oakland women's events search; AI Snack Club: Bay Area Food Bank Volunteer, Fri 11 Dec 2026, Oakland (aggregator, not opened); Coffee & Matcha Meetup, East Bay (Luma, search only) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://aisnackclub.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://aisnackclub.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, cost_terms]
    verified_by: assistant
  - url: https://luma.com/aisnackclub
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://aisnackclub.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://aisnackclub.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/aisnackclub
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
newsletter_url: https://aisnackbites.substack.com/
---

# AI Snack Club

## The spill

Filed from `registry/candidates.md` (US (San Francisco; online, IRL meetups incl. Oakland), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://aisnackclub.com/), opened 2026-12-11 morning): "The AI community for women"; weekly 45–60 min "Bites" sessions, monthly small-group cohorts, recorded programs, "A private Slack" plus "in-real-life meet ups in major cities", tool discounts and a job board. Yearly membership listed at $216.00, "20% off yearly $172.80/year", 14-day free trial; an "I Can Expense This" tier at $500.00/year. Founder-led ("a full-time founder building AI Snack Club in San Francisco"): a company whose product is the community. U: member count, monthly price.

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

- From first-touch notes (unverified): member count, monthly price.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
