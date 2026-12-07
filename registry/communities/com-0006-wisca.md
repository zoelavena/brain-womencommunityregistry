---
id: com-0006
type: community
name: WiSCA
aliases: ["Women in Software & Computing Canada"]
url: https://www.womeninsoftware.ca/
org_type: professional-association
regions: [CA-ON, CA-BC]
cities: [Toronto, Vancouver]
reach: national
format: hybrid
cost_model: unverified
price_notes: "No membership fee was stated on the official pages opened on 2026-12-06. Cost model is unverified, not free."
who_can_join: women-only
sectors: [tech]
focus_areas: [software-engineering]
join_url: https://github.com/gravitytrope/wwcode-legacygroups
newsletter_url: https://womeninsoftwarecomputingca.kit.com/9d415eef49
socials:
  - https://www.linkedin.com/company/womeninsoftwarecatoronto
  - https://www.linkedin.com/company/womeninsoftwarecavancouver
  - https://www.instagram.com/womeninsoftwarecatoronto/
  - https://www.instagram.com/womeninsoftwarecavancouver/
  - http://www.github.com/womeninsoftwareca
offers:
  - type: networking-events
    claim: Networking opportunities, with Toronto and Vancouver events listed on Luma
    claimed_at: https://www.womeninsoftware.ca/
    delivered: unchecked
    note: "Claimed on the official homepage, which links out to Toronto and Vancouver Luma event pages. Luma was not opened, so recent events were not verified."
  - type: workshops
    claim: Hands-on workshops and collaborative coding sessions
    claimed_at: https://www.womeninsoftware.ca/
    delivered: unchecked
    note: "Claimed on the official homepage. No dated workshop was listed on the official pages opened, and Luma was not opened."
  - type: online-community
    claim: Slack communities for Toronto and Vancouver
    claimed_at: https://www.womeninsoftware.ca/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Official Slack links are on the homepage. The spaces themselves were not checked from inside."
  - type: newsletter
    claim: A newsletter for updates and events
    claimed_at: https://www.womeninsoftware.ca/
    delivered: unchecked
    note: "The official homepage links to a newsletter signup. Whether issues go out was not checked."
status: unverified
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep. Official homepage names legacy volunteers from Women Who Code Toronto and Women Who Code Vancouver.
sources:
  - url: https://www.womeninsoftware.ca/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, aliases, url, regions, cities, reach, format, who_can_join, sectors, focus_areas, join_url, newsletter_url, socials, offers]
    verified_by: assistant
  - url: https://www.womeninsoftware.ca/Codeofconduct.html
    kind: official-site
    accessed: 2026-12-06
    supports: [name]
    verified_by: assistant
---

# WiSCA

Tertiary tier (volunteer-run, per Zoe's 2026-12-06 decision).

## The spill

WiSCA is Women in Software & Computing Canada. The official homepage says it is a team of legacy volunteers who were previously affiliated with Women Who Code Toronto and Women Who Code Vancouver, rebuilding community and continuing the mission of empowering diverse women to excel in technology careers. It's the living successor story to [[com-0002-women-who-code]], not a chapter of it, so there's no `parent_id`.

They're for women in software development and programming in Canada. The site talks about hands-on workshops, collaborative coding sessions, and networking, and it has Slack communities plus a newsletter. I filed format as hybrid because of that mix. I filed who can join as women-only, from the "dedicated to women in software" wording.

Here's the honest part: I cannot tell you yet whether they're active. Upcoming events are on Luma, and we don't open Luma. The official homepage has no dated events, and it still says they are "currently coordinating with legacy volunteers on event ideas." The site is up, and the footer says 2024–2026, but that's not the same as a recent event I could verify. So status is unverified, not stale and not active.

No membership fee was stated, so cost is unverified, not free. There's a GitHub "legacy spinoff community list" linked as a way to become a member or add yourself, which I used as the join URL; I didn't treat that list as a legal org. Same vocabulary flags as the other volunteer-run records: no tier field, and professional-association is only the closest org type we have.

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
- Activity in the last six months. Events are listed on Luma, which was not opened. The official homepage has no dated events and says organizers are coordinating on event ideas. Status is `unverified` until those listings can be checked by a permitted route.
- No `tier` field in the schema. Marked tertiary in the body, per Zoe's 2026-12-06 decision. Zoe may want a tier field added.
- `org_type: professional-association` is the closest existing value. The official pages describe a volunteer group and do not state a legal form. A `volunteer-group` (or similar) value would fit better; legal form is unverified.
- Membership cost, if any. Filed as `cost_model: unverified`.
- `curator_relationship` is unset. Zoe should fill it in if she has a tie to WiSCA.
