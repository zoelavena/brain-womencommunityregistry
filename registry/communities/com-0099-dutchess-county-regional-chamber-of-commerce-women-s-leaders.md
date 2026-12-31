---
id: com-0099
type: community
name: "Dutchess County Regional Chamber of Commerce — Women's Leadership Alliance (WLA)"
url: https://www.dcrcoc.org/womens-leadership-alliance/
regions: [US-NY]
cities: [Poughkeepsie]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [tech-leadership]
socials:
  - https://www.facebook.com/wlahv
event_platforms:
  - platform: own-site
    url: https://www.dcrcoc.org/womens-leadership-alliance/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.dcrcoc.org/womens-leadership-alliance/
    note: "Confirmed on official page (https://www.dcrcoc.org/womens-leadership-alliance/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.dcrcoc.org/womens-leadership-alliance/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.dcrcoc.org/womens-leadership-alliance/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.dcrcoc.org/womens-leadership-alliance/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.dcrcoc.org/womens-leadership-alliance/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.dcrcoc.org/womens-leadership-alliance/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://business.dcrcoc.org/member/newmemberapp
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.dcrcoc.org/the-chamber-foundation/leadership-dutchess-program/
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
join_url: https://www.dcrcoc.org/membership-benefits/
contact_url: https://business.dcrcoc.org/contact
newsletter_url: https://www.dcrcoc.org/56890-2/
---

# Dutchess County Regional Chamber of Commerce — Women's Leadership Alliance (WLA)

## The spill

Filed from `registry/candidates.md` (US (Poughkeepsie, Dutchess County, Hudson Valley, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [WLA page](https://www.dcrcoc.org/womens-leadership-alliance/) and [about](https://www.dcrcoc.org/womens-leadership-alliance/about-us/), opened 2026-12-24 morning): "an affiliate of the Dutchess County Regional Chamber of Commerce"; "to serve as a central meeting place for women and women's organizations in the Hudson Valley"; networking and educational events; "All WLA members serve on a volunteer basis." A search result named "Hudson Valley Women's Leadership Alliance - 2026 Conference - Oct 20, 2026" on business.dcrcoc.org, which returned a Cloudflare check (403), so not read. **Browser pass, 2026-12-24:** the [conference page](https://business.dcrcoc.org/events/details/hudson-valley-women-s-leadership-alliance-2026-conference-10500879) was read in a browser after its Cloudflare check cleared itself: "Hudson Valley Women's Leadership Alliance - 2026 Conference", theme "Your Personal Branding: Unlocking Potential. Advancing Leadership. Inspiring Change."; Tue Oct 20, 2026 (past), 8:00 AM–12:00 PM EDT, at The Heartwood at Vassar, 165 College Avenue, Poughkeepsie; $50 per person including breakfast; organizer Dutchess County Regional Chamber of Commerce; put on by "The Chamber's Women's Leadership Alliance", for existing and new or prospective members; more info at wlahv.org. wlahv.org (plain fetch, 2026-12-24) redirects to the chamber's [WLA Leadership page](https://www.dcrcoc.org/wla-leadership/), which lists co-chairs Carolyn Bell (UHY Advisors, Inc.) and Karen Gates (Gates Consulting, LLC), an executive committee, and a chamber staff liaison. Chamber network: primary under Zoe's 2026-12-09 decision. U: membership cost.

Additional notes from backfill:
- WLA Events section lists no dated events. No prices shown.
- Career stages (2026-12-29): Dutchess County Regional Chamber of Commerce — Women's Leadership Alliance (WLA) says "an organization serving women’s issues, an entrepreneur in search of meaningful networking opportunities or a homemaker enjoying one" (`founder`). Source: https://www.dcrcoc.org/womens-leadership-alliance/

Logo on file: `registry/logos/dutchess-county-regional-chamber-of-commerce-womens-leadership-alliance-wla.png`.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
