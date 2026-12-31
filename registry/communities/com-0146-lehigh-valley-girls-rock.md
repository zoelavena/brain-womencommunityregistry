---
id: com-0146
type: community
name: "Lehigh Valley Girls Rock"
url: https://www.lvgirlsrock.org/
org_type: registered-charity
regions: [US-PA]
cities: [Bethlehem]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [stem]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/lvgirlsrock
  - https://www.instagram.com/lvgirlsrock
event_platforms:
  - platform: own-site
    url: https://www.lvgirlsrock.org/events
offers:
  - type: courses-training
    claim: "Get LOUD Camp"
    delivered: verified
    schedule:
      frequency: annual
      session_length: "1 week"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.lvgirlsrock.org/who-we-are
    note: "Confirmed on official page (https://www.lvgirlsrock.org/who-we-are) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-07-13
      title: "Get LOUD Camp 2026 (July 13–18, 2026)"
      url: https://www.lvgirlsrock.org/getloudcamp
      city: Bethlehem
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lehigh Valley girls programs search; Band Factory Showcase ([ArtsQuest listing](https://www.artsquest.org/event/lehigh-valley-girls-rock-presents-band-factory-showcase/)) (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.lvgirlsrock.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.lvgirlsrock.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.lvgirlsrock.org/workshops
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
contact_url: https://www.lvgirlsrock.org/contact
---

# Lehigh Valley Girls Rock

## The spill

Filed from `registry/candidates.md` (US (Lehigh Valley, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.lvgirlsrock.org/), [page 2](https://www.lvgirlsrock.org/getloudcamp), [page 3](https://www.lvgirlsrock.org/faqs), opened 2026-12-31 morning): a 501(c)(3) nonprofit empowering cisgender girls and women and nonbinary and transgender people through music and art. Its week-long Get LOUD Camp is for girls and nonbinary and transgender youth ages 10–17; the 2026 camp was 13–18 Jul 2026 in Bethlehem. Also runs a weekend camp for adults 18+, Band Factory, after-school programs, lessons and community workshops. A member of the Girls Rock Camp Alliance, with its own site and programs. U: camp costs, cancellation terms, 2027 dates. Focuses on music and art rather than STEM; primary candidate (proposed) as a program for girls, for Zoe to confirm. Not stated as volunteer-run, though camps use volunteers.

Additional notes from backfill:
- Costs are not published on the pages read; the camp is not recorded as free.

Logo on file: `registry/logos/lehigh-valley-girls-rock.png`.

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

- From first-touch notes (unverified): camp costs, cancellation terms, 2027 dates.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
