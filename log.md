# Log

Append-only. One entry per operation, newest at the bottom: `## [YYYY-MM-DD] <operation> | <what>`.

## [2026-12-06] setup | Groundwork: schema v0.1, proposed vocabulary, templates, commands, validator

## [2026-12-06] setup | Learnings layout: digests, diary, stories, campus
- Added `learnings/digests/` (with `digests.md`), `learnings/what-shes-learning.md`, `learnings/stories/`, `learnings/campus/`, and `templates/digest.md`.
- Documented the three tiers and the scheduled-run loop in CLAUDE.md, README.md, registry/registry.md, and `/scout`.

## [2026-12-06] scout | Alberta-first shortlist: 10 primary, 4 campus, 1 closed-not-filed
- Primary candidates went into **To research**. Campus orgs (WISEST, WiSER as borderline, UA-WiSE, WISE UCalgary) went into **Campus (tertiary)**. Canada Learning Code's closed Alberta chapters were noted, not filed as records.

## [2026-12-06] add | com-0001 Chic Geek (dead) and story page
- Filed `registry/communities/com-0001-chic-geek.md` from official pages only. Closure year unverified. `cost_model: unverified` proposed on the vocabulary so a fee was not invented. Story: `learnings/stories/chic-geek.md`. Also wrote `learnings/stories/canada-learning-code-alberta-chapters.md` without chapter records.

## [2026-12-06] learn | First digest (setup/evening) and first diary entry
- `learnings/digests/2026-12-06-evening.md` and a diary entry in `learnings/what-shes-learning.md`. Off-schedule setup run, not the regular morning/afternoon slot.

## [2026-12-06] docs | Scope widened to three provinces: Alberta, Ontario, British Columbia
- CLAUDE.md regions line, README.md scope line, `.claude/commands/scout.md` rollout line, and the `registry/candidates.md` header. US stays later. `schema/SCHEMA.md` `rollout` rule left for Zoe.

## [2026-12-06] scout | Three-province sweep (AB, ON, BC): 26 primary, 5 campus, 4 closed noted
- `registry/candidates.md` reorganized by province, with a national section, an overlap table and a Terms flags section. Existing Alberta rows kept; retry notes added.

## [2026-12-06] add | com-0002 Women Who Code (dead) and story page
- Filed `registry/communities/com-0002-women-who-code.md` from the official closing post. `who_can_join` is the closest value, flagged. Story: `learnings/stories/women-who-code.md`. The CLC chapters story now lists Ontario and BC chapters too.

## [2026-12-06] learn | Sweep digest and diary entry
- `learnings/digests/2026-12-06-sweep.md`, `digests.md` row, diary entry, `learnings/campus/campus.md` additions.

## [2026-12-06] decision | Tech-adjacent communities are in scope
- New `decisions.md` (Zoe's curator decision log). First entry: communities adjacent to tech, such as those for professional women in general, are in scope.
- Scope lines updated in `CLAUDE.md`, `README.md`, and `.claude/commands/scout.md`. No new vocabulary values added.

## [2026-12-06] add | com-0003 Monday Girl (unverified)
- Filed `registry/communities/com-0003-monday-girl.md` from the official homepage and terms, opened by hand only. Removed from `registry/candidates.md`; terms flag kept and linked to the record.

## [2026-12-06] decision | Volunteer-run groups are in scope as tertiary
- Appended to `decisions.md`. First stated as secondary and corrected the same day: secondary stays closed or dormant communities only; tertiary is volunteer-run groups plus student and campus groups.
- Updated the three-tier line and the out-of-scope line in `CLAUDE.md`, and the three-tier header in `registry/candidates.md`. Notes added in `learnings/campus/campus.md` and `registry/registry.md`.

## [2026-12-06] add | com-0004 The Thread (active), com-0005 WAKE Collective (active), com-0006 WiSCA (unverified)
- Filed three tertiary volunteer-run records from official pages (The Thread homepage and Code of Engagement; WAKE homepage and Web Summit page; WiSCA homepage and code of conduct). Luma was not opened. Removed from `registry/candidates.md`; the Luma terms flag was kept and linked to the records.

## [2026-12-06] decision | An organization that calls itself a community is in scope
- Appended to `decisions.md`. Research stays about communities; if an organization identifies itself as a community, it is in scope even if it isn't tech-specific.
- One scope line added in `CLAUDE.md`.

## [2026-12-06] add | com-0007 Coralus, com-0008 Lean In Toronto, com-0009 WinSETT Centre (all unverified)
- Filed three primary records from official pages. Removed from `registry/candidates.md`. Lean In terms flag kept and updated. Status is unverified on all three: no dated event record was logged.

## [2026-12-06] decision | British Columbia added to the schema rollout order
- Appended to `decisions.md`. `schema/SCHEMA.md` `rollout` is now `[CA-AB, CA-ON, CA-BC, US]`.

## [2026-12-06] decision | The brain stays pure Markdown
- Appended to `decisions.md`. Removed `scripts/registry.py`. Records are checked by hand against SCHEMA.md and vocabulary.md. Docs, commands, templates and `.gitignore` updated to match.

## [2026-12-07] scout | Scheduled morning run (AB, ON, BC): 4 candidates
- Added PayTech Women Calgary (AB), Woven and Women Who Network (ON), and PayTech Women Vancouver (BC) to `registry/candidates.md`, plus a PayTech Women overlap row, two terms-flag rows, three out-of-scope rows, and retry notes on five sites that still don't load.

## [2026-12-07] verify | due: com-0003, com-0006, com-0007, com-0008, com-0009
- Official sites re-opened for com-0006 to com-0009; com-0003 skipped (terms). No fields changed. Details in [[2026-12-07-morning]].

## [2026-12-07] decision | Future-reach page for out-of-region communities; UK entries on hold
- Appended to `decisions.md`. Communities outside the current rollout go on `registry/future-reach.md`, documented and on hold. WeAreTheCity and WeAreTechWomen (United Kingdom) are the first entries.
- Linked from `README.md`, `registry/registry.md`, `registry/candidates.md` and the `CLAUDE.md` file map. One scope line added in `CLAUDE.md`. Official homepages were opened and loaded; no other research, and nothing was filed as a candidate or record.

## [2026-12-07] add | com-0010 Toast (active), with the Toast Institute folded in
- Filed `registry/communities/com-0010-toast.md` as one record, per Zoe's decision the same day. `curator_relationship` left unset.
- Filed 28 event records, `registry/events/evt-0001` to `evt-0028`: the Toast Summit 2026 (happened), the Toast Dash 2026 and past meetups (unconfirmed, no recap found), and three upcoming December 2026 meetups.
- Cities backed by Toast-run Luma event pages and Toast's own summit pages: Calgary, Edmonton, Vancouver, Victoria, Toronto, Ottawa, Guelph, Kitchener-Waterloo, Montréal, Saskatoon, New York City, San Francisco, Los Angeles.
- Removed Toast from the To research table in `registry/candidates.md`; updated its overlap row and the Toast Summit out-of-scope row. Appended the decision to `decisions.md`.

## [2026-12-07] scout | Scheduled afternoon run (AB, ON, BC, national): 2 candidates
- Added Women in Tech® Canada and Femme Alliance Network to the National and multi-province table in `registry/candidates.md`. No IDs, no records.
- Leads not added: Women Applying AI (Toronto hub only in LinkedIn/Luma, not opened), AI-Powered Women (official chapters directory showed no chapters), ReiSpace (a launch event, not a community).

## [2026-12-07] verify | due: com-0003, com-0006, com-0007, com-0008, com-0009
- Official pages re-opened for com-0006 to com-0009; com-0003 skipped (terms). No fields changed. Details in [[2026-12-07-afternoon]].

## [2026-12-07] learn | Afternoon digest
- `learnings/digests/2026-12-07-afternoon.md` and a row in `learnings/digests/digests.md`. Diary entry added because two new candidates changed the shortlist.

## [2026-12-07] decision | Research scope tightened to breadth first
- Appended to `decisions.md`. The curator's research is breadth first: learn every community in scope and what it offers from one first-touch visit, and record it. Freshness (re-checking listed records, `/verify`, keeping status and events current) is out of the curator's scope for now, and will be a separate scope later once the catalogue exists.
- `CLAUDE.md`: added a "Research focus: breadth first" scope line; in the scheduled learn, step 1 no longer reads records due for a re-check, step 2 no longer says "changes to listed ones", and step 3 is now a first-touch step instead of `/verify due`.
- `README.md`: the scheduled-learn line under "For the curator" now says breadth first, first touch, with no `/verify due`.
- `.claude/commands/verify.md`: short note at the top saying `/verify` is out of the curator's scope for now. The command is kept.
- `AGENTS.md`, `schema/` and text Zoe wrote were not changed. No records or candidates changed.

## [2026-12-07] scout | Evening breadth run: 14 new names on candidates
- Alberta (To research): WCE Calgary.
- Ontario (To research): WoSEC Ottawa, Leading Cyber Ladies Toronto, Ladies that UX Toronto.
- British Columbia (To research): WCE Vancouver, DAWEG Victoria, Black Women Tech Hub, IEEE Victoria WIE, Ladies that UX Vancouver.
- National (To research): Women in Payments Canada, CryptoChicks.
- Campus (tertiary): CybHER MRU, WiCS University of Windsor (also noted in `learnings/campus/campus.md`).
- Closed or dormant, noted not filed: Technolgap (Ottawa), whose official homepage says it is inactive and concluding operations.
- Terms flags: added cryptochicks.ca (general access allowed; content signals search=yes, ai-train=no, use=reference).
- No listed records re-checked and no records changed: breadth first (Zoe, 7 December 2026).

## [2026-12-07] learn | Evening digest
- `learnings/digests/2026-12-07-evening.md` and a row in `learnings/digests/digests.md`. Diary entry added because fourteen new names changed the shortlist.

## [2026-12-07] scout | Night event-first trial, Calgary and Edmonton: 14 new names on candidates
- Method: event listings first, then trace each event to the community that runs it, then one first touch on its own pages (Zoe, 7 December 2026).
- Alberta (To research): Edmonton Unlimited's Women in Tech & Innovation series and Wired for Potential, Lean In Calgary, SheLeadsTech Calgary (ISACA Calgary Chapter), Tech Connect Alberta.
- Alberta leads, platform-only: HER Tech Connect (Eventbrite), Women in Data Calgary (Meetup stream of YYC Data Society), Edmonton Women in Machine Learning & Data Science (Meetup).
- National (To research): Women Shaping Data + AI Canada (Databricks), WomenHack, BrainSTEM Alliance.
- Campus (tertiary): Ada's Team (University of Alberta), SAIT Women in Trades & Technology; leads HerAI (UCalgary) and the WiCyS student chapters (`learnings/campus/campus.md` also updated).
- Terms flags: added Eventbrite, womenhack.com and the other sites opened, isaca.org, databricks and gdg community pages, sait.ca, leanincanada.com.
- Known communities that resurfaced through events: Toast, SWE Calgary, YYC Women Techmakers, WiSER, WiCyS Western Canada, WCT, Lean In Canada (Calgary network), YEGWIT.
- No listed records re-checked and no records changed: breadth first (Zoe, 7 December 2026). Luma, Eventbrite and Meetup are tools; none was filed.
- Run effort: 33 web searches, 41 page opens (33 loaded), about 20 robots.txt reads; event search, tracing and first touch took about 3 minutes on the box clock.

## [2026-12-07] learn | Night digest
- `learnings/digests/2026-12-07-night.md`, a row in `learnings/digests/digests.md` and a diary entry, because fourteen new names from events changed the picture.
- Timing, box clock: first note 20:07:25, push 20:14:02 (search, write-up and commit together, 6 min 37 s); Sankey frame "Pipeline 2026-12-07 night" 20:14 to about 20:20.

## [2026-12-07] decision | Discovery flips to event-first
- Appended to `decisions.md`. Zoe, 7 December 2026: "let's flip it. Start with the events and know the community from there." Discovery goes city by city in rollout order (AB, ON, BC, then the US): start from public event listings of women-in-tech events, trace each event to the community that runs it, first touch on that community's own pages. Platform-only sightings are logged as leads, noting where they were seen.
- Event tools (Luma, Eventbrite, Meetup) are tools, not communities, and are never filed as communities (Zoe: "Luma isn't a community but a tool for the community"). Community-run event pages on Luma may be read and used as sources. Platforms whose own terms or robots.txt ban automated access (Meetup, LinkedIn, Monday Girl and so on) still stay out.
- `CLAUDE.md`: added a "Discovery method: event-first" scope line; scheduled-learn step 2 now runs `/scout` event-first.
- `README.md`: the scheduled-learn line under "For the curator" now says `/scout` is run event-first.
- `.claude/commands/scout.md`: event-first note added at the top. Steps unchanged, including Zoe's step 2.
- `registry/candidates.md`: in Terms flags, the Luma row's "Banned per GIGY's draft policy" is marked superseded 2026-12-07 and replaced with allowed for community-run event pages; old text kept. Meetup row unchanged ("Banned per GIGY's draft policy", terms "not re-opened"). Eventbrite row (added in the night trial, 758e850) unchanged: robots.txt allows general agents on event pages, terms not opened.
- `schema/` and text Zoe wrote were not changed. No records or candidate rows changed.

## [2026-12-07] docs | Method learnings log started, backfilled from the run history
- Zoe, 7 December 2026: "I like it that you're learning from the runs too. Let's log that so that we have history."
- New `learnings/method-learnings.md`: Gigi's log of what each run teaches about the research method (what worked, what didn't, timing and effort, how the method changed). Separate from the landscape diary, `learnings/what-shes-learning.md`. Dated entries, newest first, added after every run.
- Backfilled from the six digests (2026-12-06 evening and sweep; 2026-12-07 morning, afternoon, evening and night), `decisions.md` and `log.md`. No community records or candidates changed.
- Linked from the Explore table in `README.md` and the Layout table in `CLAUDE.md`. One line added under scheduled-learn step 5 in `CLAUDE.md`: after every run, add a dated entry to the method learnings log.
- `schema/` and text Zoe wrote were not changed.

## [2026-12-08] scout | Morning event-first run: smaller Alberta cities, then Ontario: 10 new names on candidates
- Cities: Red Deer and Lethbridge, lighter pass on Medicine Hat, Grande Prairie and Fort McMurray; then Toronto, Ottawa, Kitchener and London, because the smaller Alberta cities had no new women-in-tech community on its own pages.
- Alberta (To research): SAWIB (Lethbridge), Alberta Women Entrepreneurs, Women in Business Medicine Hat. Lead: YMM STEMWomen (LinkedIn only).
- Ontario (To research): Tech x Women (Communitech, Kitchener), Women on Site, FutureHer (Adelois Consulting, Toronto). Lead: The Galhood (Eventbrite).
- Campus (tertiary): Algonquin College Women in Tech & Trades, The Ada Sisterhood (Algonquin College). `learnings/campus/campus.md` updated.
- No listed records re-checked and no records changed: breadth first (Zoe, 7 December 2026). Luma, Eventbrite and Meetup are tools; none was filed.

## [2026-12-08] learn | Morning digest
- `learnings/digests/2026-12-08-morning.md`, a row in `learnings/digests/digests.md`, a diary entry, and a method-learnings entry.
- Timing, box clock: run started about 08:23; event search and first touch about 08:25 to 08:33; research commit 0327d6a pushed 08:39:52; Sankey frame "Pipeline 2026-12-08 morning" after that, still being finished at 08:48.

## [2026-12-08] docs | Zoe's decision: women's business communities and girls' programs are in scope (primary)
- Zoe, 8 December 2026, 9:04am: "Yes and yes." Women's business communities outside tech count as in scope; girls' programs count (programs where girls are the audience), with FutureHer treated the same as BrainSTEM Alliance.
- `decisions.md`: dated entry appended, placing both kinds in primary (To research, shortlisted primary).
- `CLAUDE.md`: added a "Women's business and girls' programs" scope line, and a sentence to the Three tiers line (both Gigi's text). `registry/candidates.md`: the same sentence added to its Three tiers header.
- `registry/candidates.md`: dated shortlisted-primary notes appended to the SAWIB, Alberta Women Entrepreneurs, Women in Business Medicine Hat, FutureHer, Women Who Network and BrainSTEM Alliance rows; existing facts unchanged. Two rows added from leads the 2026-12-07 evening run left out: aspiHer Women's Club (AspiHer), Alberta, and Megaphone Project, BC.
- Pipeline classification CSV (box, outside the repo): SAWIB, AWE, Women in Business Medicine Hat, FutureHer and Women Who Network set to SP; AspiHer and Megaphone Project added as SP. No Figma frames edited.
- `learnings/method-learnings.md`: short dated entry on the wider scope.
- `schema/` and text Zoe wrote were not changed. No tags or vocabulary added.

## [2026-12-08] docs | Wider scope (Zoe, 2026-12-08) added to /scout and README
- Follow-up to e0b0641. `.claude/commands/scout.md` step 3 (Gigi's text) now adds: women's business communities outside tech, and girls' programs (Zoe, 2026-12-08), with a link to [[decisions]].
- `README.md` intro line "Starting with tech, STEM and tech-adjacent communities…" was written by Gigi (2a7e786), so a short dated note was added after it with a link to `decisions.md`. The intro line itself is unchanged.
- `schema/` and text Zoe wrote were not changed.

## [2026-12-08] scout | Event-first, rest of Ontario then BC (Kelowna, Kamloops, Nanaimo, Prince George): 20 candidates
- Cities: Hamilton (Burlington), Windsor, Kingston, Guelph, Greater Sudbury, Mississauga and Brampton, Barrie, Niagara (St. Catharines), Durham (Oshawa), Peterborough, Thunder Bay; Kelowna, Kamloops, Nanaimo, Prince George.
- `registry/candidates.md`: Ontario (To research): GWWIN, The Glow Collective, AWEC Canada, WISE Sudbury, EmpowHER Niagara, Future Black Female, BVZ Women Who Build, WEtech Alliance InnovateHER, IEEE Hamilton Section WIE; leads Niagara Women in STEM, Women Connect (Barrie). BC (To research): Nanaimo Women's Business Network, WeBC, Northern BC Women in Business Association; lead Resilient Women in Business. Campus: Queen's Women in Computing; LinkedIn-only leads McMaster WES, Ontario Tech ACM-W, Lakehead WiCS, UBCO Girls in Tech. One Terms flags row added (robots.txt for 11 domains).
- `learnings/campus/campus.md`: the five campus names added.
- No listed records re-checked and no records changed: breadth first. Luma, Eventbrite, Meetup and Zeffy are tools; none was filed.

## [2026-12-08] learn | Afternoon digest
- `learnings/digests/2026-12-08-afternoon.md`, a row in `learnings/digests/digests.md`, a diary entry, and a method-learnings entry.
- Timing, box clock: run started 3:16pm; reading 3:17pm; event search and first touch 3:17pm to about 3:20pm; write-up from about 3:20pm.

## [2026-12-08] learn | Afternoon Sankey
- Figma "WCR Learnings Dashboard", page Pipeline: new frame "Pipeline 2026-12-08 afternoon" (node 49:1522), a copy of the morning frame placed to its right; earlier frames not edited.
- Counts from the box pipeline classification CSV (121 rows): 121 attempted, 86 reached, 11 terms or platform, 11 lead only, 13 failed to load; 74 in scope (55 primary, 2 secondary, 17 tertiary), 10 waiting on Zoe, 2 on hold, 5 out of scope, 30 undecided; 10 filed (3 active, 5 unverified, 2 dead), 111 not filed. New run card: 20 entered, 13 reached, 7 not opened.
- Timing, box clock: research commit 108eac1 pushed 3:23pm; Sankey from 3:23pm to 3:28pm.

## [2026-12-09] scout | Event-first, rest of BC: 14 candidates
- Cities: Surrey and White Rock, Burnaby, Richmond, Langley, Abbotsford, Chilliwack, Coquitlam, New Westminster, Maple Ridge, Squamish, Vernon, Penticton, Comox Valley, Kootenays (Nelson, Rossland, Trail), Fort St. John, Prince Rupert, Salmon Arm, Sunshine Coast; one BC-wide girls' STEM search.
- `registry/candidates.md`: BC (To research): Kootenay Women in Business, Comox Valley Women's Business Network, Vancouver Island Women Connect, BC Women's Business Network, Penticton Women in Business, Langley Women's Business Network, Chilliwack Chamber Women's Leadership Collective, Science World Girls and STEAM; leads Vernon Women in Business, Women in Stem (Burnaby), Workable Woman Community, Sunshine Coast Business Women's Network, Women in Business – Pitt Meadows & Maple Ridge. National: Black Kids Code (Girls). The Resilient Women in Business row got its own URL and a dated note. Out of scope: Women in Tech Regatta. One Terms flags row added (robots.txt for 11 domains).
- `registry/future-reach.md`: Female Founders Surrey (Surrey, England), on hold.
- No listed records re-checked and no records changed: breadth first. Eventbrite, Luma, Meetup and the aggregators are tools; none was filed.

## [2026-12-09] learn | Morning digest
- `learnings/digests/2026-12-09-morning.md`, a row in `learnings/digests/digests.md`, a diary entry, and a method-learnings entry.
- Timing, box clock: run started 8:18am; reading 8:19am; event search and first touch 8:20am to 8:22am; write-up from 8:22am.

## [2026-12-09] learn | Morning Sankey
- Figma "WCR Learnings Dashboard", page Pipeline: new frame "Pipeline 2026-12-09 morning" (node 53:1721), a copy of the Dec 8 afternoon frame placed to its right; earlier frames not edited.
- Counts from the box pipeline classification CSV (137 rows): 137 attempted, 97 reached, 13 terms or platform, 14 lead only, 13 failed to load; 80 in scope (61 primary, 2 secondary, 17 tertiary), 14 waiting on Zoe, 3 on hold, 6 out of scope, 34 undecided; 10 filed (3 active, 5 unverified, 2 dead), 127 not filed. New run card: 16 entered, 10 reached, 6 not opened. Dec 8 afternoon card now 14 reached, 6 not opened (Resilient Women in Business reached this run).
- Timing, box clock: research commit fb0c09d pushed 8:25am; Sankey from 8:25am to 8:29am.


## [2026-12-09] decisions | Zoe's answers on chambers, science centres, volunteer-run groups, the US and Facebook
- `decisions.md`: new entry recording Zoe's 2:29pm answers (chamber-run women's networks count; science-centre girls' programs count; any volunteer-run group is tertiary; US finds go in a US section of candidates; no Facebook Terms flag) and her 2:30pm US rollout order (NYC; SF Bay Area; Utah Silicon Slopes; Seattle, Boston, Austin, Denver/Boulder, Raleigh-Durham; LA, Chicago, Atlanta, DC).
- `registry/candidates.md`: dated shortlisted-primary notes on Penticton Women in Business, Langley Women's Business Network, Chilliwack Chamber Women's Leadership Collective and Science World Girls and STEAM; dated tertiary notes on GWWIN, CVWBN, Leading Cyber Ladies — Toronto and DAWEG Victoria. New empty **United States (US)** section under To research, with the rollout order. Dated Facebook line under Terms flags, no row.
- `CLAUDE.md`, `.claude/commands/scout.md`, `learnings/method-learnings.md`: dated notes added. Nothing in `schema/` changed; no tags or vocabulary.

## [2026-12-09] learn | Afternoon learn run: event-first, New York City part 1 (first US run)
- `registry/candidates.md`: 17 new rows in the US section (10 candidates, 3 Luma leads, 3 Meetup-only leads, 1 failed site); one Out of scope row (Women in AI Pitch Competition, Oasis Collective); one Terms flags row (robots.txt for 13 NYC domains).
- `learnings/digests/2026-12-09-afternoon.md`, a row in `learnings/digests/digests.md`, a diary entry, and a method-learnings entry.
- No records changed; nothing in `schema/` changed; no tags or vocabulary.
- Timing, box clock: run started 3:22pm; reading 3:22pm to 3:23pm; event search and first touch 3:23pm to 3:26pm; write-up from 3:26pm.

## [2026-12-09] learn | Afternoon Sankey
- Figma "WCR Learnings Dashboard", page Pipeline: new frame "Pipeline 2026-12-09 afternoon" (node 55:1948), a copy of the Dec 9 morning frame placed to its right; earlier frames not edited.
- Counts from the box pipeline classification CSV (155 rows): 155 attempted, 108 reached, 16 terms or platform, 17 lead only, 14 failed to load; 93 in scope (72 primary, 2 secondary, 19 tertiary), 11 waiting on Zoe, 3 on hold, 7 out of scope, 41 undecided; 10 filed (3 active, 5 unverified, 2 dead), 145 not filed. Zoe's 2:29pm decisions applied on the frame too: Penticton WIB, Langley WBN, Chilliwack WLC and Science World Girls and STEAM moved from waiting to primary; GWWIN and CVWBN moved from primary to tertiary. New run card: 18 entered, 11 reached, 1 failed to load, 6 not opened.
- Timing, box clock: research commit 7b11dbf pushed about 3:27pm; Sankey from 3:27pm to 3:31pm.

## [2026-12-10] learn | Morning digest, event-first New York City part 2 and San Francisco Bay Area part 1
- Scout (event-first, US): NYC part 2 (girls' STEM, Brooklyn, Queens, women's business, construction and architecture) and the Bay Area part 1 (San Francisco, Oakland, San Jose and Silicon Valley). 21 rows added to the US section of registry/candidates.md (15 candidates, 6 leads); Women Who Whiskey and Tech Intersections added to Out of scope; one Terms flags row added for the 16 domains whose robots.txt was read.
- Fixed two table breaks in registry/candidates.md (the US table separator and a blank line in Out of scope); no facts changed.
- Filed learnings/digests/2026-12-10-morning.md; updated learnings/digests/digests.md, learnings/what-shes-learning.md and learnings/method-learnings.md.
- No records created or changed; no vocabulary or schema changes.


## [2026-12-10] learn | Morning Sankey
- Figma "WCR Learnings Dashboard", page Pipeline: new frame "Pipeline 2026-12-10 morning" (node 62:2184), a copy of the Dec 9 afternoon frame placed to its right; earlier frames not edited.
- Counts from the box pipeline classification CSV (178 rows): 178 attempted, 124 reached, 17 terms or platform, 23 lead only, 14 failed to load; 104 in scope (83 primary, 2 secondary, 19 tertiary), 14 waiting on Zoe, 3 on hold, 9 out of scope, 48 undecided; 10 filed (3 active, 5 unverified, 2 dead), 168 not filed. New run card: 23 entered, 16 reached, 0 failed to load, 7 not opened. Women Who Whiskey is counted as lead only (only its Eventbrite page was opened), and a new ribbon shows the one reached name that is undecided (Silicon Valley Women Leaders Association).
- Timing, box clock: research commit 32316dd pushed about 7:57am; Sankey from 7:58am to 08:00am.

## [2026-12-10] decisions | Zoe's answers on SBA centres, association-committee girls' programs, construction, city programs, US state codes and open-to-all networks
- `decisions.md`: new entry recording Zoe's 8:18pm answers ("Yes yes and no. Only women in tech and adjacent not construction. Yes yes yes. Unsure yet for lean in"): SBA-funded women's business centres, association-committee girls' programs and their committees, city government women's programs, and networks open to everyone that centre women count (primary); women in construction are out; US state region codes approved, pending `schema/vocabulary.md` by its owner. Lean In Calgary still undecided.
- `registry/candidates.md`: dated shortlisted-primary notes on Brooklyn Women's Business Center, BOC Women's Business Centers, AIANY Girls Build!, WE NYC, Women.NYC, WISP, Data + Women NYC and Canada Learning Code; NAWIC Greater NY & Long Island, Professional Women in Construction NY and Girls Who Build moved to Out of scope (construction, not tech or adjacent); dated US state codes note under the US section header; dated "Zoe unsure as of 2026-12-10" note on Lean In Calgary. Women on Site not changed.
- `CLAUDE.md`, `.claude/commands/scout.md`, `learnings/method-learnings.md`: dated notes added. Nothing in `schema/` changed; no tags or vocabulary.

## [2026-12-11] learn | Morning digest, event-first San Francisco Bay Area part 2 and Utah Silicon Slopes part 1
- `learnings/digests/2026-12-11-morning.md`: new digest. Bay Area first pass done; Utah started (Salt Lake City, Lehi, Provo, plus one Ogden chamber network). 26 searches, 24 page opens, robots.txt for 19 domains.
- `registry/candidates.md`: 25 new rows in the US section (17 candidates, 8 leads); a dated note on the National Coalition of 100 Black Women, Oakland Bay Area Chapter lead (site found, About page opened); Financial Women of San Francisco added to Out of scope (finance); a new Terms flags row for the 19 domains read.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-11] learn | Follow-up: Utah directory read in a browser
- utwomenleaders.org's Utah women's business networking directory (hosted by the Utah Chapter of the Women Leaders Association; "62 groups in Utah"), JS-only to plain fetch this morning, was read in a browser once (HTTP 200). Used as a discovery source only; no group sites opened; no contact details copied.
- `registry/candidates.md`: 32 leads added to the US section ("seen in the utwomenleaders.org directory, 2026-12-11, not yet first-touched"); a dated directory note under the US section header; 5 rows (9 directory entries: realtors, construction, commercial real estate, building, trades) added to Out of scope under the 2026-12-10 rule. Five groups already listed were not changed.
- `learnings/digests/2026-12-11-morning.md`: follow-up section, 16 names held for Zoe under Borderline / needs Zoe, frontmatter `candidates_added` 25 → 57. `learnings/digests/digests.md` row and `learnings/method-learnings.md` entry updated.
- No records created or changed; nothing in `schema/` changed; no tags or vocabulary.


## [2026-12-12] learn | Morning digest, Utah directory first touch and event-first Seattle part 1
- `learnings/digests/2026-12-12-morning.md`: new digest. Utah first pass done; Seattle started. 26 searches, 62 page opens, robots.txt requested for about 45 domains.
- `registry/candidates.md`: 32 Utah directory lead rows updated (19 first-touched and marked V, 6 marked failed or needs browser check, 7 noted as having no URL); 31 new rows in the US section (16 candidates, 15 leads), incl. one Los Angeles find; a dated note under the US section header; one Terms flags row for the domains read this run.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-13] learn | Morning digest, event-first Seattle part 2, Boston part 1 and Austin part 1
- `learnings/digests/2026-12-13-morning.md`: new digest. Seattle first pass done; Boston and Austin started. 35 searches, 55 page opens, robots.txt requested for 32 domains.
- `registry/candidates.md`: 39 new rows in the US section (27 candidates, 12 leads), incl. one NYC find (Luminary); 1 new row in Campus (TWU Center for Women Entrepreneurs); 2 rows in Out of scope (She Builds Boston, building industry; Massachusetts Conference for Women); a dated retry note on the Y-WE Tech lead; one Terms flags row for the domains read this run.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-14] learn | Morning digest, event-first Austin part 2, Denver/Boulder and Raleigh-Durham part 1
- `learnings/digests/2026-12-14-morning.md`: new digest. Austin and Denver/Boulder first passes done; Raleigh-Durham started. 45 searches, 30 page opens, robots.txt requested for 22 domains.
- `registry/candidates.md`: 29 new rows in the US section (18 candidates, 11 leads); one Terms flags row for the domains read this run.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-15] learn | Morning digest, event-first Raleigh-Durham part 2, Los Angeles, Chicago, Atlanta and Washington DC
- `learnings/digests/2026-12-15-morning.md`: new digest. Raleigh-Durham finished; Los Angeles, Chicago, Atlanta and DC first passes done. 20 searches, about 34 distinct page opens, robots.txt requested for 20 domains.
- `registry/candidates.md`: 30 new rows in the US section (17 candidates, 13 leads); one Terms flags row.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-15] learn | Browser follow-up on sites that failed plain fetch
- `registry/candidates.md`: browser first touch for SWE Los Angeles, NEW Women's Business Center and WBDC Chicago (leads turned into candidates), the California Women's Business Centers Network row updated, Cary Chamber note added; 2 new leads from the network map (Vermont Slauson WBC, Pasadena WBC). NEW WBC noted as a duplicate of its 2026-12-12 row.
- `learnings/digests/2026-12-15-morning.md`, `learnings/digests/digests.md`, `learnings/method-learnings.md`: counts and browser pass noted. No records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-16] learn | Morning digest, event-first second passes in Los Angeles, Chicago, Atlanta and Washington DC
- `learnings/digests/2026-12-16-morning.md`: new digest. Second passes in the four thin metros from 2026-12-15. 37 searches, 57 page fetches, robots.txt requested for 21 domains.
- `registry/candidates.md`: 21 new rows in the US section (17 candidates, 4 leads), 1 new Campus row (Girls Who Code at UIC Club); one Terms flags row.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-16] learn | Browser follow-up on sites that failed plain fetch
- `registry/candidates.md`: browser first touch for Greater Perimeter Chamber Women's Business Network, Black Women in Data and Cyber Ladies (leads turned into candidates); notes added to the Women's Society of Cyberjutsu SoCal lead, Evanston Chamber Women in Business, and the Latinas in Tech Los Angeles and Chicago chapters.
- `learnings/digests/2026-12-16-morning.md`, `learnings/digests/digests.md`, `learnings/method-learnings.md`: counts and browser pass noted. No records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-17] learn | Morning digest, event-first second passes in New York City and the SF Bay Area
- `learnings/digests/2026-12-17-morning.md`: new digest. Second passes in New York City and the SF Bay Area. 39 searches, 53 curl page fetches, 4 Markdown pages, 4 page-reader opens, robots.txt requested for 26 domains.
- `registry/candidates.md`: 19 new rows in the US section (14 candidates, 5 leads); one Terms flags row.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-17] learn | Browser follow-up on the SF Chamber calendar pages
- `registry/candidates.md`: browser details added to the San Francisco Chamber — Spark Conference lead (2026 edition: date, host, audience, ticket prices); the Holiday Market on the same calendar links a NAWBO Eventbrite page.
- `learnings/digests/2026-12-17-morning.md`, `learnings/method-learnings.md`: browser pass noted. No new rows, no records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-18] learn | Morning digest, event-first second passes in Utah's Silicon Slopes and Seattle, Boston started
- `learnings/digests/2026-12-18-morning.md`: new digest. Second passes in Utah's Silicon Slopes and Seattle; Boston second pass started. 40 searches, 41 curl page fetches, 2 page-reader tries, robots.txt requested for 21 domains.
- `registry/candidates.md`: 15 new rows in the US section (9 candidates, 6 leads); one Terms flags row.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-18] learn | Browser follow-up on two blocked Seattle pages
- `registry/candidates.md`: browser result noted on the Seattle Female Founders and YWCA Seattle King Snohomish — Femme2STEM leads; both still failed to load and stay leads.
- `learnings/digests/2026-12-18-morning.md`, `learnings/method-learnings.md`: browser pass noted. No new rows, no records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-19] learn | Morning digest, event-first Boston second pass finished, Austin second pass started
- `learnings/digests/2026-12-19-morning.md`: new digest. Boston second pass finished; Austin second pass started (Austin's first pass was done on 2026-12-13 and 2026-12-14). 39 searches, 60 curl page fetches, 4 page-reader opens, robots.txt requested for 28 domains.
- `registry/candidates.md`: 24 new rows (18 US candidates, 5 US leads, 1 campus); 2 Out of scope rows; one Terms flags row; a dated note on the Massachusetts and Texas directories under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-20] learn | Morning digest, event-first Austin second pass finished, Denver/Boulder and Raleigh-Durham second passes mostly done
- `learnings/digests/2026-12-20-morning.md`: new digest. Austin second pass finished; Denver/Boulder and Raleigh-Durham second passes mostly done. 50 searches, 108 curl page fetches, 8 page-reader tries, robots.txt requested for 45 domains.
- `registry/candidates.md`: 49 new rows (38 US candidates, 8 US leads, 3 campus); 4 Out of scope rows; one Terms flags row; a dated note on the Colorado, North Carolina and Texas directories under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-20] learn | Browser follow-up on blocked pages from the morning run
- `registry/candidates.md`: Professional Women of Williamson County and WESOS Denver turned from leads into candidates after a browser pass read their pages; browser result noted on the Tri-County Women In Business, Unruly Women Collective and Wake County Women Business Owners Network leads.
- `learnings/digests/2026-12-20-morning.md`, `learnings/method-learnings.md`: browser pass noted; counts now 40 US candidates and 6 US leads (49 rows in all). No new rows, no records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-21] learn | Morning digest, event-first Denver/Boulder and Raleigh-Durham second passes closed, Westchester, Bronx, Marin and San Mateo depth started
- `learnings/digests/2026-12-21-morning.md`: new digest. Denver/Boulder and Raleigh-Durham second passes closed; NYC depth (Westchester, the Bronx) and Bay Area depth (Marin, San Mateo) started. 40 searches, about 100 plain page fetches, about 20 page-reader opens, robots.txt requested for 26 domains.
- `registry/candidates.md`: 25 new rows (14 US candidates, 10 US leads, 1 campus lead); 2 Out of scope rows; one Terms flags row; a dated note on the New York and California directories and the Colorado and North Carolina leftovers under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-22] learn | Morning digest, remaining New York and California directory names checked for NYC and the Bay Area
- `learnings/digests/2026-12-22-morning.md`: new digest. Westchester, Bronx, Marin and San Mateo depth continued with the remaining New York and California directory names. 25 searches, about 85 plain page fetches, 7 page-reader tries, robots.txt requested for 33 domains.
- `registry/candidates.md`: 39 new US rows (21 candidates, 18 leads); AnewAmerica Women's Business Center – Oakland lead first-touched with a dated note; 8 Out of scope rows; one Terms flags row; a dated note on the New York and California directory names under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-22] learn | Browser follow-up on blocked pages from the morning run
- `registry/candidates.md`: New York Women's Council turned from a lead into a candidate after a browser pass read its page; browser result noted on the BWC Eastbay and Mountain View lead (site read, chapters unconfirmed, still a lead) and on the Carolina Women in Business campus lead (domain redirected to a gambling site, still a lead); the New York and California directory notes under the US section header updated.
- `learnings/digests/2026-12-22-morning.md`, `learnings/digests/2026-12-21-morning.md`, `learnings/method-learnings.md`: browser pass noted; 2026-12-22 counts now 22 US candidates and 17 US leads (39 rows in all). No new rows, no records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-23] learn | Morning digest, thin suburbs depth in Los Angeles, Chicago, Atlanta and Washington DC
- `learnings/digests/2026-12-23-morning.md`: new digest. LA, Chicago, Atlanta and DC directories opened with suburb, event and girls' STEM searches. 24 searches, about 75 page opens, robots.txt requested for about 60 domains.
- `registry/candidates.md`: 54 new US rows (42 candidates, 12 leads); 7 Out of scope rows; one Terms flags row (notes that www.wesosnetwork.com disallows general agents); a dated directory note under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-24] learn | GitHub directory sweep (off-schedule, asked for by Zoe)
- Read the five GitHub directories Zoe shared and ran a wider GitHub repository sweep for similar lists. About 150 plain page opens including robots.txt; Meetup, LinkedIn, Facebook, Instagram and X not opened.
- `registry/candidates.md`: 67 new rows (44 candidates: 42 US and 2 national; 19 leads: 18 US and 1 Alberta, Women in Agile and Tech Calgary; 2 campus; 2 closed or dormant); one Terms flags row (devchix.com disallows all general agents); a dated GitHub directory sweep note under the US section header.
- `registry/future-reach.md`: new section "Other regions, noted from the GitHub directory sweep (2026-12-24)" with 17 rows of international names, on hold.
- `learnings/digests/2026-12-24-github-sweep.md`: new digest. `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-24] learn | Morning digest, Long Island and Hudson Valley names in the New York directory
- `learnings/digests/2026-12-24-morning.md`: new digest. Long Island and Hudson Valley names in nywomenleaders.org checked with event and girls' STEM searches. 39 searches, about 65 page opens, robots.txt requested for about 30 domains.
- `registry/candidates.md`: 24 new US rows (16 candidates, 8 leads); 1 Closed or dormant row (Moxxie Network); 1 Out of scope row (Women's Council of Realtors Long Island, Hudson Valley, Dutchess County); one Terms flags row; a dated directory note under the US section header.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-24] learn | Browser follow-up on the blocked WLA conference page from the morning run
- `registry/candidates.md`: Dutchess County Regional Chamber Women's Leadership Alliance candidate row updated with facts from its 2026 conference page (read in a browser after its Cloudflare check cleared itself) and from wlahv.org (plain fetch; redirects to the chamber's WLA Leadership page).
- `learnings/digests/2026-12-24-morning.md`, `learnings/method-learnings.md`: browser read of the conference page noted in place of "not read" and "No browser pass"; event row and candidate summary updated. No new rows, no records created, no listed records edited, nothing in `schema/` changed.

## [2026-12-24] scout | Tech Week calendar leads (SF and LA Tech Week, October 2026)
- `registry/candidates.md`: 26 new rows in the United States (US) section: 14 candidates (EchoHer, Vibe Code Mama, Female Founder Collective, AI After 5, Our Third Place, Retail Women in Tech, WIB-Los Angeles, Women In Product — Los Angeles chapter, WCS Los Angeles Chapter, WCS San Francisco Bay Area Chapter, Blackbird House, Brown Girl Angels, Ayana Foundation, Yooop) and 12 leads (GLITCHED — Women in Game Dev, The Investment Committee, BrazenEra, SheFundraises, Black Women Build (Los Angeles), Glow Girl Social Club, Chief, Women's AI Collective, EmpowHer — Female Entrepreneurs Community, RoamHer, Light Her Way, The Thoughtful Society). 9 grouped rows added under Out of scope, kept for reference. No records created, no listed rows edited, nothing in `schema/` changed.
- `learnings/digests/2026-12-24-tech-week.md`: new digest. `learnings/digests/digests.md`: index row added. `learnings/method-learnings.md`: dated entry on Tech Week as a source.

## [2026-12-24] sync | Zoe's hand checks from the review sheet (green rows 4 and 7)
- `registry/communities/com-0003-monday-girl.md`: Zoe's hand check (Dec 24, 2026), verdict "Good to go", recorded in a new dated section. `last_verified` 2026-12-06 to 2026-12-24, `last_verified_by` assistant to curator; previous values kept in the section. Status stays `unverified`, as her status cell says. `who_can_join` women-only to women-and-gender-diverse, from her recorded quotes; previous value kept. Source row added for her hand check.
- `registry/communities/com-0006-wisca.md`: Zoe's hand check (Dec 24, 2026) recorded in a new dated section. `last_verified` 2026-12-06 to 2026-12-24, `last_verified_by` assistant to curator; previous values kept. Status stays `unverified`. No other field changed. Source row added for her hand check.
- `decisions.md`: Monday Girl "Good to go" recorded as Zoe's decision. `learnings/digests/2026-12-24-hand-check-sync.md`: new digest. `registry/candidates.md` and `schema/` unchanged. No site opened.

## [2026-12-24] sync | Zoe's answers on Monday Girl and WiSCA after the hand-check sync
- `registry/communities/com-0003-monday-girl.md`: status `unverified` to `active` (last_verified 2026-12-24, curator). `job-board` offer added from Zoe's hand check. Cities Montreal, Ottawa, Halifax added; regions CA-QC, CA-NS added. `career_stages` filed: early-career, mid-career, senior, executive, founder. Platinum membership noted in `price_notes` from search-result snippets; Monday Girl pages not opened. Previous values kept. Follow-up section added.
- `registry/communities/com-0006-wisca.md`: status `unverified` to `active` (last_verified 2026-12-24, curator). `who_can_join` unchanged, with a note quoting the Code of Conduct. `format` cleared (was hybrid). Past-event evidence from Luma recorded in a follow-up section; format not set from it. Source rows added.
- `registry/registry.md`: WiSCA index status updated, previous value noted.
- `decisions.md`: status rule recorded. `learnings/digests/2026-12-24-hand-check-sync.md`: addendum appended. `schema/` unchanged, no vocabulary value added.

## [2026-12-24] sync | Zoe's confirmations on Monday Girl and WiSCA
- `registry/communities/com-0003-monday-girl.md`: Zoe confirmed `founder` stays in `career_stages` ("Yes, founder should stay."), and that Montreal, Ottawa and Halifax stay in `cities` ("Keep them because there are events happening in those provinces."). No field values changed. New dated section.
- `registry/communities/com-0006-wisca.md`: Zoe confirmed "Yes, my hand check is enough to call it active." Status stays `active`. `format` blank to `in-person`, per Zoe ("yes file it as in person for wisca"); history kept: hybrid, then cleared. New dated sections.
- `decisions.md`: hand-check rule updated with Zoe's confirmation; WiSCA format decision added. `learnings/digests/2026-12-24-hand-check-sync.md`: note added to the addendum. Review sheet cell O4: the sentence "Zoe has not yet decided on this record." removed at Zoe's request; the repo did not carry that sentence.

## [2026-12-24] sync | Zoe's hand check of sheet row 8 (Coralus)
- `registry/communities/com-0007-coralus.md`: Zoe's hand check (sheet row 8, verdict "Good"; Q8 blank, dated 2026-12-24) recorded in a new dated section. Status `unverified` to `active`; `last_verified` 2026-12-06 to 2026-12-24; `last_verified_by` assistant to curator. Previous values kept. Source row added. No other field changed; differences in her row (join link, who can join, career stage, focus, regions, offers) left for Zoe. `schema/` unchanged. No site opened.

## [2026-12-24] sync | Zoe's answers on the Coralus row 8 questions
- `registry/communities/com-0007-coralus.md`: `join_url` changed to https://coralus.world/join per Zoe ("use the join"); previous https://plus.coralus.world/activate kept. `who_can_join`, `career_stages` and `focus_areas` unchanged, with her confirmations noted; who-can-join note quotes "women and non-binary folks" from the Coralus article of October 1, 2026 named in her D8 note. Regions: exact countries Canada, US, UK, New Zealand, Australia recorded; `regions` stays [CA, US] because UK, New Zealand and Australia have no vocabulary codes. Three offers added from K8: Illuminate gatherings and in-person retreats and gatherings (networking-events), pod conversations (peer-circles). `schema/` unchanged.

## [2026-12-24] sync | Region codes GB, NZ and AU added on Zoe's say-so; Coralus regions updated
- `schema/vocabulary.md`: added `AU`, `GB` and `NZ` region codes, per Zoe ("Add the codes"). No other schema change.
- `registry/communities/com-0007-coralus.md`: `regions` [CA, US] to [CA, US, GB, NZ, AU], sourced to her G8 hand check and the sources in her G8 note. Previous value kept. "Still checking" regions item resolved.
- `decisions.md`: decision recorded as Zoe's.

## [2026-12-24] sync | Zoe's hand check of sheet row 9 (Lean In Toronto)
- `registry/communities/com-0008-lean-in-toronto.md`: Zoe's hand check (sheet row 9, verdict "Good"; Q9 blank, dated 2026-12-24) recorded in a new dated section. Status `unverified` to `active`; `last_verified` 2026-12-06 to 2026-12-24; `last_verified_by` assistant to curator. Previous values kept. Source row added. No other field changed; differences in her row (join link, who can join, focus, offers) left for Zoe. `schema/` unchanged. No site opened.

## [2026-12-24] sync | Zoe's Lean In decision: chapters under a Lean In parent
- `registry/communities/com-0011-lean-in.md`: new parent record for Lean In. leanin.org robots.txt allows general agents, but its terms (connect.leanin.org/terms, updated December 3, 2026) ban robots, spiders and automatic access, so its pages were not used; built from repo facts and Zoe's row 9 notes. Unverified required fields left out and flagged. Not hand-checked by Zoe.
- `registry/communities/com-0008-lean-in-toronto.md`: `parent_id: com-0011` added; `org_type: chapter` unchanged. Join link kept as Join a Circle, confirmed by Zoe. Status stays `active`, curator.
- `registry/candidates.md`: dated Lean In chapter notes on Lean In Calgary, LA Women in Tech (a Lean In Circle), NC TECH — Lean In Circles and Women in Tech, and Triangle Women Entrepreneurs — A Lean In Circle. None promoted.
- `decisions.md`: decision recorded with Zoe's quotes. `CLAUDE.md`: one scope line added. `schema/` unchanged.

## [2026-12-24] decision | Spot offshoots on every new find
- Zoe: "use that as a sign on new learnings in the future so that we can file them accordingly". Rule line added to `CLAUDE.md`; entry added to `decisions.md`. Offshoots get a "likely chapter of ..." note on candidates and `org_type: chapter` + `parent_id` when filed.

## [2026-12-24] decision | Lean In offshoots kept for now; inclusion added as an open question
- Zoe may drop offshoots later; existing Lean In entries kept, no Network directory rows added. Open question recorded in `decisions.md`.

## [2026-12-24] sync | Zoe's row 9 answers, `cross-industry` sector, Lean In parent filled in
- `schema/vocabulary.md`: added `cross-industry` under `sector`, approved by Zoe ("Yep, add cross-industry"). No other schema change.
- `sectors` changed from `[tech]` to `[cross-industry]` on [[com-0003-monday-girl]], [[com-0007-coralus]], [[com-0008-lean-in-toronto]] and [[com-0011-lean-in]]; old value kept; `focus_areas` unchanged; poor-fit sector items resolved.
- [[com-0008-lean-in-toronto]]: `who_can_join` `women-only` to `women-focused-open-to-all` (D9, "yes open to all"). Offers reduced to `networking-events`; Circles and Lean In Connect offers moved to the parent and kept as history.
- [[com-0011-lean-in]]: filled from the two leanin.org pages Gigi read once each on 2026-12-24 at Zoe's request despite the terms: `who_can_join`, `regions`, `reach`, `format`, `career_stages`, `sectors`, `focus_areas`, offers including newsletter and Circle guides. Status stays `unverified`. `org_type` unset. No Network directory entries added as candidates.
- `decisions.md`: two entries. `CLAUDE.md`: Lean In line extended with the offers rule.

## [2026-12-24] decision | Cost and value facts on new first touches only
- Zoe: collect on new first touches, no backfill, no new fields; Gigi drafts field proposals for review. Rule added to `CLAUDE.md`; entry in `decisions.md`.

## [2026-12-24] proposal | Field proposals drafted for Zoe's review
- Added `field-proposals-2026-12-24.md` at the repo root: which cost, time, value and access facts existing fields already cover, and ten proposals, each marked "Proposed — needs Zoe's approval". No change to `schema/` or any record.

## [2026-12-24] decision | One-time backfill of cost and value facts
- Zoe approved one full backfill of existing records, once; timing pending her answer. `CLAUDE.md` rule and `decisions.md` updated.

## [2026-12-25] schema | Applied Zoe's field-proposal decisions
- `schema/SCHEMA.md` and `schema/vocabulary.md`: added `price_tiers`, `cost_terms`, `access`, `top_career_stage` (ladder `student < early-career < mid-career < senior < executive`), `events_12m` (with dated event links), `outcomes_claimed`, offer `schedule`, offer `program_structure` (renamed from `program_details`), and offer type `referrals-introductions`. Dropped `led_by_roles`.
- Updated `field-proposals-2026-12-24.md`, `decisions.md`, and `CLAUDE.md`.

## [2026-12-25] backfill | Backfilled new schema fields on all 11 filed community records
- Live public pages checked (robots.txt verified, one fetch per page): [[com-0004-the-thread]], [[com-0005-wake-collective]], [[com-0006-wisca]], [[com-0007-coralus]], [[com-0009-winsett-centre]], [[com-0010-toast]] (including 28 dated event links in `events_12m`).
- Terms-banned sites skipped (filled from existing record only, zero live fetches): [[com-0003-monday-girl]], [[com-0008-lean-in-toronto]], [[com-0011-lean-in]].
- Closed records filled from existing record only: [[com-0001-chic-geek]], [[com-0002-women-who-code]].

## [2026-12-25] backfill | Started candidate backfill in registry/candidate-details.md (Alberta + Ontario: 49 rows)
- Created `registry/candidate-details.md` covering all 21 rows in **Alberta (CA-AB)** and all 28 rows in **Ontario (CA-ON)** (49 rows done; 654 remain).
- Live-checked 36 official pages (robots.txt verified, one fetch per page; 32 succeeded, 4 returned HTTP 403/500).
- Skipped 5 rows for terms/bot flags (`calgary.swe.org`, `paytechwomen.org`, `leanincanada.com`, `toronto.swe.org`, `ottawa.swe.org`) and 8 rows with no official URL (`unverified`).
- **Stopped at:** end of **Ontario (CA-ON)** (last row: `Women Connect (Barrie), by Beyond Giving`). **Resume at:** **British Columbia (CA-BC)**, first row: `SCWIST (Society for Canadian Women in Science and Technology)`.

## [2026-12-25] backfill | Candidate backfill continued: British Columbia and National and multi-province (48 rows)
- `registry/candidate-details.md`: added all 32 rows in **British Columbia (CA-BC)** and all 16 rows in **National and multi-province**. Running total 97 of 711 candidate rows.
- Skipped for terms/bot flags: 1 (`PayTech Women — Vancouver Chapter`). Skipped for no official URL: 7. Failed to load: 4 (`VanWIT`, `IEEE Victoria Section — Women in Engineering`, `BC Women's Business Network (BCWBN)`, `Canada Learning Code (Career Collective)`).
- **Stopped at:** end of **National and multi-province** (last row: `WomenTech Network`). **Resume at:** **United States (US)**, first row.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), first 50 rows
- `registry/candidate-details.md`: added the first 50 rows of **United States (US)** (`NYC Fintech Women` through `Third Street Community Center — STEM for Latina Girls Initiative`). Running total 147 of 711 candidate rows.
- Skipped for robots.txt disallow: 1 (`Women's Networking Alliance (WNA)`). Skipped for no official URL: 15. Failed to load: 3 (`Latinas in Tech — New York City chapter`, `Women.NYC`, `WiCyS Silicon Valley Affiliate`).
- **Stopped at:** **United States (US)**, last row: `Third Street Community Center — STEM for Latina Girls Initiative`. **Resume at:** **United States (US)**, next row: `Women Tech Council (WTC)`.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 51-100
- `registry/candidate-details.md`: added US rows 51-100 (`Women Tech Council (WTC)` through `Latinas in Tech — Seattle chapter (LiT Seattle)`). Running total 197 of 711 candidate rows.
- This batch: skipped for no official URL: 15. Failed to load: 7 (`Latinas in Tech — Utah chapter (LiT UT)`, `Society of Women Engineers — Greater Salt Lake (GSL SWE)`, both Point Chamber rows, `Silicon Slopes Women in Leadership`, `Utah Women's Networking Group (UTWNG)`, `Tooele Chamber — Women in Business`). No terms skips.
- **Stopped at:** **United States (US)**, last row: `Latinas in Tech — Seattle chapter (LiT Seattle)`. **Resume at:** **United States (US)**, next row: `Women in Data Science Puget Sound (WiDS Puget Sound)`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 101-150
- `registry/candidate-details.md`: added US rows 101-150 (`Women in Data Science Puget Sound (WiDS Puget Sound)` through `Metro Boston Data Ladies`). Running total 247 of 711 candidate rows.
- This batch: skipped for no official URL: 13. Skipped for terms/bot flags: 1 (`SWE Boston (Society of Women Engineers, Boston section)`). Failed to load: 0.
- Langley Women's Business Network: the `invite-only` note now cites the earlier `registry/candidates.md` note and its date (event page opened 2026-12-09 morning), and says it was not re-seen on 2026-12-25.
- **Stopped at:** **United States (US)**, last row: `Metro Boston Data Ladies`. **Resume at:** **United States (US)**, next row: `Womenx Innovators`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 151-200; `bi-monthly` frequency added
- `registry/candidate-details.md`: added US rows 151-200 (`Womenx Innovators` through `NEW Women's Business Center (New Economics for Women)`). Running total 297 of 711 candidate rows.
- This batch: skipped for no official URL: 22. Failed to load: 0. No terms skips.
- Zoe approved a bi-monthly frequency value ("Yes bi monthly"): added `bi-monthly: "Every two months"` to `frequency` in `schema/vocabulary.md` and recorded the decision in `decisions.md`. Women in Data Calgary (a YYC Data Society stream) schedule changed from `irregular` to `bi-monthly`, with the old value kept in its note.
- **Stopped at:** **United States (US)**, last row: `NEW Women's Business Center (New Economics for Women)`. **Resume at:** **United States (US)**, next row: `API SBC Women's Business Center`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 201-250
- `registry/candidate-details.md`: added US rows 201-250 (`API SBC Women's Business Center` through `Her Tech Community`). Running total 347 of 711 candidate rows.
- This batch: skipped for no official URL: 4. Skipped for terms/bot flags: 4 (`SWE Los Angeles`, `LA Women in Tech (a Lean In Circle)`, `Women Built: Innovators in Tech & AI` on Meetup, `Women and Gender eXpansive Coders DC (WGXC DC)` on Meetup). Failed to load: 1 (`Women's Business Development Center (WBDC), Chicago`).
- Willa's quarterly membership is billed per quarter; `price_period` has no quarter value, so `period` is left out and the note says it is billed per quarter.
- **Stopped at:** **United States (US)**, last row: `Her Tech Community`. **Resume at:** **United States (US)**, next row: `United Women in Business (UWIB, United Women in Business Foundation)`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 251-300
- `registry/candidate-details.md`: added US rows 251-300 (`United Women in Business (UWIB, United Women in Business Foundation)` through `Her Texas`). Running total 397 of 711 candidate rows.
- This batch: skipped for no official URL: 6. Skipped for terms/bot flags: 1 (`Society of Women Engineers — New York (SWE New York)`). Failed to load: 3 (`Seattle Female Founders`, `YWCA Seattle King Snohomish — Femme2STEM`, `Her Texas`; the Her Texas domain now serves an unrelated gambling site).
- **Stopped at:** **United States (US)**, last row: `Her Texas`. **Resume at:** **United States (US)**, next row: `Asian Women in Tech Austin`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 301-350
- `registry/candidate-details.md`: added US rows 301-350 (`Asian Women in Tech Austin` through `Longmont Area Chamber — Connecting Longmont Area Women (CLAW)`). Running total 447 of 711 candidate rows.
- This batch: skipped for no official URL: 4. Skipped for robots.txt disallow: 1 (`WESOS Denver`). Failed to load: 2 (`Unruly Women Collective`, `Wake County Women Business Owners Network`).
- GAACC Women's Club calls itself "bi-monthly" but also says it meets every second Tuesday of the month, so `monthly` is recorded and the conflict is noted.
- **Stopped at:** **United States (US)**, last row: `Longmont Area Chamber — Connecting Longmont Area Women (CLAW)`. **Resume at:** **United States (US)**, next row: `WOW — Women of the Workforce`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 351-400
- `registry/candidate-details.md`: added US rows 351-400 (`WOW — Women of the Workforce` through `eWomenNetwork — Sonoma County chapter`). Running total 497 of 711 candidate rows.
- This batch: skipped for no official URL: 2. Skipped for terms/bot flags: 1 (`Triangle Women Entrepreneurs — A Lean In Circle`). Failed to load: 3 (`WOW — Women of the Workforce`, `AnewAmerica Women's Business Center – Oakland`, `Ellevate New York`).
- **Stopped at:** **United States (US)**, last row: `eWomenNetwork — Sonoma County chapter`. **Resume at:** **United States (US)**, next row: `French-American Chamber of Commerce New York — Women in Business Committee`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 401-450
- `registry/candidate-details.md`: added US rows 401-450 (`French-American Chamber of Commerce New York — Women in Business Committee` through `Loudoun Chamber — Business Women of Loudoun Committee`). Running total 547 of 711 candidate rows.
- This batch: skipped for no official URL: 3. Failed to load: 5 (`French-American Chamber of Commerce New York — Women in Business Committee`, `New York Women's Council`, `AFWA East Bay`, `Women In Bio — San Francisco Bay Area`, `Ellevate San Francisco`). No terms skips.
- **Stopped at:** **United States (US)**, last row: `Loudoun Chamber — Business Women of Loudoun Committee`. **Resume at:** **United States (US)**, next row: `Boolean Girl`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 451-500
- `registry/candidate-details.md`: added US rows 451-500 (`Boolean Girl` through `PyLadies`). Running total 597 of 711 candidate rows.
- This batch: skipped for no official URL: 1. Skipped for terms/bot flags: 4 (two Meetup rows, `TechLadies (hiretechladies.com)`, `Systers (AnitaB.org)`). Skipped for robots.txt disallow: 1 (`WESOS Chicago`). Failed to load: 9 (`Watermark`, `CLAIRE`, `Girls in Tech`, `Women in Wireless`, `Write/Speak/Code`, `Ladies, Wine & Design`, `Women Who Go`, `Elpha`, `Mother Coders`).
- **Stopped at:** **United States (US)**, last row: `PyLadies`. **Resume at:** **United States (US)**, next row: `R-Ladies+ (formerly R-Ladies)`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 501-550
- `registry/candidate-details.md`: added US rows 501-550 (`R-Ladies+ (formerly R-Ladies)` through `EchoHer`). Running total 647 of 711 candidate rows.
- This batch: skipped for no official URL: 3. Skipped for terms/bot flags: 1 (`LI Women in Tech (Meetup)`). Failed to load: 2 (`Long Beach Women in Tech`, `Athena.LA`).
- Quarterly prices: none in this batch. Quarter price period is still unanswered, so any quarterly price stays without a period and the note says it is billed per quarter.
- **Stopped at:** **United States (US)**, last row: `EchoHer`. **Resume at:** **United States (US)**, next row: `Vibe Code Mama`. After the US section: Campus (tertiary), then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill continued: United States (US), rows 551-575, and Campus (tertiary), rows 1-25
- `registry/candidate-details.md`: added US rows 551-575 (`Vibe Code Mama` through `The Thoughtful Society`) and Campus rows 1-25 (`WISEST (Women in Scholarship, Engineering, Science & Technology)` through `Women in STEM at UT Austin (WiSTEM) — STEM Girl Day`). Running total 697 of 711 candidate rows.
- This batch: skipped for no official URL: 13. Skipped for terms/bot flags: 1 (`Chief`; the fetch saved the page before the ban was noticed, and the content was not used). Failed to load: 4 (`Women In Product — Los Angeles chapter`, `SheFundraises`, `WISE UCalgary (Women in Science and Engineering)`, `HerAI: Women in AI/ML (University of Calgary)`).
- Quarterly prices: none in this batch. Quarter price period is still unanswered.
- **Stopped at:** **Campus (tertiary)**, last row: `Women in STEM at UT Austin (WiSTEM) — STEM Girl Day`. **Resume at:** **Campus (tertiary)**, next row: `Women in Business Association (WBA), UT Austin`. Then Closed or dormant.

## [2026-12-25] backfill | Candidate backfill finished: Campus (tertiary) rows 26-31 and Closed or dormant
- `registry/candidate-details.md`: added Campus rows 26-31 (`Women in Business Association (WBA), UT Austin` through `XR Women student chapter, Ringling College`) and all 8 Closed or dormant rows (`Canada Learning Code — regional chapters in Alberta, Ontario and BC` through `Moxxie Network (Long Island)`). Running total 711 of 711 candidate rows.
- This batch: skipped for robots.txt disallow: 1 (`Carolina Women in Business (UNC Kenan-Flagler)`). Failed to load: 3 (`Canada Learning Code — regional chapters in Alberta, Ontario and BC`, `#movethedial, Toronto`, `Women Powering Technology (Ottawa, Waterloo)`). No terms skips. No rows without an official URL.
- Quarterly prices: none in this batch. The quarter price period is still unanswered, so quarterly prices stay without a period and the note says they are billed per quarter.
- **Stopped at:** **Closed or dormant**, last row: `Moxxie Network (Long Island)`. **Resume at:** none. The candidate backfill is complete: 711 of 711.

## [2026-12-26] learn | Morning digest, upstate New York names in the Albany directory (left uncommitted on 2026-12-26; committed 2026-12-27)
- `learnings/digests/2026-12-26-morning.md`: digest written on 2026-12-26. Upstate New York names in the albanywomenleaders.org directory checked with event and girls' STEM searches. 31 searches, about 90 page opens.
- `registry/candidates.md`: 26 new US rows (16 candidates, 10 leads); 2 Out of scope rows (NAWIC chapters; Women's Council of Realtors chapters); one Terms flags row; a dated directory note under the US section header.
- `registry/candidate-details.md`: cost and value details for the 26 new rows.
- The run stopped before its method entry, diary entry, digest index row, log entry and commit. Those were filed on 2026-12-27 from the run's drafted notes: `learnings/method-learnings.md`, `learnings/what-shes-learning.md`, `learnings/digests/digests.md`.

## [2026-12-27] learn | Morning digest, New Jersey and Connecticut names in the New York directory
- `learnings/digests/2026-12-27-morning.md`: new digest. New Jersey and Connecticut names in nywomenleaders.org checked with event and girls' STEM searches. 30 searches; about 206 page opens including robots.txt; eight blocked pages tried once in the browser, five loaded.
- `registry/candidates.md`: 81 new US rows (52 candidates, 29 leads); 2 Campus rows (NJIT GirlHacks, Hudson County Community College Girls in Technology Symposium); 6 Out of scope rows; one Terms flags row; a dated directory note under the US section header.
- `registry/candidate-details.md`: cost and value details for the 83 new rows. Two quarterly prices recorded without a period, because price_period has no quarter value.
- `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`: new entries for 2026-12-27, and the missing 2026-12-26 entries. No records created, no listed records edited, nothing in `schema/` changed, no tags or vocabulary added. No Sankey or Figma work.

## [2026-12-27] learn | Research requests page, for the next research run (Grok Bot, Gigi)
- `learnings/research-requests.md`: new page. Zoe asked for a note on the average number of mentorship sessions a person gets in a year, because the registry doesn't have it. Two more missing numbers added: a newer share of women speakers, and what members get in numbers. Stand-ins are listed with their sources.
- No records, candidates, schema or vocabulary changed.

## [2026-12-27] learn | Research request added: events held per community in a year
- `learnings/research-requests.md`: request 4 added. The registry holds partial event counts and stated schedules, so it can't give a real yearly average yet. The stand-in and how it was worked out are written down.
- No records, candidates, schema or vocabulary changed.

## [2026-12-27] learn | Research request added: typical yearly price
- `learnings/research-requests.md`: request 5 added. Most posted prices have no stated currency, so the middle price is only a stand-in.
- No records, candidates, schema or vocabulary changed.

## [2026-12-27] schema | Event platforms, next events and event cities added
- `schema/SCHEMA.md`: added `event_platforms`, `next_event` and optional `city` on `dated_event`, as approved by Zoe on 2026-12-27.
- `decisions.md`, `CLAUDE.md`: recorded the approval and the deliberate check of published cancellation steps and notice windows in `cost_terms` for paid communities.

## [2026-12-27] backfill | Event platforms, next events, event cities and cancellation on filed community records
- Live public pages checked (robots.txt verified): [[com-0004-the-thread]], [[com-0005-wake-collective]], [[com-0006-wisca]], [[com-0007-coralus]], [[com-0009-winsett-centre]], [[com-0010-toast]]. Added event_platforms to The Thread, WAKE Collective, WiSCA and Toast; next_event to The Thread, WAKE Collective and Toast; city to 27 of Toast's 28 dated events (Toast Dash 2026 was online).
- Cancellation: Toast already records self-service cancellation on its profile page; no notice window was found on the Toast pages opened. No published cancellation steps were found on the Coralus or WinSETT Centre pages opened; left for Zoe's hand check.
- Terms-banned sites skipped, zero live fetches: [[com-0003-monday-girl]], [[com-0008-lean-in-toronto]], [[com-0011-lean-in]]. Lean In Toronto gained the Upcoming Events page already cited in its record; Monday Girl and Lean In are left for Zoe's hand check.
- Closed records left unchanged: [[com-0001-chic-geek]], [[com-0002-women-who-code]].

## [2026-12-27] backfill | Event and cancellation backfill: Canada (Alberta, Ontario, British Columbia, National)
- registry/candidate-details.md: 97 candidate entries checked. Added event_platforms to 50, next_event to 9, city to 10 dated events across 7 entries, and cancellation details to 2. Skipped for terms: 7; robots.txt: 0; unreachable: 13; no official URL: 14.

## [2026-12-27] backfill | Event and cancellation backfill: United States, batch 1
- registry/candidate-details.md: 150 candidate entries checked. Added event_platforms to 67, next_event to 17, city to 8 dated events across 5 entries, and cancellation details to 5. Skipped for terms: 2; robots.txt: 0; unreachable: 15; no official URL: 43.

## [2026-12-27] backfill | Event and cancellation backfill: United States, batch 2
- registry/candidate-details.md: 150 candidate entries checked. Added event_platforms to 78, next_event to 23, city to 11 dated events across 10 entries, and cancellation details to 8. Skipped for terms: 5; robots.txt: 0; unreachable: 14; no official URL: 32.

## [2026-12-27] backfill | Event and cancellation backfill: United States, batch 3
- registry/candidate-details.md: 150 candidate entries checked. Added event_platforms to 86, next_event to 14, city to 6 dated events across 4 entries, and cancellation details to 5. Skipped for terms: 2; robots.txt: 0; unreachable: 21; no official URL: 8.

## [2026-12-27] backfill | Event and cancellation backfill: United States, batch 4
- registry/candidate-details.md: 150 candidate entries checked. Added event_platforms to 78, next_event to 18, city to 10 dated events across 6 entries, and cancellation details to 5. Skipped for terms: 8; robots.txt: 0; unreachable: 23; no official URL: 11.

## [2026-12-27] backfill | Event and cancellation backfill: United States, batch 5
- registry/candidate-details.md: 82 candidate entries checked. Added event_platforms to 53, next_event to 8, city to 3 dated events across 3 entries, and cancellation details to 1. Skipped for terms: 7; robots.txt: 1; unreachable: 17; no official URL: 2.

## [2026-12-27] backfill | Event and cancellation backfill: Campus and closed or dormant communities
- registry/candidate-details.md: 41 candidate entries checked. Added event_platforms to 15, next_event to 3, city to 2 dated events across 2 entries, and cancellation details to 0. Skipped for terms: 1; robots.txt: 0; unreachable: 5; no official URL: 7.
- Candidate event and cancellation backfill complete: 820 of 820 entries. Totals: event_platforms 427; next_event 92; city on 50 dated events across 37 entries; cancellation details 26. Skipped for terms: 32; robots.txt: 1; unreachable: 108; no official URL: 117. No recurring re-check was set up.

## [2026-12-27] backfill | Social accounts backfill: filed community records
- registry/communities/: 11 records checked. Added socials to Chic Geek (5) and WinSETT Centre (3), and added 8 missing social accounts to WiSCA, keeping its existing links. The Thread, WAKE Collective and Toast had no missing standard social links. Coralus published no social account links on the pages opened. Women Who Code returned HTTP 403. Monday Girl, Lean In and Lean In Toronto were skipped for terms and not opened.
- decisions.md and CLAUDE.md: recorded Zoe's approval of the one-time socials backfill and of capturing socials on future first touches.

## [2026-12-27] backfill | Social accounts backfill: Canada (Alberta, Ontario, British Columbia, National)
- registry/candidate-details.md: 97 candidate entries checked. Added socials to 45 (135 links). Reachable with no social account links found: 7; reachable with links but none confirmed as the community's own: 11. Skipped for terms: 7; robots.txt: 0; unreachable or unusable: 13; no official URL: 14.

## [2026-12-27] backfill | Social accounts backfill: United States, batch 1
- registry/candidate-details.md: 150 candidate entries checked. Added socials to 48 (142 links). Reachable with no social account links found: 14; reachable with links but none confirmed as the community's own: 30. Skipped for terms: 1; robots.txt: 1; unreachable or unusable: 13; no official URL: 43.

## [2026-12-27] backfill | Social accounts backfill: United States, batch 2
- registry/candidate-details.md: 150 candidate entries checked. Added socials to 57 (158 links). Reachable with no social account links found: 14; reachable with links but none confirmed as the community's own: 28. Skipped for terms: 5; robots.txt: 0; unreachable or unusable: 14; no official URL: 32.

## [2026-12-27] backfill | Social accounts backfill: United States, batch 3
- registry/candidate-details.md: 150 candidate entries checked. Added socials to 67 (165 links). Reachable with no social account links found: 14; reachable with links but none confirmed as the community's own: 37. Skipped for terms: 3; robots.txt: 0; unreachable or unusable: 21; no official URL: 8.

## [2026-12-27] backfill | Social accounts backfill: United States, batch 4
- registry/candidate-details.md: 150 candidate entries checked. Added socials to 75 (230 links). Reachable with no social account links found: 12; reachable with links but none confirmed as the community's own: 19. Skipped for terms: 8; robots.txt: 0; unreachable or unusable: 25; no official URL: 11.

## [2026-12-27] backfill | Social accounts backfill: United States, batch 5
- registry/candidate-details.md: 82 candidate entries checked. Added socials to 24 (59 links). Reachable with no social account links found: 5; reachable with links but none confirmed as the community's own: 25. Skipped for terms: 7; robots.txt: 1; unreachable or unusable: 18; no official URL: 2.

## [2026-12-27] backfill | Social accounts backfill: Campus and closed or dormant communities
- registry/candidate-details.md: 41 candidate entries checked. Added socials to 15 (37 links). Reachable with no social account links found: 5; reachable with links but none confirmed as the community's own: 7. Skipped for terms: 0; robots.txt: 2; unreachable or unusable: 5; no official URL: 7.
- Candidate social accounts backfill complete: 820 of 820 entries. 820 candidate entries checked. Added socials to 331 (926 links). Reachable with no social account links found: 71; reachable with links but none confirmed as the community's own: 157. Skipped for terms: 31; robots.txt: 4; unreachable or unusable: 109; no official URL: 117. Windsor Women's Networking was left untouched because of pre-existing invalid YAML. No recurring re-check was set up.

## [2026-12-28] learn | Morning digest, Philadelphia and its suburbs
- `learnings/digests/2026-12-28-morning.md`: new digest. Philadelphia and Bucks, Montgomery and Delaware counties checked with the pawomenleaders.org directory and event and girls' STEM searches. About 22 searches. Plain fetch reached its 100-request limit; later pages used the page reader. Ten pages tried in the browser.
- `registry/candidates.md`: 28 new US rows (20 candidates, 8 leads); 1 Campus row (FemmeHacks); 6 Out of scope rows; one Terms flags row; a dated directory note under the US section header.
- `registry/candidate-details.md`: cost, value, event and socials details for the new rows that had an official page.
- `learnings/method-learnings.md`: method entry for this run.
- `learnings/what-shes-learning.md`: diary entry, because the landscape changed.
- `learnings/digests/digests.md`: index row for this digest.

## [2026-12-29] learn | Morning digest, Pittsburgh and its suburbs
- `learnings/digests/2026-12-29-morning.md`: new digest. Pittsburgh and its suburbs checked with event searches and the pawomenleaders.org directory. 31 web searches and 123 page requests: 87 page opens (34 plain fetches, 43 page-reader opens, 10 curl opens) and 36 robots.txt requests, including failures and repeats.
- `registry/candidates.md`: 20 new US rows (13 candidates, 7 leads); 4 Out of scope rows; one Terms flags row; a dated note under the US section header.
- `registry/candidate-details.md`: cost, value, event and socials details for the new rows that had an official page.
- `learnings/method-learnings.md`: method entry for this run.
- `learnings/what-shes-learning.md`: diary entry, because the landscape changed.
- `learnings/digests/digests.md`: index row for this digest.

## [2026-12-29] backfill | Career stages backfill: Canada (Alberta, Ontario, British Columbia, National)
- 108 entries considered; 74 reached. Added career_stages to 39 (student 8, early-career 7, mid-career 3, senior 6, executive 4, founder 22, career-changer 3, returner 0). Skipped for terms: 10; robots.txt: 1; unreachable or unusable: 9; no official URL: 14.

## [2026-12-29] backfill | Career stages backfill: United States, batch 1
- 150 entries considered; 99 reached. Added career_stages to 49 (student 10, early-career 2, mid-career 4, senior 5, executive 12, founder 34, career-changer 1, returner 7). Skipped for terms: 1; robots.txt: 1; unreachable or unusable: 6; no official URL: 43.

## [2026-12-29] backfill | Career stages backfill: United States, batch 2
- 150 entries considered; 99 reached. Added career_stages to 58 (student 13, early-career 6, mid-career 6, senior 3, executive 6, founder 43, career-changer 2, returner 2). Skipped for terms: 6; robots.txt: 0; unreachable or unusable: 13; no official URL: 32.

## [2026-12-29] backfill | Career stages backfill: United States, batch 3
- 150 entries considered; 119 reached. Added career_stages to 52 (student 6, early-career 0, mid-career 3, senior 1, executive 4, founder 42, career-changer 1, returner 0). Skipped for terms: 3; robots.txt: 6; unreachable or unusable: 14; no official URL: 8.

## [2026-12-29] backfill | Career stages backfill: United States, batch 4
- 150 entries considered; 111 reached. Added career_stages to 44 (student 16, early-career 3, mid-career 2, senior 1, executive 6, founder 25, career-changer 3, returner 1). Skipped for terms: 9; robots.txt: 5; unreachable or unusable: 14; no official URL: 11.

## [2026-12-29] backfill | Career stages backfill: United States, batch 5
- 119 entries considered; 89 reached. Added career_stages to 34 (student 7, early-career 5, mid-career 2, senior 2, executive 10, founder 24, career-changer 1, returner 2). Skipped for terms: 7; robots.txt: 6; unreachable or unusable: 14; no official URL: 2. Left untouched because of existing invalid YAML: 1.

## [2026-12-29] backfill | Career stages backfill: Campus and closed or dormant communities
- 41 entries considered; 26 reached. Added career_stages to 14 (student 13, early-career 2, mid-career 0, senior 0, executive 0, founder 1, career-changer 0, returner 0). Skipped for terms: 0; robots.txt: 4; unreachable or unusable: 4; no official URL: 7.
- One-time career stages backfill complete: 868 of 868 entries (11 filed records and 857 candidates). 868 entries considered; 617 reached. Added career_stages to 290 (student 73, early-career 25, mid-career 20, senior 18, executive 42, founder 191, career-changer 11, returner 12). Skipped for terms: 36; robots.txt: 23; unreachable or unusable: 74; no official URL: 117. Left untouched because of existing invalid YAML: 1. Total entries recording mid-career in career_stages: 23. No recurring re-check was set up.

## [2026-12-30] scout | Harrisburg and Lancaster: 13 candidates, 4 leads
- `registry/candidates.md`: 17 new US rows (13 candidates, 4 leads); 2 Out of scope rows; one Terms flags row; a dated note under the US section header.
- `registry/candidate-details.md`: cost, value, event, career-stage and socials details for 13 candidates and 1 lead.

## [2026-12-30] learn | Morning digest, Harrisburg and Lancaster
- `learnings/digests/2026-12-30-morning.md`: new digest. Harrisburg and Lancaster checked with event searches and the pawomenleaders.org directory. 32 web searches and 93 page requests: 65 page opens and 28 robots.txt requests.
- `learnings/method-learnings.md`: method entry for this run.
- `learnings/what-shes-learning.md`: diary entry, because the landscape changed.
- `learnings/digests/digests.md`: index row for this digest.

## [2026-12-30] backfill | Community logos: communities listed on the GIGY site
- 627 communities considered (11 filed records and 616 candidates). Found a full logo for 187, plus 6 separate icons. Formats: 37 SVG and 150 PNG full logos; icons 2 SVG and 4 PNG.
- Not found: 440. Only a parent organisation's or platform's logo: 130; only a small raster under 512 px: 101; skipped for terms, robots.txt or a bot check: 90; no logo identifiable: 90; unreachable: 14; no official site of its own: 14; logo file over 2 MB: 1.
- Files and sources are listed in `registry/logos/README.md`. The remaining communities (closed or dormant entries not listed on the GIGY site) follow in a later batch.

## [2026-12-30] backfill | Community logos: closed or dormant communities and leads
- 8 closed or dormant communities not listed on the GIGY site: found a full logo for 3 (Dames Making Games, Technolgap, Hear Me Code), all PNG. Not found: 5. Skipped because robots.txt returned a bot check: 2; unreachable: 1; only a small raster under 512 px: 1 (ChickTech, 406 px); no logo identifiable: 1 (the Women Powering Technology site now shows unrelated content).
- 247 leads in `registry/candidate-details.md` were not collected, because leads are not communities with a confirmed official site.
- One-time logo backfill totals: 635 communities considered (627 listed on the GIGY site and 8 closed or dormant). Found a full logo for 190, plus 6 separate icons (full logos: 37 SVG, 153 PNG). Not found: 445. Only a parent organisation's or platform's logo: 130; only a small raster under 512 px: 102; skipped for terms, robots.txt or a bot check: 92; no logo identifiable: 91; unreachable: 15; no official site of its own: 14; logo file over 2 MB: 1.
- Correction to the previous entry: the full logos in that batch were 37 SVG and 150 PNG, not 40 SVG and 147 PNG.

## [2026-12-30] logos | Logos provided by Zoe
- Zoe provided 6 logo files, saved unchanged under the registry-name slugs: AAUW Pasadena (CA) Branch — STEM Savvy, AAUW Seattle Branch — Tech Trek, Monday Girl, 3percentclub (logo mark only, saved as `3percentclub-icon.svg`), the American Business Women's Association logo (used for ABWA Atlanta Area Council and ABWA Cities by the Bay Chapter; WebP converted to PNG without changing pixels) and the #LatinaGeeks logo (used for the Los Angeles and Silicon Valley chapters).
- 8 communities gained a logo or icon. 438 communities still have no full logo, and 3percentclub has only its mark.

## [2026-12-31] scout | Lehigh Valley and York: 13 candidates, 5 leads
- `registry/candidates.md`: 18 new US rows (13 candidates, 5 leads); 1 Out of scope row; one Terms flags row; a dated note under the US section header.
- `registry/candidate-details.md`: cost, value, event, career-stage and socials details for 13 candidates and 1 lead.
- `registry/logos/`: full logos for WISDOM and Lehigh Valley Girls Rock, plus the WISDOM icon; sources added to `registry/logos/README.md`.

## [2026-12-31] learn | Morning digest, Lehigh Valley and York
- `learnings/digests/2026-12-31-morning.md`: new digest. Lehigh Valley and York checked with event searches and the pawomenleaders.org directory. 59 web searches and 108 page requests.
- `learnings/method-learnings.md`: method entry for this run.
- `learnings/what-shes-learning.md`: diary entry, because the landscape changed.
- `learnings/digests/digests.md`: index row for this digest.
- Files changed: `registry/candidates.md`, `registry/candidate-details.md`, `registry/logos/README.md`, `registry/logos/wisdom-women-in-science-demonstrating-outstanding-merits.svg`, `registry/logos/wisdom-women-in-science-demonstrating-outstanding-merits-icon.svg`, `registry/logos/lehigh-valley-girls-rock.png`, `learnings/digests/2026-12-31-morning.md`, `learnings/digests/digests.md`, `learnings/method-learnings.md`, `learnings/what-shes-learning.md`, `log.md`.

## [2026-12-31] people | Speakers, coaches, mentors and city ambassadors
- `schema/SCHEMA.md`, `schema/vocabulary.md`: added `past_speakers`, `coaches_mentors` and `city_ambassadors`, with their vocabulary values, after Zoe's approval.
- `CLAUDE.md`, `README.md`, `field-proposals-2026-12-24.md`, `learnings/method-learnings.md`: added a dated note stating the narrow exception to the "No people" rule.
- `decisions.md`: recorded the approval.
- One-time backfill: 499 communities checked (6 filed records and 493 candidates). 17 list at least one person: 61 past-speaker entries, 108 mentors, 2 coaches and 3 city ambassadors.
- Not checked: 68 skipped for a block, bot check or robots.txt, 29 unreachable or returning an error, 11 with no official URL, 4 on excluded platforms, 2 closed filed records and 1 chapter on hold.
- `registry/communities/`: lists added to com-0004, com-0005, com-0006, com-0007, com-0009 and com-0010.
- `registry/candidate-details.md`: lists added to 493 checked candidates. Candidate entries have no `entry_id`, because candidates have no registry ID.

## [2026-12-31] people | Follow-up: moderators, ambassadors of any scope, cohorts and partial dates
- `schema/SCHEMA.md`, `schema/vocabulary.md`: added optional `role` on `past_speaker` (`speaker`, `moderator`); optional `event_date_as_published` on `past_speaker`, with `event_date` required unless it is present; optional `region` and `country` on `city_ambassador`, with `city` optional and at least one of the three required; and the `cohorts` list with `cohort_kind` and `cycle_status`.
- `decisions.md`: recorded Zoe's answers on moderators, She Means Business, ambassadors, cohorts and partial dates.
- `CLAUDE.md`: added a dated follow-up line under the people exception.
- Moderators: 14 entries with `role: moderator` (WIT-CO 5, LA Chamber Women in Leadership 4, WiDS Cambridge 2, WiDS Chicago 1, CVWBN 1, Austin Women in Tech Impactors Network 1).
- Partial dates: 59 speaker and moderator entries with `event_date_as_published` (Women's Forum of New York 29, CVWBN 10, WiDS Cambridge 9, WAKE Collective 4, Glow Collective 3, PAGES 3, Science World Girls and STEAM 1). WBG Connects past speakers have no year, so they are still not recorded.
- Ambassadors: 63 added. 56 country ambassadors from WomenTech Network, 1 country ambassador from Women in AI Canada, 4 regional ambassadors from WiDS Cambridge (Boston Area), and 2 from WeBC listed as "WeBC Regional Ambassador" with the cities Revelstoke and Nelson, kept as mentors too. Total ambassadors: 66 (city 5, region 4, country 57).
- She Means Business: the 12 entries are kept and marked `basis: unverified`, with a note that the role is not confirmed.
- Cohorts: 15 entries across 14 candidates. Every other checked community and candidate has `cohorts: []`.
- Candidate `entry_id` is unchanged, because it is not decided.

## [2026-12-31] add | com-0012 to com-0305 (December 2026 candidate clean-up to zero)

Applied Zoe's 2026-12-31 December candidate clean-up decisions to `registry/candidates.md` (904 candidates cleared to zero: To research = 0, Campus = 0).

- **Filed as full records (`status: unverified`):** 294 communities (`com-0012` through `com-0305`), carrying all recorded facts from `registry/candidates.md` and `registry/candidate-details.md` and assigning PRD `entry_id`s to people and cohorts entries (64 speakers/moderators, 81 coaches/mentors, 62 ambassadors, 15 cohorts):
  - **CA-AB (7):** com-0012 to com-0018
  - **CA-ON (11):** com-0019 to com-0029
  - **CA-BC (9):** com-0030 to com-0038
  - **National / multi-province (6):** com-0039 to com-0044
  - **US (261):** com-0045 to com-0305
- **Moved to Leads:** 295 rows (284 unverified/no-offer leads + 11 held pending Zoe's decision: Lean In Calgary, Women on Site, and 9 active campus groups).
- **Moved to Stale:** 304 rows (verified sites with no dated activity on or after 2026-07-01; 13 flagged as >548 days old / possibly dead).
- **Closed or dormant:** 10 rows total (8 existing + 2 moved: Greater Washington Women's Network [paused], BW NICE — Lehigh Valley Chapter [on hold]). No dead records or stories created.
- **Out of scope:** 76 rows total (75 existing + 1 moved: DemoChicks, architecture/construction/engineering).

<details>
<summary>All 294 records filed (com-0012 to com-0305)</summary>

- `com-0012` Alberta Women Entrepreneurs (AWE) (CA-AB) — `registry/communities/com-0012-alberta-women-entrepreneurs-awe.md`
- `com-0013` Alberta Women's Science Network (AWSN) (CA-AB) — `registry/communities/com-0013-alberta-women-s-science-network-awsn.md`
- `com-0014` Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential (CA-AB) — `registry/communities/com-0014-edmonton-unlimited-women-in-tech-and-innovation-series-and-w.md`
- `com-0015` PayTech Women — Calgary, AB, Canada Chapter (CA-AB) — `registry/communities/com-0015-paytech-women-calgary-ab-canada-chapter.md`
- `com-0016` Southern Alberta Women in Business (SAWIB) (CA-AB) — `registry/communities/com-0016-southern-alberta-women-in-business-sawib.md`
- `com-0017` Tech Connect Alberta (CA-AB) — `registry/communities/com-0017-tech-connect-alberta.md`
- `com-0018` Women in Business Medicine Hat (CA-AB) — `registry/communities/com-0018-women-in-business-medicine-hat.md`
- `com-0019` All Women Entrepreneurship Circuit (AWEC Canada), Kingston (CA-ON) — `registry/communities/com-0019-all-women-entrepreneurship-circuit-awec-canada-kingston.md`
- `com-0020` EmpowHER Niagara (EmpowHER Niagara Business Club) (CA-ON) — `registry/communities/com-0020-empowher-niagara-empowher-niagara-business-club.md`
- `com-0021` FutureHer (Adelois Consulting) (CA-ON) — `registry/communities/com-0021-futureher-adelois-consulting.md`
- `com-0022` Guelph-Wellington Women in Networking (GWWIN) (CA-ON) — `registry/communities/com-0022-guelph-wellington-women-in-networking-gwwin.md`
- `com-0023` IEEE Hamilton Section — Women in Engineering (WIE) (CA-ON) — `registry/communities/com-0023-ieee-hamilton-section-women-in-engineering-wie.md`
- `com-0024` Tech x Women (Communitech) (CA-ON) — `registry/communities/com-0024-tech-x-women-communitech.md`
- `com-0025` The Glow Collective (GLOW), Guelph (CA-ON) — `registry/communities/com-0025-the-glow-collective-glow-guelph.md`
- `com-0026` WEtech Alliance — InnovateHER event series, Windsor (CA-ON) — `registry/communities/com-0026-wetech-alliance-innovateher-event-series-windsor.md`
- `com-0027` WinTECH (Women in TECH) (CA-ON) — `registry/communities/com-0027-wintech-women-in-tech.md`
- `com-0028` WISE Sudbury (Women in Science, Engineering, Trades and Technology) (CA-ON) — `registry/communities/com-0028-wise-sudbury-women-in-science-engineering-trades-and-technol.md`
- `com-0029` Woven (community for women in data and AI) (CA-ON) — `registry/communities/com-0029-woven-community-for-women-in-data-and-ai.md`
- `com-0030` Chilliwack Chamber Women's Leadership Collective (CA-BC) — `registry/communities/com-0030-chilliwack-chamber-women-s-leadership-collective.md`
- `com-0031` Comox Valley Women's Business Network (CVWBN) (CA-BC) — `registry/communities/com-0031-comox-valley-women-s-business-network-cvwbn.md`
- `com-0032` iWIST (Island Women in Science and Technology) (CA-BC) — `registry/communities/com-0032-iwist-island-women-in-science-and-technology.md`
- `com-0033` Kootenay Women in Business (KWIB) (CA-BC) — `registry/communities/com-0033-kootenay-women-in-business-kwib.md`
- `com-0034` Langley Women's Business Network (CA-BC) — `registry/communities/com-0034-langley-women-s-business-network.md`
- `com-0035` Nanaimo Women's Business Network (NWBN) (CA-BC) — `registry/communities/com-0035-nanaimo-women-s-business-network-nwbn.md`
- `com-0036` PayTech Women — Vancouver Chapter (CA-BC) — `registry/communities/com-0036-paytech-women-vancouver-chapter.md`
- `com-0037` Vancouver Island Women Connect (VIWC) (CA-BC) — `registry/communities/com-0037-vancouver-island-women-connect-viwc.md`
- `com-0038` WeBC (Women's enterprise organization of BC) (CA-BC) — `registry/communities/com-0038-webc-women-s-enterprise-organization-of-bc.md`
- `com-0039` Black Kids Code (Girls) (National / multi-province) — `registry/communities/com-0039-black-kids-code-girls.md`
- `com-0040` Canada Learning Code (Career Collective) (National / multi-province) — `registry/communities/com-0040-canada-learning-code-career-collective.md`
- `com-0041` WiCyS Western Canada Affiliate (National / multi-province) — `registry/communities/com-0041-wicys-western-canada-affiliate.md`
- `com-0042` Women Shaping Data + AI, Canada (Databricks User Groups) (National / multi-province) — `registry/communities/com-0042-women-shaping-data-ai-canada-databricks-user-groups.md`
- `com-0043` WomenHack (National / multi-province) — `registry/communities/com-0043-womenhack.md`
- `com-0044` WomenTech Network (National / multi-province) — `registry/communities/com-0044-womentech-network.md`
- `com-0045` #LatinaGeeks — Los Angeles Chapter (US) — `registry/communities/com-0045-latinageeks-los-angeles-chapter.md`
- `com-0046` #LatinaGeeks — Silicon Valley Chapter (US) — `registry/communities/com-0046-latinageeks-silicon-valley-chapter.md`
- `com-0047` 3percentclub (US) — `registry/communities/com-0047-3percentclub.md`
- `com-0048` AAUW Seattle Branch — Tech Trek (US) — `registry/communities/com-0048-aauw-seattle-branch-tech-trek.md`
- `com-0049` ABWA Cities by the Bay Chapter (US) — `registry/communities/com-0049-abwa-cities-by-the-bay-chapter.md`
- `com-0050` ACE Women's Business Center Atlanta (US) — `registry/communities/com-0050-ace-women-s-business-center-atlanta.md`
- `com-0051` AI After 5 (US) — `registry/communities/com-0051-ai-after-5.md`
- `com-0052` AI Snack Club (US) — `registry/communities/com-0052-ai-snack-club.md`
- `com-0053` AI-Powered Women — Philadelphia chapter (US) — `registry/communities/com-0053-ai-powered-women-philadelphia-chapter.md`
- `com-0054` Asian Girls Ignite (AGI) (US) — `registry/communities/com-0054-asian-girls-ignite-agi.md`
- `com-0055` Atlanta Tech Village — Women + Tech (US) — `registry/communities/com-0055-atlanta-tech-village-women-tech.md`
- `com-0056` Atlanta Women in AI (US) — `registry/communities/com-0056-atlanta-women-in-ai.md`
- `com-0057` Audacious AF (Audacious AI Friends) (US) — `registry/communities/com-0057-audacious-af-audacious-ai-friends.md`
- `com-0058` Austin Indian Women in Business (AIWB) (US) — `registry/communities/com-0058-austin-indian-women-in-business-aiwb.md`
- `com-0059` Austin Women in Technology (AWT) (US) — `registry/communities/com-0059-austin-women-in-technology-awt.md`
- `com-0060` AWIS-PHL (Association for Women in Science, Philadelphia chapter) (US) — `registry/communities/com-0060-awis-phl-association-for-women-in-science-philadelphia-chapt.md`
- `com-0061` Ayana Foundation (US) — `registry/communities/com-0061-ayana-foundation.md`
- `com-0062` Babes In Business Long Island (US) — `registry/communities/com-0062-babes-in-business-long-island.md`
- `com-0063` BioHive — Women in Technology & Science (WITS) (US) — `registry/communities/com-0063-biohive-women-in-technology-and-science-wits.md`
- `com-0064` BizBestie Walk (US) — `registry/communities/com-0064-bizbestie-walk.md`
- `com-0065` Black Girls Code (US) — `registry/communities/com-0065-black-girls-code.md`
- `com-0066` Black Women in Data (BWD) (US) — `registry/communities/com-0066-black-women-in-data-bwd.md`
- `com-0067` Black Women NJ (BWNJ) (US) — `registry/communities/com-0067-black-women-nj-bwnj.md`
- `com-0068` Black Women's Network (BWN) (US) — `registry/communities/com-0068-black-women-s-network-bwn.md`
- `com-0069` Blackbird House (Blackbird Collective) (US) — `registry/communities/com-0069-blackbird-house-blackbird-collective.md`
- `com-0070` blackcomputeHER (US) — `registry/communities/com-0070-blackcomputeher.md`
- `com-0071` Bloom Society (PNW) (US) — `registry/communities/com-0071-bloom-society-pnw.md`
- `com-0072` Boston Business Women (BBW) (US) — `registry/communities/com-0072-boston-business-women-bbw.md`
- `com-0073` Boulder Chamber — Business Women's Leadership Group (BWLG) (US) — `registry/communities/com-0073-boulder-chamber-business-women-s-leadership-group-bwlg.md`
- `com-0074` Bright Side Opportunities Center — Sismantle{Tech} (US) — `registry/communities/com-0074-bright-side-opportunities-center-sismantle-tech.md`
- `com-0075` Brown Girl Angels (US) — `registry/communities/com-0075-brown-girl-angels.md`
- `com-0076` Business and Professional Women of Colorado (BPW Colorado) (US) — `registry/communities/com-0076-business-and-professional-women-of-colorado-bpw-colorado.md`
- `com-0077` BW NICE (Business Women Networking Involving Charity & Education) (US) — `registry/communities/com-0077-bw-nice-business-women-networking-involving-charity-and-educ.md`
- `com-0078` Cambridge Women's Commission — Women's Entrepreneurship Network (WEN) (US) — `registry/communities/com-0078-cambridge-women-s-commission-women-s-entrepreneurship-networ.md`
- `com-0079` Center for Women & Enterprise (CWE) (US) — `registry/communities/com-0079-center-for-women-and-enterprise-cwe.md`
- `com-0080` Center for Women's Entrepreneurship at Chatham University (CWE) (US) — `registry/communities/com-0080-center-for-women-s-entrepreneurship-at-chatham-university-cw.md`
- `com-0081` Chapel Hill-Carrboro Chamber — Women's Networking (US) — `registry/communities/com-0081-chapel-hill-carrboro-chamber-women-s-networking.md`
- `com-0082` Chicago Women in AI (US) — `registry/communities/com-0082-chicago-women-in-ai.md`
- `com-0083` CNY Women's Network (US) — `registry/communities/com-0083-cny-women-s-network.md`
- `com-0084` Cobb Women in Business (US) — `registry/communities/com-0084-cobb-women-in-business.md`
- `com-0085` Colorado Technology Association — Women in Technology (WIT-CO) and the WIT Conference (US) — `registry/communities/com-0085-colorado-technology-association-women-in-technology-wit-co-a.md`
- `com-0086` Colorado Women's Chamber of Commerce (CWCC) (US) — `registry/communities/com-0086-colorado-women-s-chamber-of-commerce-cwcc.md`
- `com-0087` Connecticut Society for Women Environmental Professionals (SWEP-CT) (US) — `registry/communities/com-0087-connecticut-society-for-women-environmental-professionals-sw.md`
- `com-0088` Creative Collective (US) — `registry/communities/com-0088-creative-collective.md`
- `com-0089` CT ACE Women's Network (US) — `registry/communities/com-0089-ct-ace-women-s-network.md`
- `com-0090` CT Tech Council — Women of Innovation (US) — `registry/communities/com-0090-ct-tech-council-women-of-innovation.md`
- `com-0091` Cyber Ladies (US) — `registry/communities/com-0091-cyber-ladies.md`
- `com-0092` Da Vinci Science Center — Women in Science & Engineering (WISE) Initiative (US) — `registry/communities/com-0092-da-vinci-science-center-women-in-science-and-engineering-wis.md`
- `com-0093` Data + Women North Carolina (Tableau User Group) (US) — `registry/communities/com-0093-data-women-north-carolina-tableau-user-group.md`
- `com-0094` Data + Women NYC (Tableau User Group) (US) — `registry/communities/com-0094-data-women-nyc-tableau-user-group.md`
- `com-0095` Delta Sigma Theta — Pittsburgh Alumnae Chapter (US) — `registry/communities/com-0095-delta-sigma-theta-pittsburgh-alumnae-chapter.md`
- `com-0096` Design Like a Girl Mentor Program (Washington Architectural Foundation / AIA DC) (US) — `registry/communities/com-0096-design-like-a-girl-mentor-program-washington-architectural-f.md`
- `com-0097` DivInc — Women in Tech Accelerator (US) — `registry/communities/com-0097-divinc-women-in-tech-accelerator.md`
- `com-0098` Django Girls (US) — `registry/communities/com-0098-django-girls.md`
- `com-0099` Dutchess County Regional Chamber of Commerce — Women's Leadership Alliance (WLA) (US) — `registry/communities/com-0099-dutchess-county-regional-chamber-of-commerce-women-s-leaders.md`
- `com-0100` EchoHer (US) — `registry/communities/com-0100-echoher.md`
- `com-0101` ElevateHER Network (US) — `registry/communities/com-0101-elevateher-network.md`
- `com-0102` Ellevate — Long Island Chapter (US) — `registry/communities/com-0102-ellevate-long-island-chapter.md`
- `com-0103` Entreprenista (Entreprenista League) (US) — `registry/communities/com-0103-entreprenista-entreprenista-league.md`
- `com-0104` Evanston Chamber of Commerce — Women in Business (US) — `registry/communities/com-0104-evanston-chamber-of-commerce-women-in-business.md`
- `com-0105` eWomenNetwork — Albany/Greater Capital Region Chapter (US) — `registry/communities/com-0105-ewomennetwork-albany-greater-capital-region-chapter.md`
- `com-0106` eWomenNetwork — Central New Jersey Chapter (US) — `registry/communities/com-0106-ewomennetwork-central-new-jersey-chapter.md`
- `com-0107` eWomenNetwork — Denver chapter (US) — `registry/communities/com-0107-ewomennetwork-denver-chapter.md`
- `com-0108` eWomenNetwork — Greater Hartford Chapter (US) — `registry/communities/com-0108-ewomennetwork-greater-hartford-chapter.md`
- `com-0109` eWomenNetwork — Long Island Chapter (US) — `registry/communities/com-0109-ewomennetwork-long-island-chapter.md`
- `com-0110` eWomenNetwork — Los Angeles Chapter (US) — `registry/communities/com-0110-ewomennetwork-los-angeles-chapter.md`
- `com-0111` Farmingdale Chamber of Commerce — Mind Your Business (MYB) Women in Business group (US) — `registry/communities/com-0111-farmingdale-chamber-of-commerce-mind-your-business-myb-women.md`
- `com-0112` Female Founder Collective (FFC) (US) — `registry/communities/com-0112-female-founder-collective-ffc.md`
- `com-0113` FoundHER & FundHER (US) — `registry/communities/com-0113-foundher-and-fundher.md`
- `com-0114` GeekGirlCon (US) — `registry/communities/com-0114-geekgirlcon.md`
- `com-0115` Georgetown Chamber — Women in Business Alliance (Georgetown, Texas) (US) — `registry/communities/com-0115-georgetown-chamber-women-in-business-alliance-georgetown-tex.md`
- `com-0116` getWITit (NY & NJ chapter) (US) — `registry/communities/com-0116-getwitit-ny-and-nj-chapter.md`
- `com-0117` getWITit — Pittsburgh chapter (US) — `registry/communities/com-0117-getwitit-pittsburgh-chapter.md`
- `com-0118` Girl Geek X (formerly Bay Area Girl Geek Dinners) (US) — `registry/communities/com-0118-girl-geek-x-formerly-bay-area-girl-geek-dinners.md`
- `com-0119` Girl Security (US) — `registry/communities/com-0119-girl-security.md`
- `com-0120` Girls Inc. of the Island City (US) — `registry/communities/com-0120-girls-inc-of-the-island-city.md`
- `com-0121` Girls Inc. of the Washington, DC Metropolitan Area (US) — `registry/communities/com-0121-girls-inc-of-the-washington-dc-metropolitan-area.md`
- `com-0122` Girls Make Games (GMG) (US) — `registry/communities/com-0122-girls-make-games-gmg.md`
- `com-0123` Girls Set Go (US) — `registry/communities/com-0123-girls-set-go.md`
- `com-0124` Girls Who Code (US) — `registry/communities/com-0124-girls-who-code.md`
- `com-0125` Girlstart (US) — `registry/communities/com-0125-girlstart.md`
- `com-0126` Greater Boston Chamber of Commerce — Women's Network (US) — `registry/communities/com-0126-greater-boston-chamber-of-commerce-women-s-network.md`
- `com-0127` Gwinnett Chamber — Gwinnett Leadership Organization for Women (GLOW) (US) — `registry/communities/com-0127-gwinnett-chamber-gwinnett-leadership-organization-for-women.md`
- `com-0128` Harrisburg Regional Chamber & CREDC — Chamber Business Women+ (CBW+) (US) — `registry/communities/com-0128-harrisburg-regional-chamber-and-credc-chamber-business-women.md`
- `com-0129` Harrisburg Women Leaders Association (US) — `registry/communities/com-0129-harrisburg-women-leaders-association.md`
- `com-0130` HAYVN Entrepreneurial Women's Collective (EWC) (US) — `registry/communities/com-0130-hayvn-entrepreneurial-women-s-collective-ewc.md`
- `com-0131` HER Collective Utah (US) — `registry/communities/com-0131-her-collective-utah.md`
- `com-0132` Her Workplace (US) — `registry/communities/com-0132-her-workplace.md`
- `com-0133` HOPE2Women (US) — `registry/communities/com-0133-hope2women.md`
- `com-0134` International Women's Forum Massachusetts (IWF/MA) (US) — `registry/communities/com-0134-international-women-s-forum-massachusetts-iwf-ma.md`
- `com-0135` International Women's Forum of Washington D.C. (IWF-DC) (US) — `registry/communities/com-0135-international-women-s-forum-of-washington-d-c-iwf-dc.md`
- `com-0136` Junior Achievement of Western PA — Empower Her Summit (US) — `registry/communities/com-0136-junior-achievement-of-western-pa-empower-her-summit.md`
- `com-0137` Ladies that UX — Boston chapter (US) — `registry/communities/com-0137-ladies-that-ux-boston-chapter.md`
- `com-0138` Ladies Who Launch (US) — `registry/communities/com-0138-ladies-who-launch.md`
- `com-0139` Lancaster Chamber — Women in Business (WIB) (US) — `registry/communities/com-0139-lancaster-chamber-women-in-business-wib.md`
- `com-0140` Lancaster County Women for Good (US) — `registry/communities/com-0140-lancaster-county-women-for-good.md`
- `com-0141` Lancaster Science Factory — Girl Scout Programs (US) — `registry/communities/com-0141-lancaster-science-factory-girl-scout-programs.md`
- `com-0142` Lancaster Science Factory — Girls Code Club (US) — `registry/communities/com-0142-lancaster-science-factory-girls-code-club.md`
- `com-0143` Latinas in Tech — Boston chapter (LiT Boston) (US) — `registry/communities/com-0143-latinas-in-tech-boston-chapter-lit-boston.md`
- `com-0144` Latinas in Tech — Denver chapter (US) — `registry/communities/com-0144-latinas-in-tech-denver-chapter.md`
- `com-0145` Lehigh Valley Chamber — Women’s Business Council (WBC) (US) — `registry/communities/com-0145-lehigh-valley-chamber-women-s-business-council-wbc.md`
- `com-0146` Lehigh Valley Girls Rock (US) — `registry/communities/com-0146-lehigh-valley-girls-rock.md`
- `com-0147` Lesbians Who Tech & Allies (LWT) (US) — `registry/communities/com-0147-lesbians-who-tech-and-allies-lwt.md`
- `com-0148` Life Science Women's Network — NJ Chapter (US) — `registry/communities/com-0148-life-science-women-s-network-nj-chapter.md`
- `com-0149` Life Science Women's Network — Philadelphia chapter (US) — `registry/communities/com-0149-life-science-women-s-network-philadelphia-chapter.md`
- `com-0150` Lone Star Women's Alliance (LSWA) (US) — `registry/communities/com-0150-lone-star-women-s-alliance-lswa.md`
- `com-0151` Long Island Center for Business & Professional Women (LI Center) (US) — `registry/communities/com-0151-long-island-center-for-business-and-professional-women-li-ce.md`
- `com-0152` Longmont Area Chamber — Connecting Longmont Area Women (CLAW) (US) — `registry/communities/com-0152-longmont-area-chamber-connecting-longmont-area-women-claw.md`
- `com-0153` Loudoun Chamber — Business Women of Loudoun Committee (US) — `registry/communities/com-0153-loudoun-chamber-business-women-of-loudoun-committee.md`
- `com-0154` Luminary (US) — `registry/communities/com-0154-luminary.md`
- `com-0155` MACNY Future Women in STEM (MOST, Syracuse) (US) — `registry/communities/com-0155-macny-future-women-in-stem-most-syracuse.md`
- `com-0156` Maryland Women's Business Center (MWBC) (US) — `registry/communities/com-0156-maryland-women-s-business-center-mwbc.md`
- `com-0157` MassRobotics Jumpstart Fellowship (US) — `registry/communities/com-0157-massrobotics-jumpstart-fellowship.md`
- `com-0158` Montgomery Women (US) — `registry/communities/com-0158-montgomery-women.md`
- `com-0159` Morris County Chamber — Women in Business Program (US) — `registry/communities/com-0159-morris-county-chamber-women-in-business-program.md`
- `com-0160` Mountain Women in Business (US) — `registry/communities/com-0160-mountain-women-in-business.md`
- `com-0161` Moxxie Mentoring Foundation (US) — `registry/communities/com-0161-moxxie-mentoring-foundation.md`
- `com-0162` NAWBO Austin chapter (US) — `registry/communities/com-0162-nawbo-austin-chapter.md`
- `com-0163` NAWBO Buffalo Niagara (US) — `registry/communities/com-0163-nawbo-buffalo-niagara.md`
- `com-0164` NAWBO Chicago (US) — `registry/communities/com-0164-nawbo-chicago.md`
- `com-0165` NAWBO Greater Raleigh chapter (US) — `registry/communities/com-0165-nawbo-greater-raleigh-chapter.md`
- `com-0166` NAWBO Los Angeles (NAWBO-LA) (US) — `registry/communities/com-0166-nawbo-los-angeles-nawbo-la.md`
- `com-0167` NAWBO New York City (NAWBO NYC) (US) — `registry/communities/com-0167-nawbo-new-york-city-nawbo-nyc.md`
- `com-0168` NAWBO Philadelphia (US) — `registry/communities/com-0168-nawbo-philadelphia.md`
- `com-0169` NAWBO San Francisco Bay Area chapter (NAWBO-SFBA) (US) — `registry/communities/com-0169-nawbo-san-francisco-bay-area-chapter-nawbo-sfba.md`
- `com-0170` NAWBO Silicon Valley (US) — `registry/communities/com-0170-nawbo-silicon-valley.md`
- `com-0171` NAWBO South Jersey (US) — `registry/communities/com-0171-nawbo-south-jersey.md`
- `com-0172` Network of Executive Women (NEW) (US) — `registry/communities/com-0172-network-of-executive-women-new.md`
- `com-0173` NEW Women's Business Center (New Economics for Women) (US) — `registry/communities/com-0173-new-women-s-business-center-new-economics-for-women.md`
- `com-0174` NEW Women's Business Center (NEW-WBC) (US) — `registry/communities/com-0174-new-women-s-business-center-new-wbc.md`
- `com-0175` New York Women's Chamber of Commerce (NYWCC) (US) — `registry/communities/com-0175-new-york-women-s-chamber-of-commerce-nywcc.md`
- `com-0176` New York Women's Council (US) — `registry/communities/com-0176-new-york-women-s-council.md`
- `com-0177` NEWofMarin (Networking Entrepreneurial Women of Marin) (US) — `registry/communities/com-0177-newofmarin-networking-entrepreneurial-women-of-marin.md`
- `com-0178` NextUp — New York region (US) — `registry/communities/com-0178-nextup-new-york-region.md`
- `com-0179` No Code Girl (US) — `registry/communities/com-0179-no-code-girl.md`
- `com-0180` North Shore Women Connect (NSWC) (US) — `registry/communities/com-0180-north-shore-women-connect-nswc.md`
- `com-0181` NYSCATE Women in Technology (US) — `registry/communities/com-0181-nyscate-women-in-technology.md`
- `com-0182` Oak Park-River Forest Chamber of Commerce — Women in Business affinity group (US) — `registry/communities/com-0182-oak-park-river-forest-chamber-of-commerce-women-in-business.md`
- `com-0183` Ogden-Weber Chamber — Women in Business Committee (US) — `registry/communities/com-0183-ogden-weber-chamber-women-in-business-committee.md`
- `com-0184` Our Third Place (O3P) (US) — `registry/communities/com-0184-our-third-place-o3p.md`
- `com-0185` PAGES (Philadelphia Area Girls Exploring Science) (US) — `registry/communities/com-0185-pages-philadelphia-area-girls-exploring-science.md`
- `com-0186` Pennsylvania Women Work (US) — `registry/communities/com-0186-pennsylvania-women-work.md`
- `com-0187` Pittsburgh Professional Women (PPW) (US) — `registry/communities/com-0187-pittsburgh-professional-women-ppw.md`
- `com-0188` Pittsburgh Women Leaders Association (US) — `registry/communities/com-0188-pittsburgh-women-leaders-association.md`
- `com-0189` Polka Dot Powerhouse — Lancaster chapter (US) — `registry/communities/com-0189-polka-dot-powerhouse-lancaster-chapter.md`
- `com-0190` Polka Dot Powerhouse — San Mateo chapter (US) — `registry/communities/com-0190-polka-dot-powerhouse-san-mateo-chapter.md`
- `com-0191` Powered by Women (US) — `registry/communities/com-0191-powered-by-women.md`
- `com-0192` Products by Women (Women in Product Hub) (US) — `registry/communities/com-0192-products-by-women-women-in-product-hub.md`
- `com-0193` Professional Women of Williamson County (PWOW) (US) — `registry/communities/com-0193-professional-women-of-williamson-county-pwow.md`
- `com-0194` Professional Women's Club of Chicago (PWCC) (US) — `registry/communities/com-0194-professional-women-s-club-of-chicago-pwcc.md`
- `com-0195` Queens Women's Chamber of Commerce (QWCC) (US) — `registry/communities/com-0195-queens-women-s-chamber-of-commerce-qwcc.md`
- `com-0196` Raleigh Professional Women's Forum (RPWF) (US) — `registry/communities/com-0196-raleigh-professional-women-s-forum-rpwf.md`
- `com-0197` REFACTR.TECH (US) — `registry/communities/com-0197-refactr-tech.md`
- `com-0198` Renaissance Women's Business Center (San Francisco SoMa) (US) — `registry/communities/com-0198-renaissance-women-s-business-center-san-francisco-soma.md`
- `com-0199` Retail Women in Tech (RWIT, Retail Connections) (US) — `registry/communities/com-0199-retail-women-in-tech-rwit-retail-connections.md`
- `com-0200` Rewriting the Code (RTC) (US) — `registry/communities/com-0200-rewriting-the-code-rtc.md`
- `com-0201` RISE2GETHER (US) — `registry/communities/com-0201-rise2gether.md`
- `com-0202` Rochester Women's Network (RWN) (US) — `registry/communities/com-0202-rochester-women-s-network-rwn.md`
- `com-0203` Rockland Business Women's Network (RBWN) (US) — `registry/communities/com-0203-rockland-business-women-s-network-rbwn.md`
- `com-0204` Rooftop Global (US) — `registry/communities/com-0204-rooftop-global.md`
- `com-0205` Salt Lake Chamber — Business Women's Forum (US) — `registry/communities/com-0205-salt-lake-chamber-business-women-s-forum.md`
- `com-0206` Salt Lake City Women Leaders Association (US) — `registry/communities/com-0206-salt-lake-city-women-leaders-association.md`
- `com-0207` Schenectady Business & Professional Women's Club (BPW) (US) — `registry/communities/com-0207-schenectady-business-and-professional-women-s-club-bpw.md`
- `com-0208` Seattle AWIS (Association for Women in Science, Seattle chapter) (US) — `registry/communities/com-0208-seattle-awis-association-for-women-in-science-seattle-chapte.md`
- `com-0209` She Leads AI (US) — `registry/communities/com-0209-she-leads-ai.md`
- `com-0210` SheTech Explorer (Women Tech Council) (US) — `registry/communities/com-0210-shetech-explorer-women-tech-council.md`
- `com-0211` SheTek (US) — `registry/communities/com-0211-shetek.md`
- `com-0212` Silicon Valley Women Leaders Association (US) — `registry/communities/com-0212-silicon-valley-women-leaders-association.md`
- `com-0213` Sisters Female Founders (US) — `registry/communities/com-0213-sisters-female-founders.md`
- `com-0214` Society of Professional Women (SPW) (US) — `registry/communities/com-0214-society-of-professional-women-spw.md`
- `com-0215` Society of Women Engineers — New York (SWE New York) (US) — `registry/communities/com-0215-society-of-women-engineers-new-york-swe-new-york.md`
- `com-0216` South Shore Women's Business Network (SSWBN) (US) — `registry/communities/com-0216-south-shore-women-s-business-network-sswbn.md`
- `com-0217` South Valley Chamber — Women in Business (US) — `registry/communities/com-0217-south-valley-chamber-women-in-business.md`
- `com-0218` Startup Boston — She Builds Boston (US) — `registry/communities/com-0218-startup-boston-she-builds-boston.md`
- `com-0219` Staten Island Chamber of Commerce — Leading Ladies Collective (US) — `registry/communities/com-0219-staten-island-chamber-of-commerce-leading-ladies-collective.md`
- `com-0220` Steel City UX Ladies (US) — `registry/communities/com-0220-steel-city-ux-ladies.md`
- `com-0221` STEM Like a Girl (US) — `registry/communities/com-0221-stem-like-a-girl.md`
- `com-0222` Suffolk County Women's Business Enterprise Coalition (SCWBEC) (US) — `registry/communities/com-0222-suffolk-county-women-s-business-enterprise-coalition-scwbec.md`
- `com-0223` Table Stakes Media (US) — `registry/communities/com-0223-table-stakes-media.md`
- `com-0224` Tech Women of ATL (US) — `registry/communities/com-0224-tech-women-of-atl.md`
- `com-0225` Technology Council of Central Pennsylvania — Women In Tech (US) — `registry/communities/com-0225-technology-council-of-central-pennsylvania-women-in-tech.md`
- `com-0226` Techtonica (US) — `registry/communities/com-0226-techtonica.md`
- `com-0227` The Agora Initiative (US) — `registry/communities/com-0227-the-agora-initiative.md`
- `com-0228` The Chamber ALX — Professional Women's Network (PWN) (US) — `registry/communities/com-0228-the-chamber-alx-professional-women-s-network-pwn.md`
- `com-0229` The Forum of Executive Women (US) — `registry/communities/com-0229-the-forum-of-executive-women.md`
- `com-0230` The Latina Foundation — Jefas on the Move (US) — `registry/communities/com-0230-the-latina-foundation-jefas-on-the-move.md`
- `com-0231` The Latina Speaking Network (US) — `registry/communities/com-0231-the-latina-speaking-network.md`
- `com-0232` The New Haven Club of NANBPWC (US) — `registry/communities/com-0232-the-new-haven-club-of-nanbpwc.md`
- `com-0233` The Nova — Denver and Boulder Constellations (US) — `registry/communities/com-0233-the-nova-denver-and-boulder-constellations.md`
- `com-0234` The NY Network (US) — `registry/communities/com-0234-the-ny-network.md`
- `com-0235` The SWELL (Seattle women entrepreneurs leading and lifting) (US) — `registry/communities/com-0235-the-swell-seattle-women-entrepreneurs-leading-and-lifting.md`
- `com-0236` The WICT Network: Southern California (US) — `registry/communities/com-0236-the-wict-network-southern-california.md`
- `com-0237` The Woman’s Club of York (US) — `registry/communities/com-0237-the-woman-s-club-of-york.md`
- `com-0238` The Women's CLUB of Silicon Valley (The CLUB) (US) — `registry/communities/com-0238-the-women-s-club-of-silicon-valley-the-club.md`
- `com-0239` Triangle Women's Network (TWN) (US) — `registry/communities/com-0239-triangle-women-s-network-twn.md`
- `com-0240` Union County Women Mean Business (UCWMB) (US) — `registry/communities/com-0240-union-county-women-mean-business-ucwmb.md`
- `com-0241` United Way of the Greater Lehigh Valley — Women United (US) — `registry/communities/com-0241-united-way-of-the-greater-lehigh-valley-women-united.md`
- `com-0242` United Way of York County — Women United (US) — `registry/communities/com-0242-united-way-of-york-county-women-united.md`
- `com-0243` United Women in Business (UWIB, United Women in Business Foundation) (US) — `registry/communities/com-0243-united-women-in-business-uwib-united-women-in-business-found.md`
- `com-0244` UpWiSE (Upstate Women in Software Engineering) (US) — `registry/communities/com-0244-upwise-upstate-women-in-software-engineering.md`
- `com-0245` Utah Valley Chamber — Women's Business Network (WBN) (US) — `registry/communities/com-0245-utah-valley-chamber-women-s-business-network-wbn.md`
- `com-0246` Vibe Code Mama (US) — `registry/communities/com-0246-vibe-code-mama.md`
- `com-0247` WBG Connects (Women's Business Group Connects) (US) — `registry/communities/com-0247-wbg-connects-women-s-business-group-connects.md`
- `com-0248` WE NYC (Women Entrepreneurs NYC) (US) — `registry/communities/com-0248-we-nyc-women-entrepreneurs-nyc.md`
- `com-0249` WEbiz Collective (US) — `registry/communities/com-0249-webiz-collective.md`
- `com-0250` WEDLI — Women Economic Developers of Long Island (US) — `registry/communities/com-0250-wedli-women-economic-developers-of-long-island.md`
- `com-0251` Wednesday Women (US) — `registry/communities/com-0251-wednesday-women.md`
- `com-0252` WEDO Pittsburgh (WEDO PGH) (US) — `registry/communities/com-0252-wedo-pittsburgh-wedo-pgh.md`
- `com-0253` WEST (Women in the Enterprise of Science and Technology) (US) — `registry/communities/com-0253-west-women-in-the-enterprise-of-science-and-technology.md`
- `com-0254` WIB-Connecticut (Women In Bio) (US) — `registry/communities/com-0254-wib-connecticut-women-in-bio.md`
- `com-0255` WIB-Greater Boston (Women In Bio) (US) — `registry/communities/com-0255-wib-greater-boston-women-in-bio.md`
- `com-0256` WIB-Los Angeles (Women In Bio) (US) — `registry/communities/com-0256-wib-los-angeles-women-in-bio.md`
- `com-0257` WIB-Seattle (Women In Bio) (US) — `registry/communities/com-0257-wib-seattle-women-in-bio.md`
- `com-0258` WiCyS Chicago Affiliate (US) — `registry/communities/com-0258-wicys-chicago-affiliate.md`
- `com-0259` WiCyS Los Angeles Affiliate (US) — `registry/communities/com-0259-wicys-los-angeles-affiliate.md`
- `com-0260` WiCyS NY Metro Affiliate (US) — `registry/communities/com-0260-wicys-ny-metro-affiliate.md`
- `com-0261` WiCyS Silicon Valley Affiliate (US) — `registry/communities/com-0261-wicys-silicon-valley-affiliate.md`
- `com-0262` WiCyS Western Washington Affiliate (US) — `registry/communities/com-0262-wicys-western-washington-affiliate.md`
- `com-0263` WiDS Cambridge (US) — `registry/communities/com-0263-wids-cambridge.md`
- `com-0264` WiDS Chicago (US) — `registry/communities/com-0264-wids-chicago.md`
- `com-0265` WISDOM (Women In Science Demonstrating Outstanding Merits) (US) — `registry/communities/com-0265-wisdom-women-in-science-demonstrating-outstanding-merits.md`
- `com-0266` WISE Women's Business Center (US) — `registry/communities/com-0266-wise-women-s-business-center.md`
- `com-0267` Women Applying AI (WAAI) — North Carolina (US) — `registry/communities/com-0267-women-applying-ai-waai-north-carolina.md`
- `com-0268` Women Belong (US) — `registry/communities/com-0268-women-belong.md`
- `com-0269` Women Defining AI (WDAI) (US) — `registry/communities/com-0269-women-defining-ai-wdai.md`
- `com-0270` Women Entrepreneurs Boston (WE BOS), City of Boston (US) — `registry/communities/com-0270-women-entrepreneurs-boston-we-bos-city-of-boston.md`
- `com-0271` Women in Big Data (WiBD) — Bay Area chapter (US) — `registry/communities/com-0271-women-in-big-data-wibd-bay-area-chapter.md`
- `com-0272` Women In Bio — RTP chapter (WIB-RTP) (US) — `registry/communities/com-0272-women-in-bio-rtp-chapter-wib-rtp.md`
- `com-0273` Women in Cleantech and Sustainability (WCS) — Colorado Chapter (US) — `registry/communities/com-0273-women-in-cleantech-and-sustainability-wcs-colorado-chapter.md`
- `com-0274` Women in Cleantech and Sustainability (WCS) — Los Angeles Chapter (US) — `registry/communities/com-0274-women-in-cleantech-and-sustainability-wcs-los-angeles-chapte.md`
- `com-0275` Women in Cleantech and Sustainability (WCS) — San Francisco Bay Area Chapter (US) — `registry/communities/com-0275-women-in-cleantech-and-sustainability-wcs-san-francisco-bay.md`
- `com-0276` Women In Networking (WIN) (US) — `registry/communities/com-0276-women-in-networking-win.md`
- `com-0277` Women In Product — Los Angeles chapter (US) — `registry/communities/com-0277-women-in-product-los-angeles-chapter.md`
- `com-0278` Women In Product — New York City chapter (US) — `registry/communities/com-0278-women-in-product-new-york-city-chapter.md`
- `com-0279` Women in Security and Privacy (WISP) (US) — `registry/communities/com-0279-women-in-security-and-privacy-wisp.md`
- `com-0280` Women in Tech SEO (WTS) (US) — `registry/communities/com-0280-women-in-tech-seo-wts.md`
- `com-0281` Women in Tech WNY (TechBuffalo, Be in Buffalo and 43North) (US) — `registry/communities/com-0281-women-in-tech-wny-techbuffalo-be-in-buffalo-and-43north.md`
- `com-0282` Women in Technology (WIT), Atlanta (US) — `registry/communities/com-0282-women-in-technology-wit-atlanta.md`
- `com-0283` Women in Technology (WIT), DC area (US) — `registry/communities/com-0283-women-in-technology-wit-dc-area.md`
- `com-0284` Women Of Color Entrepreneurs (WOCE) (US) — `registry/communities/com-0284-women-of-color-entrepreneurs-woce.md`
- `com-0285` Women of Lancaster (US) — `registry/communities/com-0285-women-of-lancaster.md`
- `com-0286` Women of Prince George's (WPG) (US) — `registry/communities/com-0286-women-of-prince-george-s-wpg.md`
- `com-0287` Women of SaaS (WoS) — Los Angeles hub (US) — `registry/communities/com-0287-women-of-saas-wos-los-angeles-hub.md`
- `com-0288` Women R.I.S.E. (Women Rising In Success & Entrepreneurship) (US) — `registry/communities/com-0288-women-r-i-s-e-women-rising-in-success-and-entrepreneurship.md`
- `com-0289` Women Tech Council (WTC) (US) — `registry/communities/com-0289-women-tech-council-wtc.md`
- `com-0290` Women Tech Meetup (US) — `registry/communities/com-0290-women-tech-meetup.md`
- `com-0291` Women Who Do Data (W2D2) (US) — `registry/communities/com-0291-women-who-do-data-w2d2.md`
- `com-0292` WOMEN x AI (WxAI) (US) — `registry/communities/com-0292-women-x-ai-wxai.md`
- `com-0293` Women X Foundation (US) — `registry/communities/com-0293-women-x-foundation.md`
- `com-0294` Women's Business Development Center (WBDC), Chicago (US) — `registry/communities/com-0294-women-s-business-development-center-wbdc-chicago.md`
- `com-0295` Women's Business Development Council (WBDC) (US) — `registry/communities/com-0295-women-s-business-development-council-wbdc.md`
- `com-0296` Women's Business League (WBL) — Boston and Massachusetts chapters (US) — `registry/communities/com-0296-women-s-business-league-wbl-boston-and-massachusetts-chapter.md`
- `com-0297` Women's Business Network, Inc. (WBN) (US) — `registry/communities/com-0297-women-s-business-network-inc-wbn.md`
- `com-0298` Women's Enterprise Development Center (WEDC) (US) — `registry/communities/com-0298-women-s-enterprise-development-center-wedc.md`
- `com-0299` Women's Network of York (US) — `registry/communities/com-0299-women-s-network-of-york.md`
- `com-0300` Women's Networking Alliance (WNA) (US) — `registry/communities/com-0300-women-s-networking-alliance-wna.md`
- `com-0301` Women, Work, & Calling — Professional Women's Network (PWN) (US) — `registry/communities/com-0301-women-work-and-calling-professional-women-s-network-pwn.md`
- `com-0302` Women’s Business Center at ASSETS (US) — `registry/communities/com-0302-women-s-business-center-at-assets.md`
- `com-0303` Womxn Built (US) — `registry/communities/com-0303-womxn-built.md`
- `com-0304` York County Economic Alliance — Women’s Business Center Organization (WBCO) (US) — `registry/communities/com-0304-york-county-economic-alliance-women-s-business-center-organi.md`
- `com-0305` YWCA Allentown (US) — `registry/communities/com-0305-ywca-allentown.md`

</details>

## [2026-12-31] verify | com-0012 to com-0305 (December filed records deeper checks)

- Checked all 294 records filed during the December 2026 candidate clean-up (`com-0012` through `com-0305`) against live official pages in 7 regional batches (Canada & National first, then US).
- Resulting statuses: **239 active**, **31 stale**, **0 dead**, **24 unverified** (17 skipped for `robots.txt` or HTTP 403, 2 unreachable, 5 JS-rendered sites returning no readable text without a browser).
- Offers checked across the 294 records (497 total): **399 verified**, **26 partial**, **7 members-only**, **22 not-found**, **0 broken**, **43 unchecked** (on the 24 unverified records).
- Discovered 20 previously unrecorded individual/founder membership prices (e.g., AWE $99/yr, SAWIB $250/yr, GWWIN $50/yr, WISE Sudbury $20/yr, KWIB $39/mo, VIWC $180/yr, Creative Collective $750/yr, ElevateHER $120/yr, NYWCC $299/yr, NSWC $155/yr, RPWF $400/yr, RISE2GETHER $149/yr, The CLUB $250/yr, TWN $349.99/yr, Women In Bio $120/yr across 4 chapters, Women Belong $50/mo, Women Defining AI $100/yr).
- Audited and reverted 6 false-positive price matches (Luma platform pricing on `com-0144` and `com-0179`, WCS corporate sponsorship tiers on `com-0273`–`com-0275`, and facility gym membership on `com-0074`).
- Flagged potential duplicate pair `com-0173` and `com-0174` (NEW Women's Business Center) and vocabulary gaps for non-tech `focus_areas` (155 records unset) and chamber/initiative `org_type`.

## [2026-12-31] backfill | US state regions, latin-identified audience and default focus area

- Applied three vocabulary decisions approved by Zoe on 2026-12-31 at 5:51 PM and recorded them in [[decisions]].
- Added 50 US state codes and `US-DC`, plus `audience_focus` `latin-identified`, to `schema/vocabulary.md`. Existing vocabulary lines were kept.
- Set state codes on 246 US community records across `com-0001` to `com-0305`; 18 US community records remain `US` (national reach or unclear state).
- Updated 482 US region labels in `registry/candidates.md`: 241 in Leads and 241 in Stale.
- Tagged 6 community records `latin-identified`.
- Set `focus_areas: [general-tech]` on 155 community records that had no focus area.
- Validated all 305 community records' YAML and the changed fields against the vocabulary.

## [2027-01-01] scout | Reading, Scranton and Wilkes-Barre (morning learn run)

- Added 11 candidates and 12 leads to the US section of registry/candidates.md, 1 university program to Campus (tertiary), 1 Out of scope row and 1 Terms flags row → [[2027-01-01-morning]].
- Added first-touch details, including people and cohorts, for 12 communities and 1 lead to registry/candidate-details.md → [[candidate-details]].
- Saved 7 logo files for 6 communities in registry/logos/ and updated registry/logos/README.md.
- Filed learnings/digests/2027-01-01-morning.md; updated learnings/digests/digests.md, learnings/what-shes-learning.md and learnings/method-learnings.md.
- Checked the new entries by hand against schema/SCHEMA.md and schema/vocabulary.md. No listed records changed.
- Added the University of Scranton centre to learnings/campus/campus.md.

## [2027-01-01] scout | Browser follow-up on blocked pages from the Reading, Scranton and Wilkes-Barre morning run

- Promoted AAUW Reading (PA) Branch and Greater Pittston Chamber of Commerce — Women’s Network from leads to candidates in registry/candidates.md; added browser findings to Women2Women (W2W) and the Dress for Success Luzerne County lead, and to the 2027-01-01 Terms flags row → [[2027-01-01-morning]].
- Added first-touch details for the two promoted candidates and lead details for Dress for Success Luzerne County to registry/candidate-details.md; added the 20 Jan 2027 Women2Women event and made it the next event → [[candidate-details]].
- Saved the AAUW Reading (PA) Branch logo in registry/logos/aauw-reading-pa-branch.png and updated registry/logos/README.md.
- Updated learnings/digests/2027-01-01-morning.md, learnings/digests/digests.md, learnings/method-learnings.md and learnings/what-shes-learning.md.
- Checked the changed entries by hand against schema/SCHEMA.md and schema/vocabulary.md. No listed records changed.

## [2027-01-02] scout | Erie and State College (morning learn run)

- Added 9 candidates and 6 leads to the US section of registry/candidates.md, 2 programs to Campus (tertiary), 1 Out of scope row and 1 Terms flags row → [[2027-01-02-morning]].
- Added first-touch details, including people and cohorts, for 11 communities to registry/candidate-details.md → [[candidate-details]].
- Saved 4 logo files for 4 communities in registry/logos/ and updated registry/logos/README.md.
- Filed learnings/digests/2027-01-02-morning.md; updated learnings/digests/digests.md, learnings/what-shes-learning.md and learnings/method-learnings.md.
- Added two Penn State programs to learnings/campus/campus.md.
- Checked the new entries by hand against schema/SCHEMA.md and schema/vocabulary.md. No listed records changed.
- Files changed: `registry/candidates.md`, `registry/candidate-details.md`, `registry/logos/erie-community-foundation-erie-womens-fund.png`, `registry/logos/aauw-state-college-branch.png`, `registry/logos/centre-county-united-way-women-united.png`, `registry/logos/girls-on-the-run-mid-state-pa.svg`, `registry/logos/README.md`, `learnings/digests/2027-01-02-morning.md`, `learnings/digests/digests.md`, `learnings/what-shes-learning.md`, `learnings/method-learnings.md`, `learnings/campus/campus.md`, `log.md`.

## [2027-01-02] scout | Browser follow-up and pre-commit checks for Erie and State College

- Recorded 2 browser opens, each URL once, starting around 8:05am Alberta time (UTC-6): ATHENA Erie's robots.txt failed with ERR_SSL_VERSION_OR_CIPHER_MISMATCH and the Mercyhurst event page returned HTTP 403; kept both as leads in registry/candidates.md and updated its 2027-01-02 Terms flags row → [[2027-01-02-morning]].
- Checked the EWF Education Session on 2027-02-10 in registry/candidate-details.md: no city is published for the event, so city remains omitted as schema/SCHEMA.md requires.
- Checked the 7 MBA past speakers in registry/candidate-details.md against the people rules; kept them as the MBA's own public listing for a past event.
- Updated learnings/digests/2027-01-02-morning.md and learnings/method-learnings.md with the browser results, counts and timing.
- Files changed in this follow-up: `registry/candidates.md`, `learnings/digests/2027-01-02-morning.md`, `learnings/method-learnings.md`, `log.md`.
