---
id: com-0000
type: community
name: Example Collective (fictional)
aliases: [EXC]
url: https://example.org
org_type: nonprofit
founded: 2019
regions: [CA-AB]
cities: [Calgary, Edmonton]
reach: provincial-state
format: hybrid
cost_model: freemium
price: 60
currency: CAD
price_period: year
price_notes: "Free to join the online space; the paid tier adds the mentorship program"
who_can_join: women-and-gender-diverse
career_stages: [early-career, career-changer]
sectors: [tech]
focus_areas: [software-engineering, data-ai]
members_claimed: 2500
members_claimed_as_of: 2026-11-02
join_url: https://example.org/join
contact_url: https://example.org/contact
socials: [https://example.org/social]
offers:
  - type: mentorship
    claim: Free monthly mentorship circles in Calgary
    claimed_at: https://example.org/programs
    delivered: verified
    checked: 2026-11-02
    verified_by: curator
    evidence: https://example.org/events/circles
    note: Ran every month this year, sign-up opens a week before
  - type: job-board
    claim: Exclusive job board for members
    claimed_at: https://example.org/join
    delivered: partial
    checked: 2026-11-02
    verified_by: assistant
    evidence: https://example.org/jobs
    note: 3 postings, newest from 2024
  - type: online-community
    claim: Member Slack
    claimed_at: https://example.org/join
    delivered: members-only
    checked: 2026-11-02
    verified_by: assistant
    note: Behind the paid tier, couldn't check activity from outside
status: active
last_verified: 2026-11-02
last_verified_by: curator
added: 2026-11-01
found_via: directory-or-list
found_via_note: A published list of Alberta tech communities
curator_relationship: none
sources:
  - url: https://example.org/about
    kind: official-site
    accessed: 2026-11-02
    supports: [founded, members_claimed, org_type]
    verified_by: assistant
  - url: https://example.org/programs
    kind: official-site
    accessed: 2026-11-02
    supports: [offers, cost_model, price]
    verified_by: curator
---

# Example Collective (fictional)

> This is a made-up community that shows what a finished record looks like. It isn't real, and the validator keeps it out of the registry and the exports.

## The spill

OMG, okay. So there's this collective in Calgary and they do free monthly mentorship circles?? And they actually happen. Every single month this year, and sign-up opens a week before, so set a reminder.

Now, the job board. Girl, their join page says "exclusive job board." I checked. It has three postings, and the newest is from 2024. So join for the circles, not the jobs.

Their fall mixer? Sold out the day after tickets opened, and they posted a recap with photos, so it really happened. The Slack is behind the paid tier, though, so I can't tell you yet if it's buzzing or a ghost town. Still checking on that one.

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
- Is the Slack active? Needs someone on the paid tier to look.
- The 2,500 members figure is their own claim, with no breakdown by city.
