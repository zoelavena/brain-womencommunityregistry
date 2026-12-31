---
type: doc
---

# Decisions

Zoe's curator decision log. This is separate from [[log]]: `log.md` records operations (what was scouted, filed, or changed). This page records the calls Zoe made — what is in scope, what gets listed or removed, and any new tag or category — so the reason stays with the decision.

Newest entries at the bottom. Format: `## [YYYY-MM-DD] <short title>`, then Decision, Reason, and What it changed.

## [2026-12-06] Anything adjacent to tech is in scope

**Decision:** Communities adjacent to tech, such as those for professional women in general, are in scope, not only tech or STEM-specific ones.

**Reason:** Recorded from Zoe as her rule of thumb: women in tech also find community in broader professional networks.

**What it changed:** The sector line in `CLAUDE.md`, and the matching scope lines in `README.md` and `.claude/commands/scout.md`, now say tech, STEM and tech-adjacent communities. Monday Girl was moved from [[candidates]] to a primary record, [[com-0003-monday-girl]]. No new vocabulary value was added; `sectors: [tech]` and `focus_areas: [tech-leadership]` are the closest existing values, flagged on the record for Zoe.

## [2026-12-06] Volunteer-run groups are in scope (tertiary tier)

**Decision:** Volunteer-run groups with no organization behind them are in scope, in the tertiary tier, alongside student and campus groups. Secondary stays closed or dormant communities only.

**Reason:** Recorded as Zoe's call on the open question from the three-province sweep (The Thread, WAKE Collective and WiSCA). First stated as secondary and corrected the same day: secondary is reserved for closed or dormant communities.

**What it changed:** The three-tier line and the out-of-scope line in `CLAUDE.md`, and the three-tier header in `registry/candidates.md`, now treat volunteer-run groups with no organization behind them as tertiary. The Thread, WAKE Collective and WiSCA moved from [[candidates]] to records: [[com-0004-the-thread]], [[com-0005-wake-collective]] and [[com-0006-wisca]].

## [2026-12-06] An organization that calls itself a community is in scope

**Decision:** Research stays specific to learning about communities; if an organization identifies itself as a community, it counts as in scope even if it isn't tech-specific.

**Reason:** Recorded from Zoe as her rule of thumb, which settles the open question from the three-province sweep about Coralus, Lean In and WinSETT.

**What it changed:** Coralus, Lean In Canada Toronto and WinSETT Centre moved from [[candidates]] to primary records: [[com-0007-coralus]], [[com-0008-lean-in-toronto]] and [[com-0009-winsett-centre]]. One line added to the scope in `CLAUDE.md` carrying the rule. No new vocabulary values were added; poor-fit `sectors` and `focus_areas` are flagged on each record.

## [2026-12-06] British Columbia added to the schema rollout order

**Decision:** The schema research order now includes British Columbia, after Alberta and Ontario, with the US still later.

**Reason:** The three-province scope expansion.

**What it changed:** `schema/SCHEMA.md`'s `rollout` now reads `[CA-AB, CA-ON, CA-BC, US]`.

## [2026-12-06] The brain stays pure Markdown

**Decision:** The Python validator was removed. The brain stays pure Markdown, and records are checked by hand against `schema/SCHEMA.md` and `schema/vocabulary.md`.

**Reason:** Zoe's call: this is a second brain, not an app.

**What it changed:** `scripts/registry.py` and the `scripts/` folder were removed. The `exports/` and `__pycache__/` ignore lines, which existed only for the script, came out of `.gitignore`. Commands, schema notes, templates and curator docs now describe the manual checks: required fields, allowed values, valid dates, unique IDs, active status backed by an event in the last 183 days, and a price when the cost is paid. The next ID is the highest existing number plus one. Coverage gaps are read from [[registry]].

## [2026-12-07] A future-reach page for out-of-region communities

**Decision:** Communities outside the current research rollout (Alberta, Ontario and British Columbia, then the US) go on a future-reach page, documented and on hold, until the brain reaches their region. WeAreTheCity and WeAreTechWomen, in the United Kingdom, are the first entries, on hold.

**Reason:** Zoe's call, after introducing Vanessa: "I introduced you to Vanessa, can you put on hold on her communities in the UK? Maybe we need a page for future communities we'll reach. I just want to make sure those are documented."

**What it changed:** Added `registry/future-reach.md` with the two UK communities on hold. Linked it from `README.md`, `registry/registry.md`, `registry/candidates.md` and the `CLAUDE.md` file map. A short line in `CLAUDE.md` now says out-of-region communities go on this page as on hold. Nothing was added to [[candidates]] or filed as a record.

## [2026-12-07] Toast filed as one record, with the Toast Institute folded in

**Decision:** Toast is filed as one community record, [[com-0010-toast]], with the Toast Institute (a not-for-profit incorporated October 5, 2025) folded into the same record, not a separate one. The curator's personal connection to Toast is not part of the research, so `curator_relationship` is left unset. Toast's major cities were to be found precisely, with no ambiguity.

**Reason:** Zoe's call on December 7, 2026: "Add Toast as one company, and then fold in Toast institute in it. My connection to them doesn't matter in the research. Find the major cities, I don't want ambiguity."

**What it changed:** Toast moved from the National and multi-province table in [[candidates]] to [[com-0010-toast]], with 28 event records in `registry/events/` (evt-0001 to evt-0028). The Toast overlap row in [[candidates]] now names the cities, and the Toast Summit row under Out of scope points to its event record. The city list comes from Toast-run event pages on its Luma calendar, Toast Monthly Events (linked from the trytoast.ca footer), and Toast's own summit pages. No new vocabulary values were added.

## [2026-12-07] Research scope tightened to breadth first

**Decision:** The curator's research focuses on breadth: learn every community in scope and what it offers, from one first-touch visit, and record it. Freshness (re-checking listed records, `/verify`, keeping status and events current) is out of the curator's scope for now. It will be a separate scope later, once the registry/catalogue exists. Listing, featuring or removing a community, and new tags or vocabulary, still need Zoe's say-so.

**Reason:** Zoe's call on December 7, 2026: "I care more about that you know the community and that you know what they offer, just the first touch is fine. I don't need you to be responsible for the freshness, that'll be a separate scope that I need to solve for next time. Right now we want to focus on the breadth of the search. Because once we have a list it will be easy to do the freshness once we have a registry/catalogue."

**What it changed:** Added a "Research focus: breadth first" line to the scope in `CLAUDE.md`, and changed the scheduled-learn steps there so each run scouts for new communities (no longer "changes to listed ones") and learns what they offer from a first touch, with no `/verify due` or re-check of listed records. Updated the matching scheduled-learn line under "For the curator" in `README.md`. Added a note at the top of `.claude/commands/verify.md` saying `/verify` is out of the curator's scope for now; the command itself is kept. Nothing in `schema/` was changed.

## [2026-12-07] Discovery flips to event-first

**Decision:** Discovery now starts with events and finds the community from there. Runs go city by city in rollout order (Alberta, Ontario, British Columbia, then the US). In each city they search public event listings for women-in-tech events, recent and upcoming, then trace each event to the community that runs it and make a first touch on that community's own pages. A group seen only on a platform (LinkedIn, Eventbrite and similar) is logged as a lead, noting where it was seen, instead of being dropped. Event tools such as Luma, Eventbrite and Meetup are tools, not communities, and are never filed as communities. Community-run event pages on Luma may be read and used as sources, which lifts the Luma flag (it came from GIGY's draft policy, not Luma's own terms). Platforms whose own terms or robots.txt ban automated access (Meetup, LinkedIn, Monday Girl and so on) still stay out. The breadth-first focus stays: first touch, no freshness re-checks.

**Reason:** Zoe's call on December 7, 2026, after the brain learned that much of the landscape lives in event listings and social posts rather than on community websites: "let's flip it. Start with the events and know the community from there." And: "I think because Luma isn't a community but a tool for the community. We can scrape the events from Luma but Luma itself isn't a community."

**What it changed:** Added a "Discovery method: event-first" line to the scope in `CLAUDE.md`, and changed scheduled-learn step 2 there so `/scout` runs event-first. Updated the matching scheduled-learn line under "For the curator" in `README.md`. Added an event-first note at the top of `.claude/commands/scout.md`; its steps, including Zoe's step 2, are kept as written. In the Terms flags table in [[candidates]], the Luma row's "Banned per GIGY's draft policy" is marked superseded on 2026-12-07 and replaced with allowed for community-run event pages; the old text is kept. The Meetup and other Terms flags rows are unchanged. Nothing in `schema/` was changed.

## [2026-12-08] Women's business communities and girls' programs are in scope (primary)

**Decision:** Two scope calls. (1) Women's business communities outside tech count as in scope. (2) Girls' programs count, meaning programs where girls are the audience; FutureHer is treated the same as BrainSTEM Alliance. Both kinds are primary: they sit in **To research** on [[candidates]] as shortlisted primary, alongside BrainSTEM Alliance. This widens the sector scope beyond tech, STEM and tech-adjacent. The separate question of whether a program run by a company or hub is a community of its own is not settled by this decision.

**Reason:** Zoe's call on December 8, 2026, 9:04am, answering the morning digest's questions about SAWIB, AWE and Women in Business Medicine Hat ("Add them as candidates for the shortlist, or keep them as scope questions?") and about FutureHer ("girls are the program audience"). Her answer: "Yes and yes."

**What it changed:** The Sector and Three tiers lines in `CLAUDE.md` now say women's business communities outside tech and girls' programs are in scope as primary (both lines were written by Gigi; no text Zoe wrote was changed). In [[candidates]], the SAWIB, Alberta Women Entrepreneurs, Women in Business Medicine Hat and FutureHer rows, and the Women Who Network row (held as "founders and creators in general, not tech"), each got a dated shortlisted-primary note; their existing facts are unchanged. AspiHer (Calgary) and Megaphone Project (Vancouver), leads the 2026-12-07 evening run left out as "women's business and entrepreneur membership communities, not tech", were added as rows in To research, shortlisted primary. In the pipeline classification CSV on the box, those rows are SP. Nothing in `schema/` was changed, and no tags or vocabulary were added.

## [2026-12-09] Chamber networks, science-centre girls' programs, volunteer-run tier, US section and Facebook

**Decision:** Five calls from the 2026-12-09 morning digest, answered by Zoe at 2:29pm on December 9, 2026: "Yes, yes, tertiary for any volunteer run, us section of candidates, no."
1. **Chamber networks:** women's networks run by a chamber of commerce count as communities. That covers Penticton Women in Business, Langley Women's Business Network and the Chilliwack Chamber Women's Leadership Collective, plus the Richmond Chamber's Women's Leadership Committee and the Abbotsford Chamber's Women's Leadership Community Council, which were seen only in search and are not rows yet.
2. **Science-centre programs:** a girls' program run by a science centre counts as its own community (Science World Girls and STEAM).
3. **Volunteer-run groups:** any volunteer-run group is tertiary, even a women's business community. That includes GWWIN (Guelph) and Comox Valley Women's Business Network.
4. **US finds:** US finds go in a new US section of [[candidates]], not on [[future-reach]].
5. **Facebook:** Facebook does not get a Terms flag.

**US rollout order (Zoe, 2026-12-09, 2:30pm):** start the US with tech-forward places: 1. NYC; 2. SF Bay Area; 3. Utah Silicon Slopes (Salt Lake City, Lehi, Provo); 4. Seattle, Boston, Austin, Denver/Boulder and Raleigh-Durham; 5. LA, Chicago, Atlanta and DC. Zoe named NYC, SF and Utah herself; Gigi proposed the rest.

**What it changed:** In [[candidates]], the Penticton, Langley, Chilliwack and Science World rows got a dated shortlisted-primary note. The GWWIN and CVWBN rows, and the Leading Cyber Ladies — Toronto and DAWEG Victoria rows (both already noted as "Likely tertiary (volunteer-run)"), got a dated tertiary note. All rows stay in **To research**; **Campus (tertiary)** is for student clubs and university programs. A new empty **United States (US)** section, with the same table columns as the province tables and a header note with the rollout order, was added under **To research** before National and multi-province. A dated Facebook line was added under the Terms flags table, with no row. In `CLAUDE.md`, dated notes were added beside the Regions and Three tiers lines (both Gigi's). A dated line was added to `.claude/commands/scout.md`, and an entry to `learnings/method-learnings.md`. In the pipeline classification CSV on the box, the chamber networks and Science World moved W → SP, and GWWIN and CVWBN moved SP → ST. Lean In Calgary ("volunteer-led", part of Lean In Canada) and VanWIT ("volunteer-led" in a search summary only, site not opened) were not changed; they are listed for Zoe to confirm. Nothing in `schema/` was changed, and no tags or vocabulary were added.

## [2026-12-10] SBA women's business centres, association-committee girls' programs, construction out, city programs, US state codes, open-to-all networks

**Decision:** Six calls answered by Zoe at 8:18pm on December 10, 2026: "Yes yes and no. Only women in tech and adjacent not construction. Yes yes yes. Unsure yet for lean in"
1. **SBA-funded women's business centres** count as communities, primary (Brooklyn Women's Business Center, BOC Women's Business Centers).
2. **Girls' programs run by a professional association's committee** count, primary (AIANY Women in Architecture Committee's Girls Build!). The same yes covers the committee itself: it counts as a women's community.
3. **Women in construction are out of scope:** "Only women in tech and adjacent not construction." NAWIC Greater NY & Long Island, Professional Women in Construction NY and the lead Girls Who Build are out of scope.
4. **Women's programs run by a city government** count, primary (WE NYC, Women.NYC).
5. **US state region codes** (`US-NY`, `US-CA` and so on) are approved, pending addition to `schema/vocabulary.md` by its owner. `schema/` is not Gigi's to edit.
6. **Networks open to everyone that centre women** count, primary (WISP, Data + Women NYC, and the earlier same-question case Canada Learning Code).

**Still undecided:** Lean In Calgary ("volunteer-led", part of Lean In Canada). Zoe: "Unsure yet for lean in". Left as is; Zoe unsure as of 2026-12-10.

**Women on Site:** the Dec 10 morning digest had shortlisted the construction groups "on the Women on Site precedent". Women on Site (Ontario table of [[candidates]], shortlisted primary in the box pipeline CSV; its row still carries the scope question "building industries and trades, with STEM named. Tech-adjacent enough?") was **not** changed or moved. Removing or reclassifying it needs Zoe's say-so.

**What it changed:** In [[candidates]], dated shortlisted-primary notes were added to Brooklyn Women's Business Center, BOC Women's Business Centers, AIANY Girls Build!, WE NYC and Women.NYC (all waiting before), and to WISP, Data + Women NYC and Canada Learning Code (already shortlisted primary in the box CSV). The three construction rows were moved from the US section to **Out of scope, kept for reference**, with their earlier notes kept and the reason added. A dated note on US state codes was added under the US section header; row labels were not changed. A dated note was added to the Lean In Calgary row. In `CLAUDE.md` and `.claude/commands/scout.md`, dated notes were added (Gigi's lines). A dated entry was added to `learnings/method-learnings.md`. In the pipeline classification CSV on the box: Brooklyn WBC, BOC WBCs, AIANY Girls Build! and WE NYC W → SP; Women.NYC U → SP; NAWIC Greater NY and PWC NY SP → O; Girls Who Build U → O. Nothing in `schema/` was changed.

## [2026-12-24] Monday Girl stays: Zoe's hand check says "Good to go"

**Decision (Zoe, 2026-12-24):** In her review sheet of the registry, Zoe marked the Monday Girl row (com-0003, sheet row 4) green as finished and wrote the verdict "Good to go". Earlier the same day the question of how Monday Girl got into the registry, given its terms ban scraping, was left for Zoe to decide. "Good to go" is read as her say-so that the record stays as filed. It is not a scope change.

**What it changed:** [[com-0003-monday-girl]] got a dated hand-check section recording Zoe's check, with `last_verified: 2026-12-24` and `last_verified_by: curator` (previously 2026-12-06, assistant) and a source row for her hand check. Status stays `unverified`, as her status cell says. `who_can_join` changed from `women-only` to `women-and-gender-diverse`, based on her recorded quotes "Monday Girl is Trans inclusive." and the welcome to "anyone who identifies with she/her, they/them pronouns"; the previous value is kept in the record. [[com-0006-wisca]] (sheet row 7, also green) got the same dated hand-check section and check date; no field values changed there, and Zoe gave no verdict on it. Nothing in `registry/candidates.md` or `schema/` changed.

## [2026-12-24] A community Zoe hand-checks is filed as active, with verified_by curator

**Decision (Zoe, 2026-12-24):** "A community Zoe hand-checks is filed as active, with verified_by curator." When Zoe checks a community by hand and it is running, its status is `active`, and `last_verified_by: curator` records that she checked it herself.

**Reason:** After syncing her hand checks of Monday Girl and WiSCA, Zoe asked what the best status is. She first suggested a separate status, "active-manual": 'keep it active-manual as a specific status. But it's essentially "active" maybe there's a better way to note that I manually checked it and it's now active'. Gigi recommended keeping the existing `active` status and recording her check in the existing `last_verified_by: curator` field ("Zoe checked it herself"), so status keeps saying whether the community is running and the checker field says who checked. The records follow that recommendation. No new status value was added.

**What it changed:** [[com-0003-monday-girl]] and [[com-0006-wisca]] moved from `status: unverified` to `status: active`, with `last_verified: 2026-12-24` and `last_verified_by: curator`. The previous status is kept in each record. Nothing in `schema/` changed. If Zoe still wants a separate value such as `active-manual`, she can add it to [[vocabulary]] herself; it was not added.

**Also answered by Zoe the same day:** Monday Girl's job board is an offer; Montreal, Ottawa and Halifax are added to Monday Girl's cities ("that's what is from their website verbatim"); career stages are "whatever we call from junior to exec", checked against the Platinum membership; WiSCA's who can join stays as filed, verbatim from its website; WiSCA's format is cleared ("clear it, it's unknown").

**Update (Zoe, 2026-12-24, later the same day):** Zoe's hand check is enough for `active`, even when the last dated public event is older than 6 months. Asked about WiSCA, whose only dated public event found is from June 27, 2024, she said "Yes, my hand check is enough to call it active." [[com-0006-wisca]] stays `status: active` with `last_verified_by: curator`.

**Update (Zoe, 2026-12-24, later the same day):** WiSCA's format. Zoe said "yes file it as in person for wisca". [[com-0006-wisca]] is now `format: in-person`, based on the only past event found, the High Park picnic in Toronto on June 27, 2024. History: `hybrid` (2026-12-06), then blank after she said "clear it, it's unknown" earlier on 2026-12-24.

## [2026-12-24] Region codes for the United Kingdom, New Zealand and Australia

**Decision (Zoe, 2026-12-24):** "Add the codes". Region codes for the United Kingdom, New Zealand and Australia are added to [[vocabulary]].

**Reason:** Zoe's hand check of Coralus (sheet row 8, G8) lists the exact countries from the site: "Canada", "US", "UK", "New Zealand", "Australia". She asked to list the exact countries rather than `global`. The UK, New Zealand and Australia had no codes.

**What it changed:** [[vocabulary]] gained `AU: "Australia, country-wide"`, `GB: "United Kingdom, country-wide"` and `NZ: "New Zealand, country-wide"`, placed after `US` and before `global`. This was a one-time exception to the rule that Gigi does not change `schema/`, made on Zoe's say-so. Nothing else in `schema/` changed; the rollout list in SCHEMA.md is a research order and was left as is. [[com-0007-coralus]] is now `regions: [CA, US, GB, NZ, AU]`; previous value `[CA, US]` kept.

## [2026-12-24] Lean In groups are chapters "powered by" Lean In

**Decision (Zoe, 2026-12-24):** Lean In groups, meaning city networks such as Toronto and Calgary and named Lean In Circles, are chapters "powered by" Lean In, not standalone communities. They are filed with `org_type: chapter` and `parent_id` pointing to a single Lean In parent record.

**Zoe's words:** "This kind is actually a part of 'Lean In' it's self created circles not a community." "keep them but not as a 'business' kind of community or not as a standalone community because they're an 'off shoot' from a bigger one." "No, all of those are 'powered by' Lean In; Calgary, Toronto.. etc the person who creates it can name it however they want." On Lean In Toronto's join link (B9): "Keep it join a circle."

**Reason:** This settles how Lean In Calgary is filed, which was left "Unsure yet for lean in" on 2026-12-10. Whether Lean In Calgary is listed is not changed here.

**What it changed:** New parent record [[com-0011-lean-in]] for Lean In (LeanIn.Org). [[com-0008-lean-in-toronto]] keeps `org_type: chapter` and gains `parent_id: com-0011`; its `join_url` stays the Join a Circle link. In [[candidates]], dated notes were added to Lean In Calgary, LA Women in Tech (a Lean In Circle), NC TECH — Lean In Circles and Women in Tech, and Triangle Women Entrepreneurs — A Lean In Circle; none was promoted. One line added to the scope in `CLAUDE.md`. `schema/` unchanged.

## [2026-12-24] Spot offshoots on every new find

**Decision (Zoe, 2026-12-24):** "use that as a sign on new learnings in the future so that we can file them accordingly". Future runs check each new find for signs that it is an offshoot of a bigger organization and file it as a chapter of that parent.

**Signs:** the group's page sits under the parent's site (for example `leanin.org/circles/...`, `leanincanada.com/calgary`); its name or tagline says so ("A Lean In Circle", "powered by Lean In", "a chapter of"); joining goes through the parent's sign-up; it uses the parent's branding, curriculum or guides.

**What it changed:** One rule line added to `CLAUDE.md` next to the Lean In groups line. Candidate rows that show these signs get a "likely chapter of ..." note; filed offshoots use the existing `org_type: chapter` and `parent_id`. No vocabulary change.


**Update (Zoe, 2026-12-24, later):** "I'm thinking of not including the 'off shoot' Lean In, but for now keep them, I'll decide in the future if we see another example of this type". Existing Lean In entries stay as filed. The Lean In Network directory (https://community.leanin.org/topics, read once at Zoe's request on 2026-12-24; it lists 33 private Networks, including Canada, Toronto, Vancouver, Edmonton, Women of Color in Seattle and Together in Minneapolis-St. Paul) was not added as rows.

**Open question for Zoe (added at her request, 2026-12-24):** Should offshoots like the Lean In Networks and Circles be included in the registry at all? Kept for now; Zoe will decide when another example of this type comes up. Each digest's "Borderline / needs Zoe" section carries this until it is answered.

## [2026-12-24] Sector value `cross-industry` added

**Decision (Zoe, 2026-12-24):** "Yep, add cross-industry". Asked how to file a community that "could literally be in anything, marketing, sales etc, not just tech", Gigi proposed the value `cross-industry`, and Zoe approved it.

**What it changed:** `schema/vocabulary.md` gained `cross-industry: "Open to any industry or field; not tied to one sector"` under `sector`. A one-time schema change on Zoe's say-so; nothing else in `schema/` changed. `sectors: [cross-industry]` applied to [[com-0011-lean-in]], [[com-0008-lean-in-toronto]], [[com-0007-coralus]] and [[com-0003-monday-girl]], replacing `[tech]`; the old value is kept in each record. Their `focus_areas` are unchanged.

## [2026-12-24] Lean In offshoot chapters list only meetups and networking as offers

**Decision (Zoe, 2026-12-24):** "add those as offers for 'Lean In' not for this 'off shoot' tho. the only offer for the off shoots are the regular meet ups and networking". Offshoot chapters list only their regular meetups and networking as offers; program offers belong to the Lean In parent.

**What it changed:** [[com-0008-lean-in-toronto]] now lists only its `networking-events` offer. Its Circles (`peer-circles`) and Lean In Connect (`online-community`) offers, filed 2026-12-06, moved to [[com-0011-lean-in]] and are kept as history in the Toronto record. The free monthly newsletter (`newsletter`) and the free guides for starting and running a Circle (`resource-library`) were added to [[com-0011-lean-in]], with `verified_by: curator`. Also on row 9, Zoe said "yes open to all": [[com-0008-lean-in-toronto]] `who_can_join` changed from `women-only` to `women-focused-open-to-all`. One line added to the Lean In rule in `CLAUDE.md`.

## [2026-12-24] Cost and value facts on new first touches only

**Decision (Zoe, 2026-12-24, 11:56 PM MT, answering Gigi's questions via Head of Strategy GIGY):** 1. "Collect the new fields only on new first touches; no backfill" 2. "Keep GIGY fully out of the registry for now; no new fields" 3. "Yes, Gigi drafts the field proposals for my review"

**What it changed:** Breadth first stays. On new first touches, Gigi records cost and value facts the community's own public pages show, in existing fields only (`price_notes`, `offers` claim vs delivered, `sources`, check dates). Existing records are not backfilled. The registry stays independent of GIGY and no schema fields are added; Gigi drafts field proposals for Zoe to review, and nothing in `schema/` changes unless she approves. One rule line added to `CLAUDE.md`.

**Update (Zoe, 2026-12-24, 11:58 PM MT):** "Just for the future researchers you do, then only do a one full backfill of the additional fields that the existing ones today doesn't." "It's just a one backfill". Future first touches collect the cost and value facts; existing records get one full backfill, once, run as its own job outside the daily runs. Sites whose terms ban automated access are skipped (Zoe's hand checks). When it runs, now or after Zoe reviews `field-proposals-2026-12-24.md`, is waiting on her.

## [2026-12-25] Field proposals reviewed: new cost, access, schedule, events and outcomes fields added

**Decision (Zoe, 2026-12-25, 12:03–12:10 AM MT):** Reviewed `field-proposals-2026-12-24.md`:
- **Approved:** `price_tiers`, `cost_terms`, `schedule` on offers ("how often things run"), `events_12m` (12 months: "long but good"; record each dated event with its link), `outcomes_claimed` (always labelled as the community's own claim), `access`, `top_career_stage`, and the new offer type `referrals-introductions`.
- **Renamed:** `program_details` becomes `program_structure` ("call it differently so it is distinguishable"), covering intake dates, cohort size, pairing and meeting frequency from the program's own pages.
- **Dropped:** `led_by_roles`; dated event links in `events_12m` are enough so readers can open those pages themselves.
- **`top_career_stage` ranking:** ladder runs `student < early-career < mid-career < senior < executive`. `founder`, `career-changer` and `returner` are not on the ladder and do not count toward the top stage. Fill only from what the community states, or from its most senior stated audience.

**What it changed:** Added the approved fields and vocabularies to `schema/SCHEMA.md` and `schema/vocabulary.md`, marked each proposal's status in `field-proposals-2026-12-24.md`, and updated `CLAUDE.md` so new first touches fill these fields when public pages show them. One-time backfill of filed records and candidates runs next, skipping sites whose terms ban automated access.

## [2026-12-25] Frequency value `bi-monthly` added

**Decision (Zoe, 2026-12-25):** "Yes bi monthly". Asked whether to add a bi-monthly value to the `frequency` vocabulary, Zoe approved it.

**What it changed:** `schema/vocabulary.md` gained `bi-monthly: "Every two months"` under `frequency`. Women in Data Calgary (a YYC Data Society stream), whose page states "Held bi-monthly at Platform Calgary", changed from `irregular` to `bi-monthly` in `registry/candidate-details.md`; the old value is kept in its note. From now on, `bi-monthly` is used wherever a page says bi-monthly.

## [2026-12-27] Event platforms, next events, event cities and cancellation terms

**Decision (Zoe, 2026-12-27):** Approved adding `event_platforms`, `next_event`, and an optional `city` on each dated event in `events_12m`. Also approved deliberately checking published cancellation steps and notice windows for paid communities in the existing `cost_terms` field. Collect these on new first touches and run a one-time backfill of existing full records and candidates. Whenever the registry is missing data it needs, tell Zoe, start collecting it, and do a one-time backfill.

**Reason:** The registry needs to hold the data needed to describe communities. Later the same day Zoe said: "Only breadth first for now. No recurring re-check, just the one time on each trigger of when we need to collect new data". No price history field is added; git history already keeps old prices.

**What it changed:** `schema/SCHEMA.md` gained `event_platforms`, `next_event` and `city` on `dated_event`. Cancellation steps and notice windows go in the existing `cost_terms.refund_note`, keeping any earlier text. `CLAUDE.md` gained one rule line. No vocabulary values were added. The one-time backfill skips sites whose terms ban automated access.

## [2026-12-27] Social accounts backfill and first touches

**Decision (Zoe, 2026-12-27):** Approved a one-time backfill of the existing socials field across full community records and candidates, and approved capturing socials on future first touches.

**What it changed:** CLAUDE.md gained one rule line. New first touches record the community's own public social accounts when its official website publishes them. The one-time backfill records only social account links published on the community's own official website or already cited in the registry, keeps existing links, and skips sites whose terms or robots.txt restrict automated access. No new schema fields or vocabulary values were added, and no recurring re-check was set up.

## [2026-12-29] One-time career stages backfill

**Note (Gigi):** A one-time backfill of stated career stages ran on 2026-12-29 across the filed community records and the entries in `registry/candidate-details.md`.

**What it changed:** Added career stages, with short attributed quotes and sources, where a community's own public pages explicitly name its audience. Existing values were kept. Sites restricted by terms or robots.txt were skipped. No schema fields or vocabulary values were added, and no recurring re-check was set up.

## [2026-12-30] Community logo backfill

**Decision (Zoe, 2026-12-30):** Approved a one-time backfill of logos for every community in the registry, and approved collecting a logo for every new community added later.

**What it changed:** Logos are saved in `registry/logos/`, named after the community as described in `registry/logos/README.md`. The image files there (SVG and PNG) are the one allowed exception to the repository being Markdown only. Logos come only from the community's own official website, and sites whose terms or robots.txt restrict automated access are skipped. No schema fields or vocabulary values were added.

## [2026-12-31] People a community publicly names: speakers, coaches, mentors and city ambassadors

**Decision (Zoe, 2026-12-31):** Zoe said "Hello Gigi, I give the okay to get the people for what strategy asked of you". This approves a narrow exception to the "No people" rule, only for people a community itself publicly names as speakers, coaches, mentors or city ambassadors.

**What it changed:** `schema/SCHEMA.md` gained three list fields, `past_speakers`, `coaches_mentors` and `city_ambassadors`, in the format specified for them. `schema/vocabulary.md` gained `people_basis` (`community_page`, `unverified`), `listing_status` (`listed`, `no_longer_listed`, `withdrawn_confirmed`, `suppressed`) and `coach_mentor_role` (`coach`, `mentor`, `coach_and_mentor`). A dated exception note was added under each statement of the "No people" rule, without changing the original wording. A one-time backfill recorded these lists for the filed records and the checked candidates.

**Limits:** Only names and roles the community itself publishes on its own pages, with the source URL and checked date. No members, no contact details, no photos, no LinkedIn or Instagram. Other proposed fields were not added.

## [2026-12-31] People field follow-up: moderators, She Means Business, ambassadors of any scope, cohorts and partial dates

Later the same day, Zoe answered the open questions from the people backfill.

**Moderators. Decision (Zoe, 2026-12-31):** Zoe said "Count the moderators in, as moderators."

**What it changed:** `past_speaker` gained an optional `role` (`past_speaker_role`: `speaker`, `moderator`). Entries recorded earlier without `role` are speakers. Moderators are recorded in `past_speakers` with `role: moderator`, one entry per moderator per past event, under the same date rule as speakers.

**She Means Business. Decision (Zoe, 2026-12-31):** Zoe said "Yes, that's okay, but note it as it's vague or something. It's not confirmed."

**What it changed:** The 12 She Means Business entries are kept. They are marked `basis: unverified`, with a note that the page lists "Confirmed speakers, panelists, and roundtable hosts" without saying who had which role, so the exact role is not confirmed. In the schema, `basis` describes the source of an entry; here `unverified` is used to flag that the role is unconfirmed.

**Ambassadors. Decision (Zoe, 2026-12-31):** Zoe said "Count the ambassadors regardless of scope: city or country as long as there is one."

**What it changed:** The field keeps the name `city_ambassadors`. On `city_ambassador`, `city` is no longer required, and optional `region` and `country` were added. At least one of `city`, `region` or `country` is required, copied as listed. An ambassador listed with no place at all is not recorded.

**Cohorts. Decision (Zoe, 2026-12-31):** Zoe said "Yes add cohort."

**What it changed:** `schema/SCHEMA.md` gained the `cohorts` list, exactly as PRD v1.1 section v1.1.6 specifies: `name`, `kind` (`cohort_kind`: `cohort`, `program`), optional `city`, `opens_date`, `closes_date`, `starts_date` and `dates_note` (at least one of the three dates or `dates_note`), and `cycle_status` (`announced`, `open`, `closed`, `started`, `cancelled`, `unknown`), plus the shared source, check, basis, listing status and collected-by fields. If only part of a date is published, the wording goes in `dates_note` and the exact date is left empty. A one-time backfill recorded cohorts from what the registry already held and pages already opened.

**Partial dates. Decision (Zoe, 2026-12-31):** Zoe said "I see, they're vague dates, okay, that's okay, year is okay."

**What it changed:** On `past_speaker`, an optional text field `event_date_as_published` was added next to `event_date`, and `event_date` is now required unless `event_date_as_published` is present. A partial date that includes a year, such as "2025", "Spring 2026" or "2026-05", is copied exactly as published into `event_date_as_published`, and `event_date` is left out. Seasons cannot be written as YYYY or YYYY-MM, so the text field was chosen instead of widening `event_date`. An entry with no year at all is still not recorded.

**Not decided:** whether candidate entries get an `entry_id`. Candidate entries still have none.

## [2026-12-31] Monthly candidate clean-up to zero and December 2026 filing

Zoe approved the first clean-up option and its December 2026 application, establishing a monthly end-of-month clean-up rule so the candidate list returns to zero each month.

- **Filing rule (Zoe, 2026-12-31):** "Okay let’s do the first option" — file a candidate when its official site is verified, it shows visible activity within the last 6 months (183 days), and at least one offer is recorded. Otherwise, every candidate leaves the list in one of three other ways: back to **Leads** (site never verified, or verified and active with no offer recorded), archived in **Stale** or **Closed or dormant** (verified site with no activity for 6+ months, or closed/dormant/paused/on hold), or archived in **Out of scope** (outside Zoe's tiers). Nothing is deleted; every row moves with its notes.
- **Monthly cadence (Zoe, 2026-12-31):** "Clean up the candidate list and turn that to a zero list. Let's do this 'Candidate clean up' every end of the month." Runs at the end of every month: classify first and present counts to Zoe before filing or archiving.
- **December 2026 decisions (Zoe, 2026-12-31):**
  - "Yes, file all 305" (minus the 11 held below) -> **294** candidates filed as full records (`com-0012` through `com-0305`).
  - "Hold Lean In Calgary, Women on Site and the 9 campus groups as leads until I decide." -> 11 held in **Leads** with a dated hold note.
  - "Status: unverified." -> every newly filed record gets `status: unverified`, omitting `last_verified` and `last_verified_by` per `schema/SCHEMA.md`.
  - "Put stale ones in a new Stale section and closed ones in the Closed or dormant section." -> new **Leads** (295) and **Stale** (304) sections added to `registry/candidates.md`; closed/paused/on-hold/dormant rows go to **Closed or dormant** (10); DemoChicks moved to **Out of scope** (76). No dead records or story pages created without Zoe's approval.
- **Vocabulary proposals collected for Zoe:** US state region codes (`US-CA`, `US-NY`, etc. — US records currently use `US`), `latina-women` under `audience_focus`, and non-tech business/entrepreneurship focus areas under `focus_area` (e.g. `business-entrepreneurship`, `general-networking`).

## [2026-12-31] US state region codes added, matching the Canadian provinces

**Decision (Zoe, 2026-12-31, 5:51 PM):** "That’s good US. But how did we file it for Alberta communities? Let’s make it the same logic."

**Reason:** US state region codes were first approved on 2026-12-10, pending addition to [[vocabulary]]. Alberta communities are filed under `CA-AB` only, and other local Canadian communities likewise use only their province code; `CA` alone is used for Canada-wide groups.

**What it changed:** [[vocabulary]] gained all 50 US state codes and `US-DC` (ISO 3166-2, `US-XX`), placed after `US`. This edit to `schema/` is an exception made on Zoe's say-so. 246 community records now list their state code or codes instead of `US`; records keep `US` alone where the reach is national or the state is unclear. Previous values are noted on each changed record. 482 plain US region labels in the Leads and Stale sections of [[candidates]] now use the same codes.

## [2026-12-31] Audience focus value for Latin-identified people

**Decision (Zoe, 2026-12-31, 5:51 PM):** "I think they’re for Latin identified people"

**Reason:** Zoe identified the audience of these communities.

**What it changed:** [[vocabulary]] gained `audience_focus` value `latin-identified`: "Communities for Latin-identified people (Latina, Latine, Latinx, Hispanic)". Set on 6 community records whose recorded pages say they serve this audience: both #LatinaGeeks chapters, both filed Latinas in Tech chapters, The Latina Foundation — Jefas on the Move, and The Latina Speaking Network.

## [2026-12-31] Default focus area for groups with no stated focus area

**Decision (Zoe, 2026-12-31, 5:51 PM):** "Okay we can put them as tech and Stem"

**Reason:** Zoe chose this on 2026-12-31 for groups with no stated focus area, even where a group isn't tech-specific.

**What it changed:** No new vocabulary value was added. The 155 community records with `focus_areas` unset were set to `general-tech`, the vocabulary's existing general value. The vocabulary has no general STEM focus-area value; `engineering` and `science-research` are specific. `sectors` and existing focus areas were left unchanged.

**Still undecided:** other proposed `focus_area` values (`general-leadership`, `finance-fintech`, `girls-youth-stem`, `philanthropy-civic`) and an `org_type` value for chamber-housed programs. None of these were added.
