---
id: com-0251
type: community
name: "Wednesday Women"
url: https://www.wednesdaywomen.org/
regions: [US-GA, US-IN, US-TX]
cities: ["Indianapolis and Dallas", "New York link unverified"]
reach: local
format: hybrid
cost_model: unverified
cost_terms:
  refund_note: "Cancel by emailing the organization at least 10 days before the renewal date; late cancellations are not refunded."
career_stages: [executive]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/wednesday-women/
event_platforms:
  - platform: own-site
    url: https://www.wednesdaywomen.org/events
  - platform: own-site
    url: https://www.wednesdaywomen.org/events/past-events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wednesdaywomen.org/events
    note: "Confirmed on official page (https://www.wednesdaywomen.org/events) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Westchester women business networking search; the Luma event Thursday Women of Westchester (Dobbs Ferry) says it is \"borrowing the format from Wednesday Women\" (found 2026-12-21; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wednesdaywomen.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/terms-of-service
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wednesdaywomen.org/events/past-events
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
join_url: https://www.wednesdaywomen.org/membership
newsletter_url: https://www.wednesdaywomen.org/subscribe
---

# Wednesday Women

## The spill

Filed from `registry/candidates.md` (US (multi-city: events listed in Atlanta, Indianapolis and Dallas, plus online; New York link unverified), found 2026-12-21) during the December 2026 candidate clean-up.

V (official [homepage](https://www.wednesdaywomen.org/), [membership](https://www.wednesdaywomen.org/membership) and [events](https://www.wednesdaywomen.org/events) pages, opened 2026-12-21 morning through the page reader): "a membership designed for executive women who are so much more than their title." Executive Membership "For women with VP+ level experience (or equivalent)"; "You'll get a lot of value for $1,475/year (paid annually or in quarterly installments of $400)"; applicants are reviewed and the group is capped; private member platform and strategy call. Upcoming: Coffee and Conversation in Atlanta, Dec 17, 2026; December 2026 Indianapolis Coffee, Dec 23, 2026; online sessions Jan 5 and Jan 20, 2027; Coffee & Conversation in Dallas, Jan 13, 2027. U: where it is based, New York events. Borderline: paid executive membership network (open question from earlier digests).

Additional notes from backfill:
- Page describes dinners, coffee gatherings and online conversations, and a weekly spotlight; no prices or dated events shown.
- Career stages (2026-12-29): Wednesday Women says "Wednesday Women was built by and for busy executive women to get the support and visibility they deserve." (`executive`). Source: https://www.wednesdaywomen.org/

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

- From first-touch notes (unverified): where it is based, New York events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA, US-IN, US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
