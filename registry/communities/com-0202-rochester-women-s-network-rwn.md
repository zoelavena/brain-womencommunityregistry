---
id: com-0202
type: community
name: "Rochester Women's Network (RWN)"
url: https://rwn.org/
regions: [US-NY]
cities: [Rochester, Fairport]
reach: local
format: in-person
cost_model: membership
price_tiers:
  - name: Networker
    kind: dues-tier
    amount: 150
    period: year
    includes: "'$150 Annually'; currency not stated; Monthly No Fee Networking, Special Interest Groups, member directory"
    basis: claimed
  - name: "Networker monthly installments"
    kind: dues-tier
    amount: 13.95
    period: month
    includes: "'Pay $13.95 monthly for one year'; currency not stated; 'cannot be canceled mid-year'"
    basis: claimed
  - name: Supporter
    kind: dues-tier
    amount: 250
    period: year
    includes: "'$250 Annually'; currency not stated"
    basis: claimed
  - name: Promoter
    kind: dues-tier
    amount: 400
    period: year
    includes: "'$400 Annually'; currency not stated; complimentary Networker membership for a friend"
    basis: claimed
  - name: "Corporate Partner"
    kind: dues-tier
    amount: 600
    period: year
    includes: "'$600 Annually'; currency not stated; additional company members $100"
    basis: claimed
  - name: "April Meet & Mingle guest ticket"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "'Free for RWN members, $15 for guests'; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "Installment membership 'cannot be canceled mid-year.'"
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/rochesterwomensnetwork
  - "https://www.linkedin.com/company/rochester-women's-network/"
  - https://www.twitter.com/RwnSocial
  - https://www.instagram.com/rochesterwomensnetwork
event_platforms:
  - platform: own-site
    url: https://rwn.org/events/march-explore-more-meet-mingle-2/
  - platform: own-site
    url: https://rwn.org/events/april-meet-mingle/
offers:
  - type: networking-events
    claim: "Monthly No Fee Networking"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://rwn.org/
    note: "Confirmed on official page (https://rwn.org/) on 2026-12-31."
events_12m:
  count: 5
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-03-18
      title: "March Explore & More/Meet & Mingle"
      url: https://rwn.org/events/march-explore-more-meet-mingle-2/
      city: Rochester
    - date: 2026-04-14
      title: "April Meet & Mingle"
      url: https://rwn.org/events/april-meet-mingle/
      city: Fairport
    - date: 2026-04-01
      title: "Lunch Bunch (SIG)"
      url: https://rwn.org/events/lunch-bunch/
    - date: 2026-09-11
      title: "Inspire and Empower SIG"
      url: https://rwn.org/events/inspire-empower/
    - date: 2026-09-18
      title: "Leadership from Within SIG"
      url: https://rwn.org/events/leading-from-within/
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: albanywomenleaders.org New York directory (opened) (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rwn.org/
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://rwn.org/events/march-explore-more-meet-mingle-2/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://rwn.org/events/april-meet-mingle/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://rwn.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://rwn.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rwn.org/events/march-explore-more-meet-mingle-2/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://rwn.org/events/april-meet-mingle/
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
join_url: https://rwn.org/membership/membership-levels-benefits/
contact_url: https://rwn.org/contact/
newsletter_url: https://rwn.org/forms/sig-central-submission-form/
---

# Rochester Women's Network (RWN)

## The spill

Filed from `registry/candidates.md` (US (Rochester, NY), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [homepage](https://rwn.org/), [March event page](https://rwn.org/events/march-explore-more-meet-mingle-2/), [April Meet & Mingle](https://rwn.org/events/april-meet-mingle/) and SIG pages, opened 2026-12-26 morning): "Rochester's preeminent networking organization for professional women!" Mission: "To enhance the professional lives of our members by affording them opportunities to support, empower, and inspire each other through trusted business connections and authentic relationships." Offers: Monthly No Fee Networking, Special Interest Groups (member only), referral group SIG, committees, leadership opportunities, member directory, private Facebook group. Membership: Networker $150 annually (or $13.95 monthly for one year, "cannot be canceled mid-year"), Supporter $250, Promoter $400, Corporate Partner $600 (additional company members $100). April Meet & Mingle, April 14, 2026: "Free for RWN members, $15 for guests". March Explore & More/Meet & Mingle, March 18, 2026. U: December 2026 Jingle Mingle (seen in search only).

Additional notes from backfill:
- SIG pages show repeating events; only the dated occurrence on each page is counted. The events list on Neon is script-rendered and showed no events to plain fetch.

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

- From first-touch notes (unverified): December 2026 Jingle Mingle (seen in search only).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
