---
id: com-0241
type: community
name: "United Way of the Greater Lehigh Valley — Women United"
url: https://www.unitedwayglv.org/women-united/
regions: [US-PA]
cities: [Tatamy]
reach: provincial-state
format: in-person
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Women United membership"
    kind: dues-tier
    amount: 1000
    period: year
    includes: "minimum annual contribution; currency not stated"
    basis: claimed
  - name: Step-Up
    kind: dues-tier
    amount: 500
    period: one-time
    includes: "initial pledge, with commitment to reach $1,000 over three years; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
socials:
  - https://www.facebook.com/groups/87170046220/
event_platforms:
  - platform: own-site
    url: https://www.unitedwayglv.org/events/women-united-annual-event/
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.unitedwayglv.org/events/women-united-annual-event/
    note: "Mentioned briefly on https://www.unitedwayglv.org/events/women-united-annual-event/ on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.unitedwayglv.org/women-united/
    note: "Confirmed on official page (https://www.unitedwayglv.org/women-united/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-10-14
      title: "Women United Annual Event"
      url: https://www.unitedwayglv.org/events/women-united-annual-event/
      city: Tatamy
outcomes_claimed:
  - claim: "Nearly 100 guests attended the 2026 annual fall meeting"
    kind: other
    as_of: 2026-12-31
    claimed_at: https://www.unitedwayglv.org/women-united/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lehigh Valley Women United events search; Women United Annual Event, 14 Oct 2026 (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.unitedwayglv.org/women-united/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://www.unitedwayglv.org/events/women-united-annual-event/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.unitedwayglv.org/upcoming-events/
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
org_type: nonprofit
contact_url: https://www.unitedwayglv.org/contact/
---

# United Way of the Greater Lehigh Valley — Women United

## The spill

Filed from `registry/candidates.md` (US (Lehigh Valley, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://www.unitedwayglv.org/women-united/), [page 2](https://www.unitedwayglv.org/events/women-united-annual-event/), opened 2026-12-31 morning): a women's philanthropic group of United Way of the Greater Lehigh Valley, which co-presents the Lehigh Valley Women’s Summit. Members connect with business and community leaders at exclusive events, serve on committees and volunteer. Membership is a minimum annual contribution of $1,000; a Step-Up option starts with a $500 pledge and a commitment to reach $1,000 over three years. Smaller gifts make donors Friends of Women United. Annual Event 14 Oct 2026 in Tatamy. U: cancellation or pledge-change terms. Program of United Way of the Greater Lehigh Valley; primary candidate (proposed), scope for Zoe to confirm.

Additional notes from backfill:
- Other social accounts on the pages belong to United Way of the Greater Lehigh Valley as a whole and were not recorded. The recorded Facebook group is linked on the page as Women United Facebook Group.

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

- From first-touch notes (unverified): cancellation or pledge-change terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
