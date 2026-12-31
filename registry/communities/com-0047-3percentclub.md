---
id: com-0047
type: community
name: 3percentclub
url: https://www.3percentclub.org/
org_type: nonprofit
regions: [US-NY]
cities: ["New York City: Manhattan", Brooklyn, Queens]
format: hybrid
cost_model: free
price_tiers:
  - name: "AI classes"
    kind: program-fee
    amount: 0
    includes: "Free, hands-on AI classes in NYC and online"
    basis: claimed
who_can_join: women-focused-open-to-all
career_stages: [student, career-changer]
top_career_stage: student
audience_focus: [black-women]
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.instagram.com/3pctclub
  - https://www.linkedin.com/company/3percentclub/
  - https://discord.gg/xaSmPpAPcp
event_platforms:
  - platform: own-site
    url: https://www.3percentclub.org/calendar
  - platform: own-site
    url: https://www.3percentclub.org/events
  - platform: Luma
    url: https://luma.com/3percentclub
  - platform: Luma
    url: https://luma.com/9971y3ja
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.3percentclub.org/
    note: "Confirmed on official page (https://www.3percentclub.org/) on 2026-12-31."
  - type: courses-training
    claim: "Structured training, courses or camps described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.3percentclub.org/
    note: "Confirmed on official page (https://www.3percentclub.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: named as a community host of the Women in AI Holiday Party, Thu 17 Dec 2026 (aggregator listing of the Luma event); its founder is a host on the Luma page (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.3percentclub.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.3percentclub.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.3percentclub.org/calendar
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.3percentclub.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.3percentclub.org/programs
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.3percentclub.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.3percentclub.org/calendar
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.3percentclub.org/events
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
contact_url: https://www.3percentclub.org/contact
---

# 3percentclub

## The spill

Filed from `registry/candidates.md` (US (New York City: Manhattan, Brooklyn, Queens; online), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://www.3percentclub.org/), [programs](https://www.3percentclub.org/programs) and [about](https://www.3percentclub.org/about), opened 2026-12-17 morning): "a Black women-led nonprofit teaching free, hands-on AI classes in NYC and online. Over 65% of our fall fellows were women."; "Open to everyone · In person or on Zoom". Winter 2027 AI Architect Fellowship, 25 Jan – 7 Mar 2027, "100% free", hybrid NYC and Zoom, three tracks. Upcoming community workshops in January and February 2027 (Luma RSVPs). Past: Spooky Civic AI Hackathon, 23–25 Oct 2026. Says "2,000+" builders in its community. Open to all and Black women-led, so the 2026-12-10 open-to-all rule applies; whether it centres women is a question (see digest). U: whether it calls itself a community of women.

Additional notes from backfill:
- Winter 2027 AI Fellowship is named; no dates shown. Hackathon recap is from October 2026, without an event date.
- Career stages (2026-12-29): 3percentclub says "Good for: career changers, people in non-tech jobs, community leaders, students." (`student`, `career-changer`). Source: https://www.3percentclub.org/programs

Logo on file: `registry/logos/3percentclub-icon.svg`.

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

- From first-touch notes (unverified): whether it calls itself a community of women.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
