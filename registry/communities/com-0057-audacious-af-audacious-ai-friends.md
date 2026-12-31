---
id: com-0057
type: community
name: "Audacious AF (Audacious AI Friends)"
url: https://www.audaciousaf.com/
regions: [US-NY]
cities: ["New York", "New York City"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/audacious.af
  - https://www.linkedin.com/company/audacious-af/
event_platforms:
  - platform: own-site
    url: https://www.audaciousaf.com/events
  - platform: Luma
    url: https://luma.com/audaciousaf
  - platform: Luma
    url: https://luma.com/user/audaciousaf
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.audaciousaf.com/
    note: "Confirmed on official page (https://www.audaciousaf.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.audaciousaf.com/
    note: "Confirmed on official page (https://www.audaciousaf.com/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: members-only
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.audaciousaf.com/join
    note: "Confirmed on official page (https://www.audaciousaf.com/join) on 2026-12-31, gated behind membership/portal."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  city: "New York"
  url: https://luma.com/audacious-wuz3
  title: "January New Member Kick Off"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: New York women in tech events search; Ctrl + Art + Celebrate: Women in AI Holiday Party at LUMAS Gallery, Thu 17 Dec 2026, 6:30–8:30pm, SoHo, organized by Audacious AF, co-hosted with about ten women-in-AI communities ([Luma page](https://luma.com/womeninai-holidayparty), opened); also Build with AI Meetup, Tue 12 Jan 2027 (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.audaciousaf.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.audaciousaf.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/audacious-wuz3
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/audaciousaf
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.audaciousaf.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.audaciousaf.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.audaciousaf.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/audaciousaf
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
join_url: https://www.audaciousaf.com/join
---

# Audacious AF (Audacious AI Friends)

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://www.audaciousaf.com/), [community page](https://www.audaciousaf.com/community), [membership page](https://www.audaciousaf.com/join), and its own event pages for the [holiday party](https://www.audaciousaf.com/events/women-in-ai-holiday-party-12-2026) and the [January meetup](https://www.audaciousaf.com/events/build-with-ai-meetup-01-2027), opened 2026-12-17 morning): "An in-person NYC community for women leaders to learn and build with AI together"; "NEW YORK CITY • EST 2026"; small hands-on workshops, salon-style discussions and meetups. Says "150+ IRL members", "1,300+ community members" and "20+ events held since June 2026". Membership: founding membership "$249 / quarter", "Founding applications are closed", join the waitlist; members get a monthly members salon, two to four small workshops a month, coworking days, a members-only Slack, 1:1 member matching and tool credits. Holiday party $65 on its own page ($55 on the aggregator Superpower Daily); January Build with AI Meetup free. Co-hosted a free Skills Share with Women Defining AI on 17 Nov 2026. U: membership price after the founding cohort, legal form.

Additional notes from backfill:
- Page describes small workshops, salons and meetups in NYC and membership; no prices or dated events shown.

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

- From first-touch notes (unverified): membership price after the founding cohort, legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
