---
id: com-0004
type: community
name: The Thread
aliases: [Women+Tech, "The Thread | Women+Tech"]
url: https://threadwomentech.com/
org_type: professional-association
founded: 2025
regions: [CA-BC]
cities: [Vancouver, Burnaby, Richmond, "North Vancouver"]
reach: local
format: in-person
cost_model: unverified
price_notes: "No membership fee was stated on the official pages opened on 2026-12-06. The homepage invites financial and in-kind contributions, and a request to join the WhatsApp group. Cost model is unverified, not free."
who_can_join: women-and-gender-diverse
sectors: [tech]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
  asks_for: "Full name, email, LinkedIn profile link (required; missing or incorrect links are declined), city/location"
  waitlist: sometimes
join_url: https://form.threadwomentech.com/join
socials:
  - https://www.linkedin.com/company/the-thread-vancouver/
  - https://www.instagram.com/threadwomentech
event_platforms:
  - platform: Luma
    url: https://lu.ma/threadwomentech
  - platform: own-site
    url: https://form.threadwomentech.com/community-calendar
offers:
  - type: networking-events
    claim: Curated in-person gatherings in Greater Vancouver, including brunches, walks, workshops and meetups
    claimed_at: https://threadwomentech.com/
    delivered: verified
    checked: 2026-12-06
    verified_by: assistant
    evidence: https://threadwomentech.com/
    note: "The official homepage lists many dated past events, including activity inside the last six months: Labels & Looks (August 8, 2026), Trail & Talk (August 15, 2026), Brunch in Mount Pleasant (August 28, 2026), and Anniversary Brunch in Yaletown (September 27, 2026). Upcoming events are pointed to a Luma calendar, which was not opened."
  - type: workshops
    claim: Sessions that build the skills women need now, including job-hunt labs, leadership labs and mentor circles
    claimed_at: https://threadwomentech.com/
    delivered: verified
    checked: 2026-12-06
    verified_by: assistant
    evidence: https://threadwomentech.com/
    note: "Dated past sessions appear on the official homepage, including Career & Confessions (April 9, 2026) and Build & Flow / Vibe Coding (February 19, 2026). Not checked as a standing, separately scheduled program."
  - type: online-community
    claim: A WhatsApp group and other private member channels, including a private LinkedIn group
    claimed_at: https://threadwomentech.com/engagement/
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "The official Code of Engagement (updated September 30, 2026) says private Thread channels are reserved for active members, and that leaving the main WhatsApp community also ends access to the private LinkedIn group. Not checkable from outside."
  - type: volunteering
    claim: A volunteer circle people can join
    claimed_at: https://threadwomentech.com/
    delivered: unchecked
    note: "The official homepage invites people to join the volunteer circle and links to a volunteer form. The form itself was not opened."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-06
  city: "Vancouver"
  url: https://luma.com/phyfp3a0
  title: "Wins & Breakthroughs | A New Year Leadership Lab for Women"
status: active
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep of British Columbia candidates
sources:
  - url: https://threadwomentech.com/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, aliases, url, founded, regions, cities, reach, format, who_can_join, sectors, focus_areas, join_url, socials, status, offers]
    verified_by: assistant
  - url: https://threadwomentech.com/engagement/
    kind: official-site
    accessed: 2026-12-06
    supports: [format, who_can_join, socials, offers]
    verified_by: assistant
  - url: https://form.threadwomentech.com/join
    kind: official-site
    accessed: 2026-12-25
    supports: [access]
    verified_by: assistant
  - url: https://threadwomentech.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://lu.ma/threadwomentech
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# The Thread

Tertiary tier (volunteer-run, per Zoe's 2026-12-06 decision).

## The spill

Okay, so this one is a Vancouver in-person community for women+ in tech, and it is very much alive. The Thread calls itself a grassroots, volunteer-led initiative. It launched during Web Summit in May 2025, and the official site still has a long list of real, dated gatherings.

Girl, I could not open their Luma calendar (we don't open Luma), but I didn't need to in order to see recent activity. The homepage itself lists events from this year, including a fashion sale on August 8, 2026, a forest walk on August 15, a brunch in Mount Pleasant on August 28, and an anniversary brunch in Yaletown on September 27, 2026. Their Code of Engagement was updated on September 30, 2026. That's enough to call them active.

The vibe is in-person first. The Code of Engagement says The Thread exists to strengthen local connections across Greater Vancouver, and that they don't usually promote virtual events through their channels. Events show up in Vancouver, Burnaby, Richmond and North Vancouver: brunches, walks, potlucks, job-hunt labs, leadership labs, mentor circles. You apply to join, including a request to get into the WhatsApp group. I couldn't see inside the WhatsApp or the private LinkedIn group, because those are for active members.

No membership fee was stated on the pages I opened, so cost is unverified, not free. They do welcome financial and in-kind contributions, and they have a volunteer circle, but I didn't open the volunteer form.

One vocabulary heads-up: they say women+, so I filed `who_can_join` as women-and-gender-diverse, which is the closest value we have. And there's no tier field in the schema yet, so the tertiary mark lives here in the body, not in the frontmatter.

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
- No `tier` field in the schema. Marked tertiary in the body, per Zoe's 2026-12-06 decision. Zoe may want a tier field added.
- `org_type: professional-association` is the closest existing value. The official pages call it a grassroots, volunteer-led initiative and do not state a legal form. A `volunteer-group` (or similar) value would fit better; legal form is unverified.
- Membership cost, if any. Filed as `cost_model: unverified`.
- Member counts on the homepage rendered as zero in the static HTML (likely loaded by script) and were not recorded.
- Upcoming events live on Luma, which was not opened.
- `curator_relationship` is unset. Zoe should fill it in if she has a tie to The Thread.

## Career stages backfill (2026-12-29)

- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

## People backfill (2026-12-31)

- **People backfill (2026-12-31):** Checked the official homepage and linked pages. The member directory lists members, which are not collected. No speakers, coaches, mentors or city ambassadors are publicly listed, so the three lists are empty.
