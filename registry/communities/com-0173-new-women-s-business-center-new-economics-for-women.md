---
id: com-0173
type: community
name: "NEW Women's Business Center (New Economics for Women)"
url: https://www.new-wbc.org/
regions: [US]
reach: provincial-state
cost_model: free
price_tiers:
  - name: "Remote webinars and on-demand courses"
    kind: program-fee
    amount: 0
    includes: "Free remote webinars and registrations for on-demand courses for members"
    basis: claimed
sectors: [cross-industry]
offers:
  - type: courses-training
    claim: "On-demand courses"
    delivered: unchecked
    schedule:
      frequency: on-demand
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles women's business center search (search excerpt only) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.new-wbc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# NEW Women's Business Center (New Economics for Women)

## The spill

Filed from `registry/candidates.md` (US (Los Angeles County: Reseda and South Gate), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [about page](https://www.new-wbc.org/about-us/), opened in a browser 2026-12-15 after a 403 on plain fetch): "NEW Women's Business Center (NEW-WBC)", run by New Economics for Women; "Funded in part through a Cooperative Agreement with the U.S. Small Business Administration."; "workshops, one-on-one consultations, and valuable resources", "a 1-on-1 appointment" and "the 'On the Road Program'"; "headquarters in Reseda and a second location in South Gate", serving "communities and organizations across Los Angeles County"; upcoming workshops listed for 15 and 16 Dec 2026, some in Spanish. SBA-funded women's business centre, primary. U: cost. Was a lead earlier this run; now a candidate. **Duplicate:** the same organization already has a row from 2026-12-12 ("NEW Women's Business Center (NEW-WBC)", US section), which gives its headquarters as Van Nuys; that row was not edited.

Additional notes from backfill:
- Same site as the earlier row "NEW Women's Business Center (NEW-WBC)". Upcoming events listed are in January 2027, outside the events window.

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): cost.
