---
id: com-0129
type: community
name: "Harrisburg Women Leaders Association"
url: https://harrisburgwomenleaders.org/index.html
org_type: chapter
regions: [US-PA]
reach: local
format: hybrid
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Professional Membership"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Sale price; regular price $399/year; 12 months of WomenRising and HerWealth events, recordings, networking and library; currency not stated"
    basis: claimed
  - name: "Featured Membership"
    kind: dues-tier
    amount: 495
    period: year
    includes: "Professional benefits plus added visibility in the member directory; currency not stated"
    basis: claimed
  - name: "Events-Only & Supporters"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Events only, 12 monthly sessions; currency not stated"
    basis: claimed
  - name: "WomenRising single conference"
    kind: event-ticket
    amount: 99
    period: per-event
    includes: "Usual price; the homepage offered first-time guests a name-your-price ticket; currency not stated"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "Full refund for any reason within 30 days of joining; cancel with the self-serve Cancel or Refund link, which leads to an auto-renew cancellation page, or use chat during business hours."
  free_trial: not-stated
  expensable: stated
event_platforms:
  - platform: own-site
    url: https://harrisburgwomenleaders.org/schedule.html
offers:
  - type: workshops
    claim: "Women Rising and monthly chapter sessions"
    delivered: unchecked
    schedule:
      frequency: monthly
  - type: networking-events
    claim: "Harrisburg Women Rising Winter 2027"
    delivered: unchecked
    schedule:
      frequency: not-stated
      session_length: "3 hours"
next_event:
  date: 2027-01-20
  url: https://harrisburgwomenleaders.org/index.html
  title: "Harrisburg Women Rising Winter 2027"
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Harrisburg women in tech event search; Harrisburg Women Rising (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://harrisburgwomenleaders.org/index.html
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Harrisburg Women Leaders Association

## The spill

Filed from `registry/candidates.md` (US (Harrisburg and Capital Region, PA; virtual), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [homepage](https://harrisburgwomenleaders.org/index.html), [schedule page](https://harrisburgwomenleaders.org/schedule.html) and [FAQ page](https://harrisburgwomenleaders.org/questions.html), opened 2026-12-30 morning): the Harrisburg chapter of the Women Leaders Association; likely chapter of Women Leaders Association. Monthly virtual sessions, WomenRising half-day conferences on Zoom, HerWealth series, recordings and member networking. Professional Membership $199/year (sale; regular $399/year), Featured Membership $495/year. Next: Harrisburg Women Rising Winter 2027, 20 Jan 2027, virtual. The chapter has a volunteer chapter coordinator; Executive Summits manages overall planning for the association. U: whether the chapter as a whole is volunteer-run. Primary candidate (proposed), tier for Zoe to confirm.

Additional notes from backfill:
- The homepage says most employers reimburse Women Rising as a professional development expense and provides a receipt. The pages show an "Activate Trial" button but the trial terms were not read.
- Speakers are described as executives; the chapter pages read do not limit membership to executives or managers.
- The official Facebook link leads to https://facebook.com/thewomenleadersassociation/, the parent association's account, so it was not recorded for this chapter. Conferences are held on Zoom.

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

- Left unverified on 2026-12-31: official site (https://harrisburgwomenleaders.org/index.html) is JS-rendered and returned no readable text without a browser.
- From first-touch notes (unverified): whether the chapter as a whole is volunteer-run.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
