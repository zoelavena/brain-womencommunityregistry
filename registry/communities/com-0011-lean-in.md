---
id: com-0011
type: community
name: Lean In
aliases: ["LeanIn.Org"]
url: https://leanin.org/
cost_model: free
price_notes: "Lean In Connect membership is described as free on Lean In Canada's Join a Circle and Upcoming Events pages, as recorded in [[com-0008-lean-in-toronto]] on 2026-12-06. Not checked on leanin.org."
status: unverified
added: 2026-12-24
found_via: another-community
found_via_note: "Created as the parent record for Lean In groups after Zoe's 2026-12-24 decision that Lean In city networks and Circles are chapters \"powered by\" Lean In. See [[decisions]]."
sources:
  - url: https://www.leanincanada.com/join-a-circle/
    kind: official-site
    accessed: 2026-12-06
    supports: [cost_model, price_notes]
    verified_by: assistant
  - url: https://connect.leanin.org/terms
    kind: official-site
    accessed: 2026-12-24
    supports: [name, aliases]
    verified_by: assistant
---

# Lean In

Parent record for Lean In groups, created on 2026-12-24 after Zoe's decision that Lean In city networks (such as Toronto and Calgary) and named Lean In Circles are chapters "powered by" Lean In, not standalone communities. See [[decisions]]. Not hand-checked by Zoe.

**Terms.** leanin.org's robots.txt (checked 2026-12-24) allows general agents except /circles-directory, /auth/ and /login. Its terms of service, hosted at https://connect.leanin.org/terms (last updated December 3, 2026), say users may not "use any robot, spider, site search/retrieval application, or other manual or automatic process, device, application, or extraction tool to access, monitor, copy, use, download, retrieve, index, extract, scrape, data mine..." the services. Because of that ban, this record was built only from facts already in the repo and from Zoe's row 9 notes, plus the terms page read to check the ban. Do not script or bulk-fetch leanin.org.

## The spill

Lean In is the organization behind the Lean In Circles and city networks. Its terms name it LeanIn.Org, LLC, one of the affiliates of the Sandberg Goldberg Bernthal Family Foundation. Zoe's call on 2026-12-24 is that the city networks, like Toronto and Calgary, and the Circles people start themselves are "powered by" Lean In, so they are filed as chapters under this record rather than as standalone communities.

What this record can say is limited. Lean In Canada's pages, recorded in [[com-0008-lean-in-toronto]], describe Circles as small groups that run through LeanIn.org, and Lean In Connect as a free platform. Nothing else about Lean In itself has been checked, because its terms ban automated access.

## Chapters

```dataview
LIST
WHERE type = "community" AND parent_id = this.id
```

## Still checking
- Access: leanin.org's terms ban automated access, so its pages were not used as sources. A hand check by Zoe could fill in the gaps below.
- Required fields left out because they are not verified: `org_type`, `regions`, `reach`, `format`, `who_can_join`, `sectors`, `focus_areas`. The schema marks these required, so this record does not yet meet the schema until Zoe checks them or says how to file them.
- `cost_model: free` comes from Lean In Canada's description of Lean In Connect membership as free, recorded in [[com-0008-lean-in-toronto]]; not checked on leanin.org.
- Status is `unverified`: Lean In's own activity was not checked.
- Founded year, offers, and join link not filed.
