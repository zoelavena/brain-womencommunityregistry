---
id: com-0077
type: community
name: "BW NICE (Business Women Networking Involving Charity & Education)"
url: https://bwnice.org/
regions: [US-NJ, US-PA]
format: in-person
cost_model: membership
price_tiers:
  - name: "Individual Annual Membership, annual payment"
    kind: dues-tier
    amount: 200
    period: year
    includes: "'Pay Annually – one payment of $200'; currency not stated"
    basis: claimed
  - name: "Individual Annual Membership, quarterly payments"
    kind: dues-tier
    amount: 55
    includes: "'four payments of $55 for a total of $220'; billed per quarter; price_period has no quarter value; currency not stated"
    basis: claimed
  - name: "Individual Annual Membership, monthly payments"
    kind: dues-tier
    amount: 20
    period: month
    includes: "'12 payments of $20 for a total of $240'; currency not stated"
    basis: claimed
  - name: "Corporate Annual Membership"
    kind: dues-tier
    amount: 525
    period: year
    includes: "'$525 and includes 3 employees from your organization'; currency not stated"
    basis: claimed
  - name: "Non-member guest speaker fee"
    kind: add-on
    amount: 250
    period: per-event
    includes: "non-members 'May be a guest speaker, but will incur a $250 Speaking Fee, which includes breakfast for two and a vendor table.'"
    basis: claimed
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: open
  asks_for: "Membership Registration Form; non-members may attend two chapter meetings before joining"
socials:
  - https://www.facebook.com/businesswomennetworkingllc
  - https://www.twitter.com/bwnicellc
  - https://www.instagram.com/bwnicellc
  - https://www.linkedin.com/company/bw-nice/
  - https://open.spotify.com/show/0tG8kBrfZzxoFzLgGT2PQI
event_platforms:
  - platform: own-site
    url: https://bwnice.org/calendar/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://bwnice.org/bw-nice-mentor-program/
    note: "Confirmed on official page (https://bwnice.org/bw-nice-mentor-program/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://bwnice.org/
    note: "Confirmed on official page (https://bwnice.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed under Clinton / New Jersey (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://bwnice.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://bwnice.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://bwnice.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://bwnice.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bwnice.org/red-shoe-event-hunterdon-county-red-shoe-event-2/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bwnice.org/manage-account/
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
join_url: https://bwnice.org/how-to-join-2-2-2/
contact_url: https://bwnice.org/contact/
---

# BW NICE (Business Women Networking Involving Charity & Education)

## The spill

Filed from `registry/candidates.md` (US (New Jersey and eastern Pennsylvania; chapters), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [homepage](https://bwnice.org/) and [How to Join](https://bwnice.org/how-to-join-2-2-2/), opened 2026-12-27 morning): "Business Networking, Education & Domestic Violence Awareness"; "a female empowerment organization"; "We see value in the balance of business networking and charitable outreach." Homepage lists chapters in New Jersey counties and in Pennsylvania and New York, each supporting a local domestic-violence charity, with Red Shoe charity events (for example October 8, 2026 and November 12, 2026). Corporate Mentor Program. Membership: individual annual fee $200 (or four payments of $55, or 12 payments of $20); corporate $525 for 3 employees; non-members "May attend two BW NICE Chapter meetings of their choice before joining." Cheques payable to Business Women Networking LLC. U: dated chapter meetings on the homepage calendar.

Additional notes from backfill:
- Homepage lists Red Shoe charity event dates (for example October 8, 2026 and November 12, 2026) without links to event pages, so they are not listed in events_12m. Corporate Mentor Program offered.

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

- From first-touch notes (unverified): dated chapter meetings on the homepage calendar.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ, US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
