---
id: com-0080
type: community
name: "Center for Women's Entrepreneurship at Chatham University (CWE)"
url: https://www.cwe.chatham.edu/
regions: [US-PA]
format: in-person
cost_model: membership
price_tiers:
  - name: "CWE Annual Membership"
    kind: dues-tier
    amount: 185
    period: year
    includes: "Member networking and education events; currency not stated"
    basis: claimed
  - name: "CWE gift membership discount"
    kind: dues-tier
    amount: 138.75
    period: year
    includes: "25% off the regular $185 membership; offer valid until 15 Jan 2027; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/center-for-women-s-entrepreneurship-at-chatham-university/
  - https://www.instagram.com/cwechatham/
  - https://www.facebook.com/CWEChatham/
event_platforms:
  - platform: own-site
    url: https://www.cwe.chatham.edu/events
offers:
  - type: networking-events
    claim: "Member coffee hours"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.cwe.chatham.edu/
    note: "Confirmed on official page (https://www.cwe.chatham.edu/) on 2026-12-31."
  - type: networking-events
    claim: "Business of Child Care Start-Up"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "Applications 2027-01-04 to 2027-02-01; Tuesday evenings 2027-02-23 to 2027-04-20"
      meeting_frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.cwe.chatham.edu/
    note: "Confirmed on official page (https://www.cwe.chatham.edu/) on 2026-12-31."
next_event:
  date: 2027-01-12
  url: https://www.cwe.chatham.edu/events
  title: "CWE Open House - In-Person - Tuesday, January 12, 2027"
outcomes_claimed:
  - claim: "From October 2025 to September 2026: $2.7M in SBA loans and $3.3M total loans"
    kind: funding
    as_of: 2026-12-29
    claimed_at: https://www.cwe.chatham.edu/
  - claim: "From October 2025 to September 2026: 1,656 small business owners trained and 132 total training hours"
    kind: skills-confidence
    as_of: 2026-12-29
    claimed_at: https://www.cwe.chatham.edu/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh women's business center events search (CWE calendar, January 2027) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.cwe.chatham.edu/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.cwe.chatham.edu/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cwe.chatham.edu/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cwe.chatham.edu/events/membership-offer
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0080-coh-001
    name: "Business of Child Care Start-Up Training Program"
    kind: program
    opens_date: 2027-01-04
    closes_date: 2027-02-01
    starts_date: 2027-02-23
    dates_note: "Tuesday evenings 2027-02-23 to 2027-04-20"
    cycle_status: announced
    source_url: https://www.cwe.chatham.edu/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://www.cwe.chatham.edu/membership
---

# Center for Women's Entrepreneurship at Chatham University (CWE)

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh / Western Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([homepage](https://www.cwe.chatham.edu/), [about](https://www.cwe.chatham.edu/about-us), [membership](https://www.cwe.chatham.edu/membership) and [events](https://www.cwe.chatham.edu/events); opened 2026-12-29 morning): funded in part by the SBA, including an SBA Women's Business Center award in 2016; located at Chatham University and open to community entrepreneurs. Free business counseling, training, Concept to Launch, Think Big Conference and Voices of Business Speaker Series. Annual membership $185, discounted to $138.75 until 15 Jan 2027. Filed as primary under the SBA-funded women's business centres decision.

Additional notes from backfill:
- Hosted by Chatham University but serves entrepreneurs across 11 Western Pennsylvania counties. Business counseling is free. The January 2027 calendar also lists an application window for the CWE Small Business Pitch Competition (4–29 Jan 2027) and an online Business of Child Care information session on 14 Jan 2027. The homepage publishes its Instagram and Facebook accounts as http links; recorded with https.
- Career stages (2026-12-29): Center for Women's Entrepreneurship at Chatham University (CWE) says "Women's Entrepreneurship, empowering women business owners in Western Pennsylvania." (`founder`). Source: https://www.cwe.chatham.edu/

Logo on file: `registry/logos/center-for-womens-entrepreneurship-at-chatham-university-cwe.png`.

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

- None as of 2026-12-31.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.
