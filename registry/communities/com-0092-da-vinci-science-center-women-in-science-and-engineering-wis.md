---
id: com-0092
type: community
name: "Da Vinci Science Center — Women in Science & Engineering (WISE) Initiative"
url: https://www.davincisciencecenter.org/wise-initiative-3/
regions: [US-PA]
cities: [Allentown]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Nighttime in the Daytime Girl Scout Day — scout"
    kind: event-ticket
    amount: 34
    period: per-event
    includes: "patch, materials and exhibit admission; currency not stated"
    basis: claimed
  - name: "Nighttime in the Daytime Girl Scout Day — adult"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "currency not stated"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "Scout Day Programs: cancellation or transfer with a full refund minus the 25% non-refundable deposit up to 30 days before the program; 15–29 days before, 50% refund; 14 days or less, no refund; the centre must be notified at least two weeks in advance for a no-show refund. If the centre cancels, groups can transfer or receive a full refund."
  free_trial: not-stated
  expensable: not-stated
who_can_join: women-focused-open-to-all
career_stages: [student]
top_career_stage: student
sectors: [stem]
focus_areas: [engineering, science-research]
socials:
  - https://www.linkedin.com/showcase/women-in-science-and-engineering-wise-/
event_platforms:
  - platform: own-site
    url: https://www.davincisciencecenter.org/series/scout-programs/
offers:
  - type: conference
    claim: "WISE Forum"
    delivered: not-found
    schedule:
      frequency: annual
      session_length: "2.5 hours"
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.davincisciencecenter.org/wise-initiative-3/, https://www.davincisciencecenter.org/series/scout-programs/, https://www.davincisciencecenter.org/private-events/)."
  - type: networking-events
    claim: "WISE Network events"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.davincisciencecenter.org/wise-initiative-3/
    note: "Confirmed on official page (https://www.davincisciencecenter.org/wise-initiative-3/) on 2026-12-31."
events_12m:
  count: 4
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-11-18
      title: "2026 WISE Forum"
      url: https://www.davincisciencecenter.org/wise-initiative-3/wise-forum/
      city: Allentown
    - date: 2026-12-19
      title: "Girl Code"
      url: https://www.davincisciencecenter.org/scout-programs/scout-day-programs/
    - date: 2027-03-13
      title: "Nighttime in the Daytime Girl Scout Day"
      url: https://www.davincisciencecenter.org/event/nighttime-in-the-daytime-girl-scout-day/
      city: Allentown
    - date: 2027-04-10
      title: "Otter Craft Girl Scout Day"
      url: https://www.davincisciencecenter.org/series/scout-programs/
next_event:
  date: 2027-03-13
  city: Allentown
  url: https://www.davincisciencecenter.org/event/nighttime-in-the-daytime-girl-scout-day/
  title: "Nighttime in the Daytime Girl Scout Day"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Allentown girls coding and women technology event search; Da Vinci Science Center Girl Code program for Girl Scouts, 19 Dec 2026 (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.davincisciencecenter.org/wise-initiative-3/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.davincisciencecenter.org/series/scout-programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.davincisciencecenter.org/private-events/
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
join_url: https://www.davincisciencecenter.org/membership/
contact_url: https://www.davincisciencecenter.org/contact-us/
---

# Da Vinci Science Center — Women in Science & Engineering (WISE) Initiative

## The spill

Filed from `registry/candidates.md` (US (Allentown, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.davincisciencecenter.org/wise-initiative-3/), [page 2](https://www.davincisciencecenter.org/wise-initiative-3/wise-forum/), [page 3](https://www.davincisciencecenter.org/wise-initiative-3/wise-events/), [page 4](https://www.davincisciencecenter.org/series/scout-programs/), [page 5](https://www.davincisciencecenter.org/scout-programs/scout-day-programs/), [page 6](https://www.davincisciencecenter.org/event/nighttime-in-the-daytime-girl-scout-day/), opened 2026-12-31 morning): a Da Vinci Science Center initiative described as a supportive community of women employed in STEAM fields that also encourages girls. Runs the annual WISE Forum (18 Nov 2026), career connection field trips, WISE Network events for current and aspiring STEM professionals, and Girl Scout day programs. Girl Scout Nighttime in the Daytime day: 13 Mar 2027, $34 per scout and $20 per adult; Otter Craft Girl Scout Day: 10 Apr 2027. WISE Forum welcomes all genders. U: WISE Forum ticket price, whether the WISE Network charges fees. Program of Da Vinci Science Center; primary candidate (proposed).

Additional notes from backfill:
- Career stages: the WISE Forum is for high school and college students; the WISE Network is for current and aspiring STEM professionals. No dedicated manager or executive audience is stated.
- Girl Code on 2026-12-19 appears on Scout Day Programs for Girl Scouts; the Scout Programs series page lists upcoming events only.
- Other social accounts on the pages belong to Da Vinci Science Center as a whole and were not recorded.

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

- From first-touch notes (unverified): WISE Forum ticket price, whether the WISE Network charges fees.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
