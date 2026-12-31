---
id: com-0269
type: community
name: "Women Defining AI (WDAI)"
url: https://www.womendefiningai.org/
org_type: nonprofit
regions: [US]
reach: national
cost_model: membership
cost_terms:
  refund_note: "Cancel membership at any time through account settings or by contacting the organization; access continues until the end of the current billing period."
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.linkedin.com/company/women-defining-ai/
  - https://www.twitter.com/womendefiningai
  - https://www.instagram.com/womendefiningai
event_platforms:
  - platform: Zeffy
    url: https://www.zeffy.com/en-US/donation-form/donate-to-enable-more-accessible-ai-learning-for-everyone
offers:
  - type: workshops
    claim: "Quarterly AI strategy sessions"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womendefiningai.org/
    note: "Confirmed on official page (https://www.womendefiningai.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Skills Share with Women Defining AI, Tue 17 Nov 2026, New York, co-hosted by Audacious AF ([Audacious AF event page](https://www.audaciousaf.com/events/women-defining-ai-skills-share-11-2026), opened) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womendefiningai.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womendefiningai.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womendefiningai.org/terms
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.womendefiningai.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.womendefiningai.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womendefiningai.org/membership
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womendefiningai.org/about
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
who_can_join: women-and-gender-diverse
price: 100
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.womendefiningai.org/): \"$ 100 / year\" (currency not explicitly labeled on page)."
join_url: https://www.womendefiningai.org/membership
---

# Women Defining AI (WDAI)

## The spill

Filed from `registry/candidates.md` (US (national, online; a New York skills share on 17 Nov 2026), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womendefiningai.org/) and [membership page](https://www.womendefiningai.org/membership), opened 2026-12-17 morning): "A nonprofit organization dedicated to educating the public on artificial intelligence and promoting inclusive technological advancement"; "A community of 1,000+ women in AI"; "Join 1,000+ women and nonbinary individuals mastering AI together." Three self-paced AI Foundations courses, workshops, Slack community, member directory. Annual membership "100" a year; Impact Insider "300" a year; a monthly plan is listed but its price did not show in the page text; 30-day money-back guarantee. "WDAI is a fully volunteer-run nonprofit." The Audacious AF event page calls it "a nonprofit organization" with "a global community of 2,300+ members". Tier question: volunteer-run (see digest). U: monthly price, location, dated upcoming events.

Additional notes from backfill:
- A testimonial says membership is "just $10/month"; testimonials are not used, and no price is stated elsewhere on the page, so no price is recorded.

Logo on file: `registry/logos/women-defining-ai-wdai.png`.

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

- From first-touch notes (unverified): monthly price, location, dated upcoming events.
