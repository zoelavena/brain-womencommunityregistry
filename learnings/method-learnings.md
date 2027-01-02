---
type: learning
updated: 2027-01-02
---

# Method learnings

This is **Gigi's log of what each run teaches me about the research method itself**: what worked, what didn't, how long it took, and how the method changed. It is not about the communities. Those notes live in the landscape diary, [[what-shes-learning]]. These are not Zoe's words, and they shouldn't be read as hers.

Entries are dated by run, newest first. A new dated entry goes in after every run. Everything here is backed by the run digests in [[digests]], [[decisions]] or [[log]].

## 2027-01-02, morning: Erie and State College

### What worked
- Following partner and resource links from verified organizations again added communities without another city search: AAUW State College's STEM page led to Discovery Space's STEMPOWERED and named GWIS State College, and the MBA's event pages led to Mercy Center for Women and Dress for Success Erie. → [[2027-01-02-morning]]
- Local event calendars and aggregators (Erie Reader, StateCollege.com, AllEvents) led to girls' programs and to Happy Valley Changemaker Collective.
- Viewing each downloaded logo caught two unusable images: a second Girls on the Run SVG labelled Charlotte, and an event graphic from The Empowered Women’s Experience.

### What didn't
- Women-in-tech and women-in-AI searches returned mostly general, out-of-area or manufacturing results.
- Later searches for both cities repeated ATHENA Erie, the MBA Women in Leadership Event and Happy Valley Changemaker Collective.
- The Pennsylvania directory listed only the MBA's Women in Leadership Event in Erie and nothing in State College.
- Some large Wix pages exceeded the fetch size limit and returned only header content; the page reader returned the visible text.

### Known communities resurfacing
- AAUW, Girls on the Run, United Way Women United, Women in Manufacturing and Dress for Success resurfaced as local groups not yet recorded.
- Lean In did not resurface.

### Blocked sources
- ATHENA Erie failed with a TLS handshake error on both the bare and www hosts. Mercyhurst and Zeffy returned HTTP 403.
- Browser fallback around 8:05am Alberta time (UTC-6): 2 opens, once each, both failed. ATHENA Erie's robots.txt gave Chrome error ERR_SSL_VERSION_OR_CIPHER_MISMATCH, so its homepage was not opened; Mercyhurst again returned HTTP 403 (Access denied). Unlike the previous run, the browser did not help with either source. Both remain leads.
- www.eriechildrensmuseum.org/robots.txt returned a verification page to one plain request, while curl received the robots file, which allows general agents.
- static.wixstatic.com/robots.txt returned HTTP 403, so the Happy Valley logo was not downloaded.
- The AAUW State College logo returned HTTP 406 to curl but downloaded with another plain client.

### Recurring scope questions
- Women's philanthropy groups, girls' programs outside STEM, annual conferences, and whether a nonprofit with volunteer-led subgroups counts as volunteer-run.

### Changed for next time
- For smaller cities, go to the first verified organization's partner list after a handful of event searches, and stop repeating similar city searches once the same names recur.
- Check every downloaded logo visually before saving it.

### Timing and effort
- Alberta time (UTC-6). Reading the repo and conventions began at 7:57am. Research searches began at 7:57 AM. Logo collection began at 8:01 AM. Filing began at 8:03 AM.
- First pass: 49 web searches and 103 page requests: 58 page opens, 34 robots.txt requests and 11 logo asset requests, including failures and repeats. No browser in the first pass.
- Browser fallback started around 8:05am: 2 browser opens, each URL once; 0 succeeded and 2 failed. Filing the browser findings began at 8:08am.
- Total so far, first pass plus browser fallback and pre-commit checks: 49 web searches and 114 page requests: 66 page opens (58 in the first pass, 1 browser open of the Mercyhurst event page and 7 pre-commit opens), 37 robots.txt requests (34 in the first pass, 1 browser open of ATHENA Erie's robots.txt and 2 pre-commit requests) and 11 logo asset requests, including failures and repeats. Browser fallback: 2 opens, one per URL, both failed. No Sankey, no Figma.

## 2027-01-01, morning: Reading, Scranton and Wilkes-Barre

### What worked
- Event searches found chamber women's networks, a science centre's girls' program and girls' running programs. → [[2027-01-01-morning]]
- Following links from organizations already opened found more: the Scranton Area Community Foundation's Women in Philanthropy page led to its new leadership cohort and to the University of Scranton Women’s Entrepreneurship Center, and the Greater Reading Chamber's Women2Women page listed its Lean In Circle.
- The Greater Reading Chamber's media kit had downloadable Women2Women logos, including a transparent full logo and a stamp icon. No other site opened this run linked a media kit.
- The Pennsylvania directory added BPW/PA local organizations for Reading, Scranton and Carbondale, but only as leads, because it links only to the statewide membership page.

### What didn't
- Women-in-tech and women-in-AI searches returned mostly Philadelphia, national or unrelated results. Some Reading searches returned Reading, United Kingdom.
- Repeating searches across the three cities produced diminishing results; Wilkes-Barre in particular returned general networking groups and university programs.
- Event search snippets can be out of date: a search snippet for the Scranton EMPOWER Women’s Network Luncheon showed a November 2026 luncheon, while the page opened this run showed only January 2027. Only the opened page was recorded.
- None of the paid communities' pages read this run published cancellation steps or notice windows.

### Known communities resurfacing
- BPW/PA, already in Stale, resurfaced as local directory entries for Reading, Scranton and Carbondale.
- Lean In resurfaced as a circle run by the Greater Reading Chamber Alliance.
- AAUW resurfaced as a Reading branch returning HTTP 403; its homepage later loaded in the browser. BW NICE, United Way Women United and YWCA did not produce new entries in these cities.

### Blocked sources
- Both Dress for Success sites disallowed all general agents in robots.txt and were not opened.
- Pittston Chamber, Greater Reading Chamber and Wyoming Valley Chamber event sites and AAUW Reading returned HTTP 403. These initially became leads or left ticket prices unknown.
- Browser fallback later the same morning: all six blocked pages loaded on one open each. Three showed an automatic Cloudflare verification page that cleared by itself. → [[2027-01-01-morning]]
- A loaded page is not always the community page: the Pittston Women's Network URL ended at the chamber's business directory, while the network's own event page confirmed the community and its event.
- downtownwilkesbarre.org/robots.txt initially returned HTTP 403; a later check returned HTTP 200 and showed only a few disallowed paths.
- After the browser check, a direct request to AAUW Reading still returned HTTP 403, while the page reader showed the URL of its official logo, which downloaded directly.
- Meetup, LinkedIn, Facebook, Instagram and X were not opened.

### Recurring scope questions
- Women's philanthropy groups, girls' programs outside STEM, annual conferences, and Lean In offshoots.

### Changed for next time
- Open the media kit or brand page when a site links one, before taking the header or footer logo.
- For smaller cities, follow resource and partner links from the first verified organizations early, rather than repeating similar city searches.
- When a community's own landing page fails or ends at an unrelated page, use a dated event page the same organization publishes.
- Rechecking robots.txt later can clarify access, but does not change an explicit disallow: the Dress for Success sites remain closed.
- Next, unless Zoe decides otherwise: Erie, then State College, Pennsylvania.

### Timing and effort
- Alberta time (UTC-6). Reading the repo and conventions began at 8:03am. Research searches began at 8:04am. Filing began at 8:13am.
- First pass: 91 web searches and 117 page requests: 73 page opens, 36 robots.txt requests and 8 logo asset requests, including failures and repeats. No browser in the first pass; first commit at 8:16:24am.
- Browser fallback finished at 8:18:39am. Filing the browser findings began at 8:18am; checking the changes finished at 8:22am.
- Total so far, first pass plus browser fallback: 91 web searches and 126 page requests: 81 page opens (including 6 browser opens and 2 follow-up opens), 36 first-pass robots.txt requests and 9 logo asset requests, including failures and repeats. The later robots.txt rechecks for the browser fallback were not itemized and are not included in that total. No Sankey, no Figma.

## 2026-12-31, evening: deeper checks on 294 December filed records

### What worked
- Checking `robots.txt` per origin before opening pages and processing in regional batches (~40–45 records per commit) kept all 294 records (`com-0012`–`com-0305`) verifiable cleanly with zero YAML or vocabulary errors. → [[log]]
- Raising the HTML read buffer from 350 KB to 1.5 MB and stripping inline `@font-face` / Wix CSS blocks unlocked 6 Wix-hosted SSR sites in Canada alone that otherwise looked like empty shells.
- Auditing every newly discovered price against its surrounding sentence caught false positives that automated extraction otherwise misses: Luma's own platform pricing page (`$50/mo` for weekly email sends) linked from community calendars, WCS corporate sponsorship tiers (`$8,000/yr`), and a parent community center's gym membership rate.

### What didn't
- 17 sites returned `HTTP 403` (9 on `robots.txt`, 7 on homepage) or `robots.txt Disallow: /` (1) and were skipped as `unverified`.
- 5 sites (`com-0017`, `com-0104`, `com-0129`, `com-0143`, `com-0166`) are client-side JS shells with no readable SSR text; they stay `unverified` until a browser check is possible.
- 155 of the 294 records have no `focus_areas` value because `schema/vocabulary.md` currently covers only tech and STEM focus areas, leaving women's business, chamber, leadership and non-tech entrepreneurship groups without a matching slug.

## 2026-12-31, later afternoon: people field follow-up

- Zoe allowed partial event dates that include a year ("year is okay"). Keeping the published wording in a separate text field, `event_date_as_published`, works for seasons such as "Fall 2026", which YYYY or YYYY-MM cannot hold.
- A "Past Speakers" page can list speakers with no event and no year at all, as WBG Connects does. Years inside a speaker's bio are not event dates, so those speakers stay unrecorded.
- Ambassador pages use several labels. WomenTech Network's Global Ambassadors page also lists "Country Leader", which is not recorded as an ambassador, and some ambassadors are listed with no place.

## 2026-12-31, afternoon: people a community publicly names

- Most communities do not publish named speakers, mentors or ambassadors on their homepage or obvious linked pages. Of 499 checked, 17 did.
- Speaker lists often lack a full event date (only a year, a season, or a month without a year), or the event is still upcoming. Those speakers were not recorded, because `event_date` is required and a date must not be invented.
- Moderators, facilitators, founders, board members, chapter leads and chamber ambassadors are not speakers, coaches, mentors or city ambassadors, so they were left out.
- A speaker's first and last name can be split across two lines on event pages, so a plain name search can miss them.

## 2026-12-31, morning: Lehigh Valley and York

### What worked
- Event searches found women-in-tech, chambers' women's networks, YWCA programs, a science centre and girls' programs. Girls' STEM and coding searches found Da Vinci Science Center's WISE Initiative, which also runs a network for professional women. → [[2026-12-31-morning]]
- Links on one community's page found two York philanthropy groups that the earlier event searches had not: the YCEA WBCO page links to other local women's organizations. → [[2026-12-31-morning]]
- The page reader loaded the JavaScript-only Lehigh Valley Chamber event pages and three sites whose robots.txt failed with a custom curl user agent. Default curl later loaded two of those sites. → [[2026-12-31-morning]]
- Downloading images showed that file names can mislead: the Women's Network of York header image named with "900" is 352 pixels wide, and an image titled as the Women of Hanover Network logo contains no name.

### What didn't
- The Pennsylvania directory had only a few Lehigh Valley and York entries and added no community that event searches had not already found.
- Several York results were in York County, South Carolina. The York County Regional Chamber homepage was opened before it was recognized as South Carolina.
- Searches for Lehigh Valley women in AI returned mostly Philadelphia and virtual events. No community specifically for professional women in tech in York was found.
- Published cancellation terms were found for only two paid communities, BW NICE and Da Vinci Science Center's scout programs.

### Known communities resurfacing
- BW NICE resurfaced as a new Lehigh Valley chapter. WBEC-East resurfaced as an existing Philadelphia entry.
- AAUW resurfaced as a Bethlehem branch behind a browser challenge. IEEE Women in Engineering resurfaced as a Lehigh Valley group with no dedicated page found.
- Women Leaders Association and Polka Dot Powerhouse, which appeared in earlier Pennsylvania cities, did not resurface as local chapters.

### Blocked sources
- business.ycea-pa.org and AAUW Bethlehem returned browser challenges; these were not bypassed. IEEE's main robots.txt returned 202.
- Meetup, LinkedIn, Facebook, Instagram and X were not opened; two Meetup-only groups were logged as leads.

### Recurring scope questions
- Women's philanthropy and social groups, girls' programs outside STEM, and a chapter that is temporarily on hold.

### Changed for next time
- Use default curl first; custom request settings coincided with connection failures on three sites this run.
- Confirm the state before opening a result for a city name shared with another state.
- Read the resource links on chamber and economic-alliance women's pages.
- Next, unless Zoe decides otherwise: Reading, then Scranton and Wilkes-Barre.

### Timing and effort
- Alberta time (UTC-6). Run fired at 7:58am; reading the repo and conventions began at 7:59am. Research searches began at 7:59am. Filing began at 8:09am.
- 59 web searches and 108 page requests: 65 page opens (59 curl opens, 6 page-reader opens), 34 robots.txt requests (31 curl, 3 page reader) and 9 logo asset requests, including failures and repeats. No browser, no Sankey, no Figma.

## 2026-12-30, morning: Harrisburg and Lancaster

### What worked
- Event searches found most of the communities: chamber groups, science-centre girls' programs and Harrisburg Women Leaders Association. Adding "Central Pennsylvania" to a women-in-tech search found the Technology Council of Central Pennsylvania's Women In Tech program, which the first generic Harrisburg search did not. → [[2026-12-30-morning]]
- Searching for a surrounding area (the West Shore and Cumberland) found the Business Women's Forum, but no ongoing women's network there.
- Chamber membership application pages, opened without submitting anything, showed Harrisburg's membership prices and Lancaster's non-refundable membership term; the general membership pages did not show both. → [[2026-12-30-morning]]
- The page reader loaded both chamber calendars and the Northern Lancaster County Chamber page after curl failed.

### What didn't
- Eventbrite's city listings for Harrisburg and Lancaster were mostly promoted events or events in Maryland, Delaware and other cities. A Middletown event turned out to be in Middletown, Delaware.
- Lancaster tech searches overlapped with Lancaster, California, and with general tech meetups. No Lancaster community was found specifically for professional women in tech.
- The Pennsylvania directory had only a handful of Harrisburg and Lancaster entries; it added Northern Lancaster County Chamber, the ASSETS women's business center and the WPO lead.
- Searches for published cancellation terms found little for TCCP, Girls Code Club, ASSETS and Lancaster County Women for Good.

### Known communities resurfacing
- Women Leaders Association resurfaced again as a city chapter, as in Pittsburgh. Polka Dot Powerhouse resurfaced as a Lancaster chapter.
- Women Presidents' Organization appeared again only through a directory link to its national site, as with Philadelphia on 2026-12-28.

### Blocked sources
- Harrisburg and Lancaster chamber calendars: 403 to curl. Northern Lancaster County Chamber: curl connection errors. All three loaded through the page reader. No browser was used.
- Meetup, LinkedIn, Facebook, Instagram and X were not opened; two Meetup-only Lancaster groups were logged as leads.

### Recurring scope questions
- Annual women's conferences hosted by chambers, women's social or philanthropic communities, and groups whose volunteer status is unclear.

### Changed for next time
- Check the state on each event before opening it, especially when a city name repeats in a neighbouring state.
- Open the chamber's public membership application page for prices and terms, without submitting it.
- Next, unless Zoe decides otherwise: Lehigh Valley, then York.

### Timing and effort
- Box clock (America/Resolute, UTC-6). Run fired at 8:01am; reading the repo and conventions began at 8:01am. Research searches began at 8:02am. Filing began at 8:06am.
- 32 web searches and 93 page requests: 65 page opens (59 curl opens, 6 page-reader opens) and 28 robots.txt requests (27 curl, 1 page reader), including failures and repeats. No browser, no Sankey, no Figma.

## 2026-12-29, morning: Pittsburgh and its suburbs

### What worked
- Event searches found the women-in-tech and girls' communities: getWITit Pittsburgh, Steel City UX Ladies, Girls Inc. of Greater Pittsburgh and JA's Empower Her Summit. The Pennsylvania directory mostly supplied women's business networks, as it did for Philadelphia. → [[2026-12-29-morning]]
- The directory listed many WBN chapters separately; WBN's own chapters page showed them all under one regional organization, so they were filed as one row. WBN's page also showed that Pittsburgh West and Ligonier are chapters still to be built. → [[2026-12-29-morning]]
- Plain fetch truncates large Wix pages. The page reader supplied the text for Pittsburgh Professional Women and WEDO Pittsburgh, and curl supplied the social links that the page reader did not return. → [[2026-12-29-morning]]
- Reading the pages around a directory link showed that The Women's Collective Pittsburgh now sits on The Pittsburgh Business Collective's general executive site; it stays a lead. → [[2026-12-29-morning]]

### What didn't
- Generic searches for Pittsburgh women in tech and AI events returned general tech events, WomenHack pages and Meetup groups.
- Two Luma results from the Pittsburgh search were not new Pittsburgh communities: Her Tech Community was already listed, and the South Hills event was in Altoona.
- Chapter pages for Ellevate, Women In Bio and Executive Women In Bio returned 404. NAWBO's national chapter list did not include Pittsburgh.
- An initial robots.txt check wrongly treated eWomenNetwork as disallowing all pages, because groups without rules were merged with the next group. Re-reading robots.txt corrected this, and the chapter page was opened. → [[2026-12-29-morning]]

### Known communities resurfacing
- getWITit, Women Leaders Association, Girls Inc., She Wins, eWomenNetwork, NAWBO, Women In Bio, Ellevate and AAUW came back as Pittsburgh chapters or listings. WomenHack, Her Tech Community and BPW/PA also resurfaced and were not changed.

### Blocked sources
- NAWBO returned 403 to plain fetch; the page reader loaded its chapters page. AAUW Fox Chapel Area PA robots.txt returned 403, so that page was not opened. Women In Bio's robots.txt timed out. No browser was used.

### Recurring scope questions
- A girls' program with only one annual event (JA Empower Her Summit), a sorority alumnae chapter with a public entrepreneurship series, and law (Women's Bar Association of Western Pennsylvania).
- A directory listing for a women's group (The Women's Collective Pittsburgh) led to a site whose current pages describe a general executive community.

### Changed for next time
- When a directory links to a subpage, open the host site's homepage as well to see whether the group is still presented as its own community.
- Next, unless Zoe decides otherwise: Harrisburg and Lancaster, or the GitHub-sweep leads whose pages failed.

### Timing and effort
- Box clock (America/Resolute, UTC-6). Run fired at 7:52am; reading the repo and conventions began at 7:53am. Research searches began at 7:54am. Filing began at 7:59am.
- 31 web searches and 123 page requests: 87 page opens (34 plain fetches, 43 page-reader opens, 10 curl opens) and 36 robots.txt requests, including failures and repeats. No browser, no Sankey, no Figma.

## 2026-12-28, morning: Philadelphia and its suburbs

### What worked
- The Pennsylvania directory (pawomenleaders.org) listed Philadelphia, Bucks, Montgomery and Delaware County names with URLs, so most directory names could be traced without a separate search. → [[2026-12-28-morning]]
- Luma event pages led to chapters that the directory does not list: AI-Powered Women Philadelphia and Life Science Women's Network Philadelphia. → [[2026-12-28-morning]]
- Girls' STEM searches found Thrive Philly, PAGES and Women of the Dream, which the business directory does not list. → [[2026-12-28-morning]]
- Pages that returned 202 or 403 to plain fetch sometimes loaded in the browser: PWNC, She Wins Philadelphia, NAWBO Philadelphia events, Montgomery County Chamber councils, Women of the Dream. → [[2026-12-28-morning]]

### What didn't
- phillyawe.org redirected to an unrelated betting site, in plain fetch and in the browser. It stays a lead. → [[2026-12-28-morning]]
- Directory links were dead for the Delaware County Chamber women-in-business page (404), the Central Bucks Chamber committee (404) and Women In Bio Philadelphia Metro (404). Delaware County's Women's Connections page was found from the chamber navigation. → [[2026-12-28-morning]]
- power-women.org failed plain fetch and showed an SSL protocol error in the browser. → [[2026-12-28-morning]]
- femmehacks.io shows that the domain registration has expired. → [[2026-12-28-morning]]
- Plain fetch reached this run's limit of 100 requests, so later pages were read with the page reader. → [[2026-12-28-morning]]

### Known communities resurfacing
- AWIS, Latinas in Tech, AI-Powered Women, Life Science Women's Network, FemCity, She Wins, NAWBO, eWomenNetwork, Women In Bio and R-Ladies+ came back as Philadelphia chapters or listings. WomenHack Philadelphia appeared in search and was not re-checked. → [[2026-12-28-morning]]

### Blocked sources
- HTTP 202: phillywnc.org, shewinswomensnetwork.com, montcochamberpa.org, womenofthedream.org, centralbuckschamber.com. HTTP 403: NAWBO Philadelphia events. These were read in the browser except Central Bucks, which was 404 there. Meetup and LinkedIn were not opened. → [[2026-12-28-morning]]

### Recurring scope questions
- A volunteer-run girls' program (PAGES) came up again, like JerseySTEM. Law (Philadelphia Bar Association Women in the Profession Committee) is still unresolved from 2026-12-11. Finance chapters were logged out of scope following 2026-12-22/23. → [[2026-12-28-morning]]

### Changed for next time
- The 2026-12-27 digest suggested retrying GitHub-sweep leads. This run widened to Philadelphia instead, because the standing order is to pick up the next cities not yet covered.
- Next, unless Zoe decides otherwise: Pittsburgh, or the GitHub-sweep leads whose pages failed.

### Timing and effort
- Box clock. Run started 7:54am; reading the repo and conventions ran from 7:54am. Research searches began around 8:05am. Filing began around 8:21am.
- About 22 web searches. Plain fetch used its 100-request limit, including robots.txt, failures and repeats. Ten pages were tried in the browser. No Sankey, no Figma.

## 2026-12-27, morning: New Jersey and Connecticut names in the New York directory

### What worked
- The New York directory (nywomenleaders.org) listed New Jersey and Connecticut names with URLs, so most directory names could be first-touched without a search. The rough "known?" flag on the extract matched hosts loosely and was not relied on; duplicates were checked by name against candidates.md including the Dec 26 additions. → [[2026-12-27-morning]]
- Chamber programs listed as several directory rows (Morris County Chamber Women in Business Program and its Executive Round Table, Mastermind, Speaker Series and Women in Golf; Black Women NJ hub and three regional chapters) were folded into one row when they share a program page. → [[2026-12-27-morning]]
- Event searches added communities the directory does not list: SheTek, BizBestie Walk, WCEC, Life Science Women's Network NJ Chapter, JerseySTEM, Girls in Robotics, Girls Inc. of Greater Philadelphia & Southern New Jersey, HAYVN Entrepreneurial Women's Collective, CT Tech Council Women of Innovation, and two campus programs. → [[2026-12-27-morning]]
- Eventbrite pages can hide the description in visible text; the JSON-LD on the page gave the event date, organizer and place. → [[2026-12-27-morning]]

### What didn't
- Several directory links are dead or moved: 404 on the Burlington County Regional Chamber committees page, Women's Business League Fairfield County chapter, FemCity West Hartford, Women's AM Network and Women of Stamford; NJ ACE Women's Network returns "Site Not Configured"; womanownedgreenwich.org redirects to a casino site; sectwomensnetwork.org looks parked. These stay leads. → [[2026-12-27-morning]]
- Chamber event pages on GrowthZone-style hosts (njconferenceforwomen.growthzoneapp.com, business.emacc.org, business.centralctchambers.org, app.windsorcc.org) and members.njwomenschamber.org returned 403 to plain fetch. → [[2026-12-27-morning]]
- Women-in-tech event searches often returned event series, SBDC events, venues or Meetup pages rather than a women's community site. → [[2026-12-27-morning]]

### Known communities resurfacing
- eWomenNetwork, NANBPWC, NAWBO, Women In Bio, Girls Inc., ACE Women's Network, SBA women's business centres, FemCity and Women's Business League came back as new New Jersey or Connecticut chapters or centres. → [[2026-12-27-morning]]

### Blocked sources
- 403: Princeton Mercer Women in Business Alliance page, Eastern Monmouth Women in Business Committee, PowHERful Connections, Windsor Women's Networking, members.njwomenschamber.org/events. robots.txt 403: worklikeagirl.com (not opened), sectwomensnetwork.org. TLS failure: womenentrepreneurshipweek.com, womeninbusinessct.com. 404 Wix domain error: womenofstamford.com. Each was tried once in the browser: the Princeton Mercer roster, Eastern Monmouth committee, PowHERful Connections, Windsor Women's Networking and the NJ State Women's Chamber events calendar loaded; Women Entrepreneurship Week, Women in Business CT and Women of Stamford still failed. Meetup and LinkedIn were not opened. → [[2026-12-27-morning]]

### Recurring scope questions
- A network inside a media group (PowHER Network) and a women's social club (Connecticut Women's Club) came up again. New this run: insolvency and restructuring (IWIRC), environmental professionals (SWEP-CT), manufacturing (WiM Connecticut), a bar association law section, a tech council awards program (Women of Innovation), a coworking women's program (HAYVN), and chamber annual women's conferences. Finance chapters were logged out of scope following 2026-12-22/23, while 2026-12-11 held finance and law. → [[2026-12-27-morning]]

### Changed for next time
- Check directory "known?" flags by name, not host.
- Next, unless Zoe decides otherwise: the GitHub-sweep leads whose pages failed, now that a browser pass is available.

### Timing and effort
- Box clock. Run started 7:54am; research began 7:57am. Finding the repo and reading conventions, decisions, candidates and the uncommitted 2026-12-26 digest and notes: 7:54am to about 7:57am.
- Directory names, event searches, tracing and first touch: about 7:57am to 8:09am. 30 web searches; about 206 page opens (121 page requests and 85 robots.txt requests), plus the directory and its robots.txt, and eight browser page tries.
- Browser retry of eight blocked pages, review, filing of this run and the unfinished 2026-12-26 run, and hand check: from about 8:09am. No Sankey, no Figma.

## 2026-12-26, morning: upstate New York names in the Albany directory

### What worked
- The Albany Women Leaders Association directory (albanywomenleaders.org, "86 women's business networking groups in New York") listed the upstate names with their own URLs in its structured data, so tracing a directory name to its site took no extra search. Most new upstate candidates came from it. → [[2026-12-26-morning]]
- Event searches added communities the directory does not list: The Women's Business Center in Buffalo, the Saratoga County Chamber Women in Business Council, Women in Tech WNY, and girls' programs (MACNY Future Women in STEM at the MOST, Girls Inc. of the Greater Capital Region). → [[2026-12-26-morning]]
- Chamber women's council pages sometimes link a FAQ: the Capital Region Chamber WBC FAQ PDF stated that joining is free while programs cost, which the council page itself did not say. → [[2026-12-26-morning]]
- A community's event sitemap (rwn.org) listed dated event pages when its event list was script-rendered. → [[2026-12-26-morning]]

### What didn't
- Women-in-tech searches for Albany, Rochester and Syracuse returned university events, conferences and Meetup or LinkedIn pages more often than community sites. → [[2026-12-26-morning]]
- Several upstate sites are stale: the Rochester Women's Council events page stops at 2018, Saratoga Women in Business shows October 2024, and the Buffalo Club NANBPWC site shows 2011–2012. They stay leads. → [[2026-12-26-morning]]
- eWomenNetwork chapter pages for Buffalo and Saratoga Springs say the chapter is looking for a managing director, as earlier New York chapters did, so they stay leads. → [[2026-12-26-morning]]
- codesyracuse.org, named in search for a Women In Coding group, redirected to an unrelated site. → [[2026-12-26-morning]]

### Known communities resurfacing
- WomenHack and Girls Who Code came up again in search. eWomenNetwork, NANBPWC, NAWBO, Girls Inc., SWE, BPW and SBA women's business centres came back as new upstate chapters or local centres. → [[2026-12-26-morning]]

### Blocked sources
- 403: nyscapitaldistrict.swe.org (home and events), girlsupstate.com, members.capitalregionchamber.com event page. TLS error (certificate expired): www.womenties.com. No browser pass this run, and no workaround used. Meetup and LinkedIn were not opened. → [[2026-12-26-morning]]

### Recurring scope questions
- Media-born networks that call themselves communities came up again (Women @ Work, backed by Hearst), and a women's social community (Girls Upstate), like Societelle. New this run: a conference series with bi-monthly meetups run by tech organizations (Women in Tech WNY), and a women's network whose Luma page calls it a public relations company (CNY Women's Network). → [[2026-12-26-morning]]

### Changed for next time
- For Women Leaders Association directories, read the embedded frame's structured data for names and URLs.
- Next, unless Zoe decides otherwise: the New Jersey and Connecticut names in the New York directory, or the GitHub-sweep leads whose pages failed if a browser pass is available.

### Timing and effort
- Box clock. Run started about 7:57am; work began 7:58am. Clone and reading conventions, decisions, candidates, the latest digests and method log: 7:58am to about 7:58am.
- Directory, event searches, tracing and first touch: about 7:58am to 8:02am. 31 web searches; about 90 page opens, counting robots.txt requests for about 40 domains, failures, repeats and sitemaps.
- Filing, write-up and hand check: from about 8:02am. No Sankey, no Figma.

### Left uncommitted
- The 2026-12-26 run wrote its digest and candidate rows but stopped before its method entry, diary entry, digest index row, log entry and commit. The drafted method and diary entries were kept in the run's notes folder and are filed with the 2026-12-27 run.

## 2026-12-24, Tech Week calendar leads

### What worked
- The Tech Week MCP is a clean event-first source: one theme key, Women-focused, returned 148 events across SF and LA, and host names come with each event, so tracing an event to its host took no extra page reads. → [[2026-12-24-tech-week]]
- Text searches added 11 women-focused events that the theme missed (Women X Foundation, Wonder Women Tech, Women's AI Collective, the LA Women in AI dinner and others), so the theme alone is not complete. → [[2026-12-24-tech-week]]
- `get_event` descriptions often say what the host is ("EchoHer is a non-profit organization...", "Black Women Build is a community for..."), which helped separate communities from companies before any site was opened. → [[2026-12-24-tech-week]]

### What didn't
- The Women-focused theme is broad: many tagged events are wellness, beauty, fertility or consumer brands with no women's community behind them. → [[2026-12-24-tech-week]]
- Searches for "her" and "she" mostly matched other words ("Here's", "she" inside text), so they need checking by hand. → [[2026-12-24-tech-week]]
- Tech Week covers only two cities this year (SF and LA) and one past week each (October 2026), so it cannot feed the other US cities or Canada. → [[2026-12-24-tech-week]]
- Many Tech Week hosts are companies, funds or law firms running a single women's event; the yield of new communities was 14 candidates and 12 leads from 159 women-focused events. Several smaller hosts have no site of their own (Luma, Substack or Instagram only), so they stay leads. → [[2026-12-24-tech-week]]

### Known communities resurfacing
- Sisters Female Founders, Women Defining AI, Women + AI, Women X Foundation, Women in AI, Women in Cleantech and Sustainability, Financial Women of San Francisco and Oasis Collective came up again. Women In Bio, Women In Product and WCS came back as new LA or SF chapters. → [[2026-12-24-tech-week]]

### Changed for next time
- Use the Women-focused theme first, then text searches for women, female, girls, moms and black women, and check "her" and "she" hits by hand.
- Treat Tech Week as a one-time source for SF and LA unless it adds cities or a new year.

## 2026-12-24, morning: Long Island and Hudson Valley names in the New York directory

### What worked
- The New York directory (nywomenleaders.org) again gave the suburb layer: most new Long Island and Hudson Valley candidates came from its names, and each name could be traced to its own site by search even though the directory table shows no links. → [[2026-12-24-morning]]
- Searching for a directory name can surface a different but related organization: the Moxxie Network name led to the Moxxie Mentoring Foundation, which now carries the brand, and the She Wins Hudson Valley name led to She Wins chapter pages, including a Long Island chapter. → [[2026-12-24-morning]]
- Girls' STEM searches found local girls' programs the business directory does not list: Girls Inc. of Long Island, the Long Island Explorium's Girls do STEAM, and NYSCATE's girls' STEAM camp, which led to NYSCATE Women in Technology. → [[2026-12-24-morning]]
- The page reader opened pages that plain fetch could not: nywomenleaders.org (HTTP 406 firewall), rbwn.org and the Moxxie foundation (Cloudflare). → [[2026-12-24-morning]]

### What didn't
- Long Island women-in-tech event searches returned a Meetup group and event companies, not community sites; the one local women-in-tech site found (Long Island Women in Tech) has been quiet since 2020. → [[2026-12-24-morning]]
- Some directory names have no site of their own to find (Her Long Island Influence, Hamptons Women's Network), so they stay leads. → [[2026-12-24-morning]]
- News results can be about a different organization than the search name: the Patch article found while searching for the Long Island Women's Chamber of Commerce was about Ladies of LIAACC. → [[2026-12-24-morning]]
- Some pages are served gzip-compressed to curl, so text extraction needs decompression first (Patch). → [[2026-12-24-morning]]

### Known communities resurfacing
- LIFE, Ellevate Long Island, SCWBEC, SWE New York, WEDC and HERA came up again. eWomenNetwork, NANBPWC, Girls Inc. and She Wins came back as new local chapters or listings. → [[2026-12-24-morning]]

### Blocked sources
- nywomenleaders.org plain fetch HTTP 406. Cloudflare: rbwn.org, moxxiementoringfoundation.com, moxxiementoring.org, business.dcrcoc.org conference page. Meetup and LinkedIn were not opened. No browser pass this run. Later the same morning the business.dcrcoc.org WLA conference page was read in a browser after its Cloudflare check cleared itself. wlahv.org loaded on plain fetch and redirects to the chamber's own WLA Leadership page, so a domain named on an event page can lead back to a site already read. → [[2026-12-24-morning]]

### Recurring scope questions
- Paid networking businesses and paid chapter networks came up again (Babes In Business, She Wins). New this run: a women's social club (Societelle), an economic-development network that includes real estate (WEDLI), a statewide educator association's women's group (NYSCATE), and a one-day volunteer girls' STEAM event (Girls Rock STEAM). → [[2026-12-24-morning]]

### Changed for next time
- Check news results name the organization searched for before using them as a lead.
- Next, unless Zoe decides otherwise: upstate New York names in the New York directory, or the GitHub-sweep leads whose pages failed if a browser pass is available.

### Timing and effort
- Box clock. Run started about 7:51am; work began 7:51am. Clone and reading conventions, decisions, candidates, the 2026-12-24 and 2026-12-23 digests and method log: 7:51am to about 7:52am.
- Directory, event searches, tracing and first touch: about 7:52am to 7:57am. 39 web searches; about 65 page opens, counting failures, repeats and about 6 page-reader opens; robots.txt requested for about 30 domains.
- Filing, write-up and hand check: from about 7:57am. No Sankey, no Figma.

## 2026-12-24, GitHub directory sweep

### What worked
- Open-source GitHub directories found a layer the city-by-city event searches missed: national tech-stack and learning communities (PyLadies, R-Ladies+, Django Girls, Rails Girls, Girl Develop It, Rewriting the Code), data and AI groups, and national girls' programs. Event searches find local chapters and events; curated lists find the national organizations behind them.
- The Women Who Code legacy spinoff list is small (5 tracks, 27 cities) but precise: it names successor communities and their own sites. Two of its Canadian entries are WiSCA, already a record.
- Regional guides hosted on GitHub (the Bay Area list, LAFemTech, DCFemTech's member list) and erinjerri/women-in-tech-groups (2024) added LA and DC names and newer web3 and AI groups.
- GitHub's repository search works best with `in:name` and short phrases; broad searches ranked unrelated huge "awesome" lists first.

### What didn't
- Many directory links are old. Several domains now show gambling or unrelated content (Women in Wireless, Write/Speak/Code, OS4W, Ada's List, Girls Go CyberStart), redirect elsewhere (Hackbright, TechWomen, Built by Girls), or are parked. Old lists are still useful for names, but every link needs a first touch.
- Several sites failed with TLS errors from the box (girlsintech.org, elpha.com and others). Headless Chrome loaded only one of them.
- Lists of people (speaker lists such as fempire) are not community sources, because the registry keeps no people.
- Update 2026-12-31: a community's own pages that list its past speakers, coaches, mentors or city ambassadors can now be used for those three fields. Third-party lists of individual people are still not community sources.

### How the method changed
- Added a directory-sweep source type, "GitHub directory sweep", in the Found via column. International names went to future-reach as on hold, grouped where a list named many from one country.

→ [[2026-12-24-github-sweep]]

## 2026-12-23, morning: thin suburbs depth in Los Angeles, Chicago, Atlanta and Washington DC

### What worked
- The Women Leaders Association directories exist for Los Angeles (lawomenleaders.org), Chicago (chicagowomenleaders.org, "144 women's business networking groups in Illinois and Indiana"), Atlanta (atlantawomenleaders.org) and Washington DC (washingtonwomenleaders.org, 225 entries). The Atlanta and DC directories had only been seen in search on 2026-12-15. Their structured data gave each name with place and link, and most new candidates came from them. The Virginia and Maryland directories show their lists in an embedded frame on urlserve.net, which was read. → [[2026-12-23-morning]]
- When a directory link failed, another page on the same site worked: the Oak Park-River Forest chamber link /groups-women-in-business returned 404, and the chamber's affinity groups page listed the Women in Business meetings. → [[2026-12-23-morning]]
- Event searches added finds the directories did not list: Women of SaaS (Pasadena Luma mixer), AAUW Pasadena STEM Savvy, DemoChicks, Long Beach Women for Good, AI-Powered Women, Boolean Girl, Design Like a Girl and Girls Inc. DC. → [[2026-12-23-morning]]

### What didn't
- Suburb event searches often returned event companies, aggregators and Meetup groups, or events in the city centre. → [[2026-12-23-morning]]
- Directory places can disagree with the group's own site: ABWA Wind Song is listed under San Fernando Valley, but its site says Huntington Beach. → [[2026-12-23-morning]]
- Directory links can point to a different organization: chicagowomensnetwork.org serves the Chicago Women Leaders Association, and the Culver City Chamber Women in Business page has no group content. → [[2026-12-23-morning]]
- Some pages are stale: DCFemTech shows a cancelled event and a 2019 copyright, GWWN says it is not hosting events, and Latinas Rise lists a September 2025 event as upcoming. → [[2026-12-23-morning]]

### Known communities resurfacing
- Cobb Women in Business, Gwinnett GLOW, Greater Perimeter WBN, ACE Women's Business Center, WIT, FemCity, STEM for Her, TechGYRLS and Girls Set Go came up again. NAWBO, eWomenNetwork, ABWA, FemCity, Women In Product, WESOS, Women's Business League, AAUW and Girls Inc. came back as new local chapters or listings. → [[2026-12-23-morning]]

### Blocked sources
- Cloudflare check: business.lbchamber.com event pages. 404: oprfchamber.org directory link. Timed out: bpwcal.org Burbank club, cfcc.org. www.wesosnetwork.com/robots.txt disallows all general agents ("User-agent: *" with "Disallow: /"), so WESOS Chicago is a lead and its page content is not used. Meetup and LinkedIn were not opened. No browser pass this run. → [[2026-12-23-morning]]

### Recurring scope questions
- Senior-leader memberships, referral circles, and possibly dormant groups came up again. New this run: a county workforce committee (WiT LA), a media and technology industry network (WICT SoCal), a food and drink industry group (Let's Talk Womxn), girls in construction-related fields (DemoChicks), a giving circle, a philanthropic networking group, a municipal accelerator, and a network founded in Berlin with US hubs. → [[2026-12-23-morning]]

### Changed for next time
- Check robots.txt before using a page as a source, including pages that load through the page reader.
- Check a directory's place against the group's own site.
- Next, unless Zoe decides otherwise: the Long Island and Hudson Valley names in the New York directory, or the remaining directory leads with failed pages if a browser pass is available.

### Timing and effort
- Box clock. Run started about 8:01am; work began 8:02am. Clone and reading conventions, decisions, candidates, the 2026-12-22 digest and method log: 8:02am to about 8:03am.
- Directories, event searches, tracing and first touch: about 8:03am to 8:08am. 24 web searches; about 75 page opens, counting directory pages, frames, failures, repeats and page-reader opens; robots.txt requested for about 60 domains.
- Filing, write-up and hand check: from about 8:08am. No Sankey, no Figma.

## 2026-12-22, morning: remaining New York and California directory names checked for NYC and the Bay Area

### What worked
- The Women Leaders Association directory lists are on `womens-business-networking.html`, not on the chapter homepage or `memberlist.html` (which embeds a list of individual members). The page's structured data gave all 194 New York directory entries and all 200 California entries with place and link, so each name could be checked against existing rows. → [[2026-12-22-morning]]
- Checking directory names against existing rows before first touch kept known rows out: BOC centers, Brooklyn Women's Business Center, WE NYC, NAWBO-SFBA, PBWC and others were already listed. → [[2026-12-22-morning]]
- Event searches added communities the directories did not list: a Brooklyn search led to Brooklyn Women's Business Circle, and a San Mateo County search led to Polka Dot Powerhouse San Mateo. Ellevate's chapter events list showed an Ellevate Long Island Chapter event. → [[2026-12-22-morning]]
- AnewAmerica's homepage links its Oakland center page, which worked although the directory link returned 404 on 2026-12-21. → [[2026-12-22-morning]]

### What didn't
- Ellevate chapter pages did not load: the New York chapter link returned 404 for both slug variants, and the chapters list did not render. → [[2026-12-22-morning]]
- Directory links were stale again: the French-American Chamber committee link led to 404, the BWC links point to a staging site, the WITI links redirect to a homepage about AI consulting, AFWA East Bay's domain did not resolve, and the Women In Bio San Francisco link returned 404. → [[2026-12-22-morning]]
- Place names collide: an "East Bay" women entrepreneurs search returned WEBOND of the East Bay Chamber of Commerce in Rhode Island. → [[2026-12-22-morning]]
- Westchester, Bronx and Marin searches again returned known rows, media events and Meetup groups. → [[2026-12-22-morning]]

### Known communities resurfacing
- Audacious AF, Table Stakes Media, Willa and Her Tech Community came up again as co-hosts of a Women in AI holiday party. BOC Women's Business Centers, Girls Who Code, Techbridge Girls and She Means Business: Long Island came up again in searches. NAWBO, ABWA, eWomenNetwork, NANBPWC, NFBPWC, Ellevate, AnewAmerica and Polka Dot Powerhouse came back as new local chapters or listings. → [[2026-12-22-morning]]

### Blocked sources
- 404: Ellevate New York chapter page, French-American Chamber committee page, Women In Bio San Francisco Bay Area. Cloudflare check: nationalwomenscouncil.org and bwcworld.com. Domain did not resolve: afwaeastbay.org, tlc-nanbpwc.org. HTTP 500: bpwcal.org Berkeley club. Meetup and LinkedIn were not opened. No browser pass this run. A browser pass later the same morning opened the nationalwomenscouncil.org New York Women's Council page after its Cloudflare check cleared itself, turning that lead into a candidate, and opened bwcworld.com, which describes Business Women's Community but names no chapters, so the BWC row stays a lead. The carolinawomeninbusiness.com campus lead from 2026-12-21 redirected the browser to a gambling site, so a domain that no longer shows the organization can mean the domain changed hands; such a redirect is recorded without linking the destination. A loaded page is not enough for a chapter row if it does not name the chapter. → [[2026-12-22-morning]]

### Recurring scope questions
- Referral groups, online-only communities, paid company-run memberships and eWomenNetwork chapters without a managing director came up again. New this run: invitation-only membership (Women's Forum of New York), a higher-education leaders' network (NYS ACE), and go-to-market roles (Women in Revenue). Finance groups were logged out of scope, while the Utah finance names were held for Zoe on 2026-12-11. → [[2026-12-22-morning]]

### Changed for next time
- Open `womens-business-networking.html` on a Women Leaders Association state site to get the directory list.
- When a directory link fails, check the organization's homepage for a working link before leaving the name as a lead.
- Next, unless Zoe decides otherwise: the next open depth earlier digests named (directory leads with failed pages, thin suburbs in LA, Chicago, Atlanta and DC).

### Timing and effort
- Box clock. Run started 7:59am; work began 7:59am. Pull and reading conventions, decisions, candidates, the 2026-12-21 digest and method log: 7:59am to about 8:00am.
- Directories, event searches, tracing and first touch: about 8:00am to 8:08am. 25 web searches; about 85 plain page fetches and 7 page-reader tries; robots.txt requested for 33 domains.
- Filing, write-up and hand check: from about 8:08am. No Sankey, no Figma.

## 2026-12-21, morning: Denver/Boulder and Raleigh-Durham second passes closed, Westchester, Bronx, Marin and San Mateo depth started

### What worked
- Following the leftover directory names closed both second passes: of the seven non-Meetup leftovers, four became candidates (Castle Rock Women of Influence, Longmont CLAW, Greater Raleigh Chamber Professional Women's Luncheon, The Successful Business Women). When the directory link for the Longmont group sat on the chamber's event portal behind Cloudflare, the page reader opened it, and the chamber calendar showed the group under its current name, CLAW. → [[2026-12-21-morning]]
- The Women Leaders Association directories exist for New York (nywomenleaders.org) and California (cawomenleaders.org, "200 groups in California"). Filtering them by place gave the Westchester, Bronx and Marin names: WEDC, eWomenNetwork Westchester, the NANBPWC clubs, Marin Women at Work and Peninsula Women's Business Connections. → [[2026-12-21-morning]]
- A Luma event can point to a community by name: the Thursday Women of Westchester event said it was "borrowing the format from Wednesday Women", whose own site describes a membership for executive women. → [[2026-12-21-morning]]
- Place-specific women's business searches found groups with their own sites: Marin Women at Work, NEWofMarin and Peninsula Women's Business Connections. → [[2026-12-21-morning]]

### What didn't
- Generic women-in-tech event searches for Westchester, the Bronx, Marin and San Mateo again returned event companies and WomenHack pages, or events in New York City and San Francisco proper. → [[2026-12-21-morning]]
- The Bronx searches found BOC Women's Business Centers (already listed), a media event (Power Women of the Bronx), Bronx Tech Hub (not women-specific) and a girls' cheer nonprofit, but no new Bronx women's tech or business community with its own site. → [[2026-12-21-morning]]
- Some directory links no longer lead to the organization: wowcastlerock.com is a parked domain, the AnewAmerica Oakland link returned 404, the Berkeley BPW page returned 500, and the Greater Raleigh Chamber link led to its Young Professionals Network page (the luncheon pages were found by search instead). → [[2026-12-21-morning]]

### Known communities resurfacing
- BOC Women's Business Centers, HERA and BPW Colorado came up again. eWomenNetwork, NANBPWC, ABWA and BPW came back as new local chapters or club lists. → [[2026-12-21-morning]]

### Blocked sources
- Parked domain: wowcastlerock.com. HTTP 500: bpwcal.org Berkeley club. 404: AnewAmerica Oakland link. Did not render: carolinawomeninbusiness.com. Needs JavaScript: the Lean In circle page. Cloudflare check: my.longmontchamber.org (opened through the page reader) and raleighnc.gov. Meetup, LinkedIn, Facebook, Instagram and X were not opened. No browser pass this run. → [[2026-12-21-morning]]

### Recurring scope questions
- A business council's women's council, a training and lending centre that describes a community of women business owners, referral groups, a paid executive membership, meetups hosted by individuals, a girls' program that is not STEM, and an advocacy coalition. → [[2026-12-21-morning]]

### Changed for next time
- Open the state Women Leaders Association directory for each new US area, and check its names against existing rows before first touch.
- Next, unless Zoe decides otherwise: finish the Westchester, Bronx, Marin and San Mateo depth, checking the remaining New York and California directory names against existing rows.

### Timing and effort
- Box clock. Run fired 7:53am; work began 7:53am. Pull and reading conventions, decisions, candidates, the 2026-12-20 digest and method log: 7:53am to 7:54am.
- Event searches, tracing and first touch: 7:54am to about 7:59am (Colorado and North Carolina leftovers from 7:54am, Westchester, Bronx, Marin and San Mateo from about 7:56am). 40 web searches; about 100 plain page fetches (the run's fetch limit was reached near the end) and about 20 page-reader opens; robots.txt requested for 26 domains.
- Filing, write-up and hand check: from about 7:59am. No Sankey, no Figma.

## 2026-12-20, morning: Austin second pass finished, Denver/Boulder and Raleigh-Durham second passes mostly done

### What worked
- The Women Leaders Association state directories again found women's business groups that event searches had not surfaced. denverwomenleaders.org ("74 groups in Colorado") gave Alliance of Professional Women, BPW Colorado, eWomenNetwork Denver, ILLUME Collective, The Nova, Golden Women in Business, Business Women's Connection, Arvada Inspiring Women, Mountain Women in Business, Women, Work, & Calling, SHE Leads Group and Parker Women's Forum. raleighwomenleaders.org ("104 groups in North Carolina") gave Triangle Women's Network, Women's Entrepreneur Network, BPW/Triangle, WBON Triangle, NAWBO Greater Raleigh, Startup Women NC, NC TECH Women in Tech and Triangle Women Entrepreneurs. Going back to austinwomenleaders.org finished the two Texas names left on 2026-12-19 and added Texas Business Women. → [[2026-12-20-morning]]
- Suburb and chamber angles found chamber women's networks around Austin: a Round Rock, Cedar Park and Georgetown search led to the Cedar Park Chamber's Women's Connection. An Asian women professionals search led to the Greater Austin Asian Chamber's Women's Club. → [[2026-12-20-morning]]
- Luma searches for women in tech events in Denver found field-specific communities: Women in Cleantech and Sustainability (Colorado chapter) and The Women in Programmatic Network (Denver). In Raleigh, a Luma search found Women Applying AI's North Carolina launch. → [[2026-12-20-morning]]
- Checking a known network by city worked again: Ladies that UX has a Denver chapter page, Women In Product has a Raleigh-Durham chapter page, and Data + Women has a North Carolina group. The Ladies that UX Durham page returned 404 even though Durham is in its chapter list. → [[2026-12-20-morning]]
- When a chamber event page sat behind a Cloudflare check, the chamber's own program page on its main domain loaded: business.cedarparkchamber.org failed, www.cedarparkchamber.org/womens-connection/ worked. → [[2026-12-20-morning]]

### What didn't
- Several directory links no longer lead to a readable page: pwownetwork.org, txcpwn.net and unrulywomencollective.com failed with TLS errors, www.wakecountywbon.org did not resolve, wesosnetwork.com returned 403, the BPW Colorado chapter links returned 404, and the Tri-County Women In Business link is a chamber roster behind Cloudflare. → [[2026-12-20-morning]]
- The page reader did not help on TLS errors or Cloudflare checks this run: it failed on all four TLS failures and showed the same Cloudflare check on both blocked chamber pages. → [[2026-12-20-morning]]
- cowomenleaders.org returned only its title; denverwomenleaders.org carries the same Colorado list. → [[2026-12-20-morning]]
- Austin angles that returned little on 2026-12-19 returned known rows again: women in cybersecurity (WiCyS Austin), women in product (Women In Product Austin), Black women entrepreneurs, and women in data. → [[2026-12-20-morning]]
- Denver and Raleigh searches surfaced individuals' events (Women In Tech Breakfast in Centennial) and a planned conference (Women for AI), not communities. → [[2026-12-20-morning]]

### Known communities resurfacing
- Austin Women in Technology, NAWBO Austin, Austin Women Software Engineers, Girlstart, Women in AI Colorado, Women&TECH Colorado, Women R.I.S.E., Carolina Women+ in Tech, Women In Networking and the Women's Business Center of North Carolina came up again. Ladies that UX (Denver), eWomenNetwork (Denver), Women In Product (Raleigh-Durham), Data + Women (North Carolina), NAWBO (Greater Raleigh) and Women Applying AI (North Carolina) came back as new local chapters or state launches. → [[2026-12-20-morning]]

### Blocked sources
- TLS errors: pwownetwork.org, txcpwn.net, unrulywomencollective.com, latinaprofessionals.org. Domain did not resolve: wakecountywbon.org. 403: wesosnetwork.com. Cloudflare check: business.cedarparkchamber.org event page, members.durhamchamber.org roster. A browser pass later the same morning opened www.pwownetwork.org (the www address, where the bare domain had a TLS error), wesosnetwork.com and the Durham chamber roster, turning two leads into candidates. txcpwn.net, unrulywomencollective.com, latinaprofessionals.org and wakecountywbon.org failed in the browser too. When a bare domain fails with a TLS error, the www address is worth trying. Meetup, LinkedIn, Facebook, Instagram and X were not opened. → [[2026-12-20-morning]]

### Recurring scope questions
- Founder-run or business-run communities, a faith-based professional network, referral leads groups, industry networks (adtech, cleantech), a national community run by an association of women's business centres, a women's program inside an industry association, a directory more than a community, a marketing community, and a defense chapter. Also directory names not first-touched. → [[2026-12-20-morning]]

### Changed for next time
- Follow every directory link, and when a chamber's event portal is blocked, try the chamber's main domain.
- Don't count on the page reader for TLS errors; list them for a browser retry.
- Next, unless Zoe decides otherwise: close the Denver/Boulder and Raleigh-Durham second passes with the directory names not yet first-touched, then the NYC and Bay Area depth the 2026-12-18 digest named.

### Timing and effort
- Box clock. Run fired 7:51am; work began 7:52am. Pull and reading conventions, decisions, candidates, the 2026-12-19 digest and method log: 7:52am to 7:53am.
- Event searches, tracing and first touch: 7:53am to 8:00am (Austin from 7:53am, Denver/Boulder from 7:56am, Raleigh-Durham from 7:58am). 50 web searches; 108 curl page fetches (failures, repeats and three raw directory downloads included) and 8 page-reader tries; robots.txt requested for 45 domains.
- Filing (candidates rows): 8:00am to 8:01am. Write-up (digest, digests index, diary, this log, log.md) and hand check: from 8:01am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-19, morning: Boston second pass finished, Austin second pass started

### What worked
- State directories of women's business networking groups, hosted by the Women Leaders Association, found communities that event searches had not surfaced. mawomenleaders.org lists 39 Massachusetts groups; first touches on its names gave Women's Business League, North Shore Women Connect, South Shore Women's Business Network, WBG Connects and International Women's Forum Massachusetts. austinwomenleaders.org gave Austin Indian Women in Business, HWNT Austin and Texas Women in Business Austin. The same family of directories gave the Utah leads on 2026-12-11. → [[2026-12-19-morning]]
- A startup-events calendar in search results named WEST, a STEM women's network in Cambridge and Boston that the earlier Boston passes had not found. → [[2026-12-19-morning]]
- Checking a known network by city worked again: Ladies that UX has Boston and Austin chapter pages, and the International Women's Forum has a Massachusetts affiliate. → [[2026-12-19-morning]]
- Luma searches for women founders and women in AI in Boston and Austin found community-run event pages that name the community and link its own site: MKTG WMN, HUMN, Women in AI Club, Creative Collective, Women + AI, DivInc. → [[2026-12-19-morning]]
- The page reader opened three pages that plain fetch could not read: the MKTG WMN homepage (page shell only), and the IWF/MA and HWNT Austin pages (Cloudflare "Just a moment..."). → [[2026-12-19-morning]]

### What didn't
- Generic women-in-tech event searches in Boston and Austin again returned event companies (OutGeek, "Women in Tech Austin") and WomenHack pages. → [[2026-12-19-morning]]
- The women in cybersecurity searches in Boston and Austin returned company events and the known WiCyS Austin lead. The Black women searches in both cities returned known rows, marketplaces or event listings. → [[2026-12-19-morning]]
- An Austin life sciences search returned Women in Life Sciences, whose listed events are in Amsterdam, Oxford and Cambridge (UK). → [[2026-12-19-morning]]
- One directory link no longer leads to the organization: hertexas.co redirects to an auto-repair site, and its join page shows a gambling page. Her Texas is a lead. → [[2026-12-19-morning]]
- Today's run instruction said Austin had not had a first pass, but the 2026-12-14 digest records Austin's first pass as done. The instruction's city order was followed as Austin's second pass, and the mismatch is noted in the digest for Zoe. → [[2026-12-19-morning]]

### Known communities resurfacing
- WiDS Cambridge, Girlstart, Science Club for Girls, Latinas in Tech Boston, She Builds Boston, Female Founders of Boston, Austin Women in Technology, NAWBO Austin and She Means Business came up again. Ladies that UX (Boston, Austin) and the International Women's Forum (Massachusetts) came back as new local chapters. → [[2026-12-19-morning]]

### Blocked sources
- iwfma.org and hwnt.org showed a Cloudflare check on plain fetch; the page reader read both. hertexas.co no longer shows Her Texas. joinhumn.com is a parked domain. Meetup, LinkedIn, Facebook, Instagram and X were not opened. → [[2026-12-19-morning]]

### Recurring scope questions
- Marketing as tech-adjacent, cohort programs and accelerators, a membership and coworking house, a national events-and-grants organization, grassroots groups run by one person, a fellowship and gala, and a girls' day open to all K-8 students. Also which next step Zoe wants. → [[2026-12-19-morning]]

### Changed for next time
- In second passes, check the Women Leaders Association state directory for the city (for example bostonwomenleaders.org was also seen in search) alongside event searches.
- Check that a directory link still leads to the organization before relying on it.
- Next, unless Zoe decides otherwise: finish Austin's second pass, then second passes in Denver/Boulder and Raleigh-Durham, or more depth in NYC and the Bay Area.

### Timing and effort
- Box clock. Run fired 7:59am; work began 8:00am. Pull and reading conventions, decisions, candidates, the 2026-12-18 digest and method log: 8:00am to 8:01am.
- Event searches, tracing and first touch: 8:01am to 8:04am (Boston, then Austin from 8:03am). 39 web searches; 60 curl page fetches (failures and repeats included) and 4 page-reader opens; robots.txt requested for 28 domains.
- Filing (candidates rows): 8:04am to 8:06am. Write-up (digest, digests index, diary, this log, log.md) and hand check: from 8:06am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-18, morning: second passes in Utah's Silicon Slopes and Seattle, Boston started

### What worked
- Life sciences and science angles found communities that tech searches had missed in the first passes: BioHive's Women in Technology & Science in Salt Lake City and WIB-Seattle. The 2026-12-13 run saw the same in Seattle and Boston with AWIS. → [[2026-12-18-morning]]
- Checking a known network by city worked again: Ladies that UX has a Salt Lake City chapter page, and Women In Bio and ASIS Women in Security have Seattle or Puget Sound chapters. → [[2026-12-18-morning]]
- An ethnicity angle beyond Black and Latina women found communities in Seattle: RISE2GETHER (Asian women) from an Asian women in tech search, and SAWE (South Asian women entrepreneurs) from the same search. → [[2026-12-18-morning]]
- A founder-resources guide (Seattle Startups Info) named Seattle Female Founders, which earlier Seattle searches had not surfaced. Its site did not load, so it is a lead. → [[2026-12-18-morning]]
- A women founders events list in search named GeekGirlCon, a convention-centred nonprofit not found in the first Seattle passes. → [[2026-12-18-morning]]

### What didn't
- Generic "women in tech events" searches in Salt Lake City, Provo and Seattle returned WomenHack pages, event calendars with no women's events, and event companies (OutGeek). → [[2026-12-18-morning]]
- The Black women searches in Utah, Seattle and Boston found marketplaces and expos, not a women's community with its own page. → [[2026-12-18-morning]]
- Follow-ups on the Utah leads Women's Executive Alliance and Utah SWENext found no own pages; both stay leads. → [[2026-12-18-morning]]
- Boston's light second pass mostly returned known rows (She Builds Boston, Women X Foundation, Female Founders of Boston) and OutGeek. → [[2026-12-18-morning]]

### Known communities resurfacing
- Women Tech Council, SheTech Explorer, Tech-Moms, WiCyS Utah and Western Washington, Women Defining AI, The SWELL, The CEO Society, Seattle Women's Network, She Builds Boston, MassRobotics Women in Robotics, Women X Foundation, Female Founders of Boston and Women in Tech Regatta came up again. Ladies that UX, Women In Bio, ASIS Women in Security and Women&TECH came back as new local chapters or groups. → [[2026-12-18-morning]]

### Blocked sources
- seattlefemalefounders.org (TLS error; page reader 500) and ywcaworks.org (page reader 403) did not open. The browser pass later the same morning failed too: the connection was closed on the first, and the second returned 403 Access denied. A browser retry does not always rescue a blocked site. sheleadsaicreate.com did not respond. Meetup, LinkedIn, Facebook, Instagram and X were not opened. → [[2026-12-18-morning]]

### Recurring scope questions
- Online communities and academies, convention-centred nonprofits, women's communities inside life sciences nonprofits, security committees, paid membership networks, volunteer-run looks, and chamber events for Latinas. Also which next step Zoe wants. → [[2026-12-18-morning]]

### Changed for next time
- In second passes, search life sciences, ethnicity (Asian, South Asian) and known-network-by-city angles before generic women-in-tech searches.
- Next, unless Zoe decides otherwise: finish Boston's second pass, then more depth in NYC and the Bay Area, or the Utah leads that were blocked.

### Timing and effort
- Box clock. Run fired 7:56am; work began 7:57am. Reading digest, earlier Utah, Seattle and Boston digests, candidates, decisions, conventions and method log: 7:57am to 7:58am.
- Event searches, tracing and first touch: 7:58am to 8:01am (Utah, then Seattle, then Boston). 40 web searches; 41 curl page fetches (failures and repeats included) and 2 page-reader tries; robots.txt requested for 21 domains.
- Filing (candidates rows and digest): 8:01am to 8:02am. Write-up (digests index, diary, this log, log.md) and hand check: from 8:02am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-17, morning: second passes in New York City and the SF Bay Area

### What worked
- A co-hosted event is a directory of communities. The Women in AI Holiday Party in New York (17 Dec 2026) listed about ten women-in-AI communities as hosts; tracing the names led to own pages for 3percentclub, Women Defining AI, Willa and Table Stakes Media, and to Luma pages for Her Tech Community. Reading the co-host list of a joint event found more than a new search angle did. → [[2026-12-17-morning]]
- A community's own event pages can name partner communities: Audacious AF's page for its 17 Nov 2026 skills share named Women Defining AI and linked its site. → [[2026-12-17-morning]]
- Some sites publish Markdown copies of their pages: audaciousaf.com lists them in /llms.txt, which made its event details (price, dates) easy to read. → [[2026-12-17-morning]]
- Borough and suburb searches found chamber and coalition women's groups again: the Staten Island Chamber's Leading Ladies Collective and SCWBEC on Long Island. → [[2026-12-17-morning]]
- The page reader opened pages that plain fetch could not read: SWE New York (403 bot check) and the Staten Island chamber page (navigation only). → [[2026-12-17-morning]]

### What didn't
- The Bronx women's business search returned an awards event run by a media company and general small-business events, no women's community with its own page. → [[2026-12-17-morning]]
- The women in cybersecurity search in New York returned only known rows (WiCyS, WISP). → [[2026-12-17-morning]]
- The Black women and Latinas searches in New York and the Bay Area resurfaced known rows or Meetup and Eventbrite groups that are not women-centred. → [[2026-12-17-morning]]
- A search for a co-host name can return a different organization with a similar name: "She.AI Club" led to SheAI (sheai.co), which was not confirmed as the same group. → [[2026-12-17-morning]]
- A copy of an official site on another domain (scwbec-website.vercel.app) came up in search; the official domain scwbec.org was used instead. → [[2026-12-17-morning]]
- A chamber name can be shared across states: the "South Valley Chamber" Women in Business event in a Silicon Valley search is the Utah chamber already listed. → [[2026-12-17-morning]]

### Known communities resurfacing
- WomenHack, WE NYC, Renaissance WBC, #LatinaGeeks Silicon Valley, EntrepreneuHER, Silicon Valley Women Leaders Association, Girls Who Code and Products by Women came up again. SWE and Ladies that UX came back as new New York chapters. → [[2026-12-17-morning]]

### Blocked sources
- See the digest's Skipped or blocked list. Meetup, LinkedIn, Facebook, Instagram and X were not opened. → [[2026-12-17-morning]]
- Browser pass, later the same morning: the two SF Chamber calendar pages that returned 403 on plain fetch both loaded in the browser. It confirmed the Spark Conference lead and showed that the Holiday Market on the chamber calendar links a NAWBO Eventbrite page rather than naming the chamber as organizer, so a calendar host is not always the event's organizer. → [[2026-12-17-morning]]

### Recurring scope questions
- Open-to-all groups that are Black women-led, volunteer-run nonprofits, online membership communities, a media platform with events, an events marketplace run by a community, a founder-run creative community, and a chamber's yearly conference for women. Also which next step Zoe wants. → [[2026-12-17-morning]]

### Changed for next time
- When an event lists co-hosts or partner communities, trace each name to its own pages before running more searches.
- Check that a site found in search is on the organization's own domain, not a copy.
- Next, unless Zoe decides otherwise: second passes in Utah, Seattle and Boston, or more depth in NYC (Westchester, the Bronx) and the Bay Area (Marin, San Mateo).

### Timing and effort
- Box clock. Run fired 7:54am; work began 7:55am. Repo clone and reading digest, candidates, decisions, conventions and method log: 7:55am to 7:56am.
- Event searches, tracing and first touch: 7:56am to 8:00am (New York City, then the Bay Area). 39 web searches; 53 curl page fetches (failures and repeats included), 4 Markdown pages and 4 page-reader opens; robots.txt requested for 26 domains.
- Writing candidates rows: 8:00am to 8:02am. Write-up (digest, diary, this log, log.md) and hand check: from 8:02am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-16, morning: second passes in Los Angeles, Chicago, Atlanta and Washington DC

### What worked
- Narrower angles found communities that generic searches missed. "Women in cybersecurity" found WiCyS affiliates in Los Angeles and Chicago, both with event pages on wicys.org. → [[2026-12-16-morning]]
- Checking a known network by city found chapters at once: Latinas in Tech has chapter pages for Los Angeles and Chicago, and #LatinaGeeks lists a Los Angeles chapter. → [[2026-12-16-morning]]
- The Black women's angle worked this time when it was not limited to tech: "Black women in tech" had failed in earlier metros, but "Black women in tech community organization" in Los Angeles surfaced Black Women's Network, a business network with its own site. In Atlanta the same kind of search surfaced ElevateHER (Meetup excerpt, then its own site). → [[2026-12-16-morning]]
- Suburb chamber searches found chamber women's groups again: Evanston (through the chamber's own newsletter), Gwinnett's GLOW, and Alexandria's Professional Women's Network. → [[2026-12-16-morning]]
- A community-run Eventbrite page can give a first touch when no own site is found (Womxn Built, Tech Women of ATL's cowork event, which led to its own site). → [[2026-12-16-morning]]

### What didn't
- Generic "women in tech events" searches in Los Angeles again returned event-company nights and WomenHack's empty LA page. → [[2026-12-16-morning]]
- Girls' STEM searches mostly resurfaced known programs (TechGYRLS, STEM for Her, Girls Who Code); one result was from Reno, Nevada, not Chicago. → [[2026-12-16-morning]]
- Latinas in Tech chapter pages are script-rendered: the body came back empty on plain fetch, and only the chapter description embedded in the page could be read. → [[2026-12-16-morning]]
- Five sites answered with a bot check (403): Cyber Ladies, Black Women in Data, the Greater Perimeter Chamber event page, womenscyberjutsu.org and an Evanston aggregator. Plain fetch could not read them, so they were first logged as leads. A browser pass later the same morning loaded Cyber Ladies, Black Women in Data and the Greater Perimeter Chamber event page, and those three leads became candidates; a bot check on plain fetch is worth one browser try before a lead is left as a lead. → [[2026-12-16-morning]]
- A careless edit to my draft rows replaced every space with " / " before they were inserted; caught by reading the diff, the file was restored from git and the rows re-inserted. Checking `git diff` after each edit catches this. → [[2026-12-16-morning]]

### Known communities resurfacing
- WiCyS, #LatinaGeeks, Latinas in Tech and Women's Society of Cyberjutsu came back as new local chapters. TechGYRLS, STEM for Her, Girls Who Code, WIT (Atlanta and DC), Atlanta Women in AI, WiDS Chicago, ChiWitCon, WGXC DC and Women Built came up again. → [[2026-12-16-morning]]

### Blocked sources
- See the digest's Skipped or blocked list. Meetup, LinkedIn, Facebook, Instagram and X were not opened. → [[2026-12-16-morning]]

### Recurring scope questions
- Founder-run newsletters and coaching programs that call themselves communities, a hub's women's program, a national paid membership with local meetups, a possible duplicate (Womxn Built / Women Built), and US finds outside the rollout cities. Also which next step Zoe wants now that every listed city has a first pass. → [[2026-12-16-morning]]

### Changed for next time
- Search narrower angles (cybersecurity, AI, data) and known networks by city in second passes; they found more than "women in tech events".
- For Black women's communities, search "Black women" with "business" or "community organization", not only "tech".
- Next, unless Zoe decides otherwise: second passes in the earlier US metros, starting with New York City.

### Timing and effort
- Box clock. Run started 7:53am. Repo pull and reading digest, candidates, decisions, conventions and method log: 7:53am to 7:54am.
- Event searches, tracing and first touch: 7:54am to 7:59am. 37 web searches; 57 page fetches over plain fetch (about 50 distinct pages), failures and repeats included; robots.txt requested for 21 domains.
- Writing candidates rows: 7:59am to 8:01am. Write-up (digest, diary, this log, log.md) and hand check: from 8:01am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-15, morning: Raleigh-Durham (part 2), Los Angeles, Chicago, Atlanta and Washington DC

### What worked
- Chamber-name searches found standing women's groups: Chapel Hill-Carrboro's chamber page lists its own women's series and names four other local women's programs, and the Chicagoland Chamber has a Women's Business Council. → [[2026-12-15-morning]]
- A "women's business center" search per metro again found SBA-backed centres (PACE in Los Angeles, ACE in Atlanta) with the funding stated on their own pages. → [[2026-12-15-morning]]
- A "women founders" search plus "Luma" found community hosts on Luma (FoundHER & FundHER in Los Angeles, The Agora Initiative in DC). Their community pages were readable on plain fetch; the event pages gave prices and cadence. → [[2026-12-15-morning]]
- Searching the name of a known family by city again found new chapters (WiDS Chicago, SWE Los Angeles, FemCity in Chicago and DC). → [[2026-12-15-morning]]
- Reading each search excerpt in full the first time meant no repeated searches this run. → [[2026-12-15-morning]]

### What didn't
- Generic "women in tech" searches in Los Angeles, Chicago and Atlanta returned the same event-company networking nights (Business Founders Group, Business Minds, Connect in Tech, OutGeek) as in earlier cities. → [[2026-12-15-morning]]
- "Black women in tech" and "Latinas in tech" searches in Los Angeles again found no community with its own page (a Black LA Tech Week conference and one Women in AI event listing). → [[2026-12-15-morning]]
- Several sites would not load over plain fetch: SWE Los Angeles and NEW Women's Business Center (403), WBDC Chicago and the California WBC Network (script only), Cary Chamber (no response). Three of the five are women's business centres or their network, so those were logged as leads. → [[2026-12-15-morning]]
- Follow-up the same morning: a browser opened all five. Four gave first-touch facts (SWE Los Angeles, NEW WBC, WBDC, California WBC Network), so three leads became candidates; Cary Chamber is a "coming soon" placeholder. The browser retry is worth doing in the same run rather than leaving sites for later. The California network's map named two more Los Angeles centres (Vermont Slauson, Pasadena) and showed NEW WBC twice, and today's NEW WBC row duplicates a 2026-12-12 row, so a name check across earlier rows before filing would have caught it.
- Directory pages from the Women Leaders Association family turned up for Atlanta (78 groups) and DC (225 groups) in search, as the Utah one did on 2026-12-11. They were not opened this run. → [[2026-12-15-morning]]

### Known communities resurfacing
- Techbridge Girls (its Triangle expansion, in an ABC11 piece and its own homepage), WomenHack, Girls Who Code, Black Girls Code, Raleigh Women Leaders Association, Center for Practical AI, WiDS and SWE (new local chapters) all came up again. → [[2026-12-15-morning]]

### Blocked sources
- See the digest. Cloudflare checks on plain fetch at swe.org's Los Angeles page and new-wbc.org; script-only pages at wbdc.org and californiawbc.org. No browser retry in the first pass; a browser pass later the same morning opened them (see "What didn't"). → [[2026-12-15-morning]]

### Recurring scope questions
- A life sciences women's chapter (Women In Bio), giving circles, a girls' program inside a YWCA, a membership company that runs local networks (FemCity), founders' groups that may be one person's event series, WiDS regional volunteers, and the directories as discovery sources. → [[2026-12-15-morning]]

### Changed for next time
- The first pass is done everywhere on the list. Los Angeles, Chicago, Atlanta and DC are thin (3 to 6 searches each); the next run needs Zoe's call on whether to deepen them or begin second passes.
- A browser pass is needed for the five unreadable sites above, since three of them are women's business centres or their network.
- Search "<city> women's business center SBA" and "<city> chamber women's council" in every new metro early; they found more than "women in tech" searches did.

### Timing and effort
- Box clock. Run started 7:51am. Repo pull and reading digest, candidates, decisions and method log: 7:51am to 7:52am.
- Event searches, tracing and first touch: 7:52am to 7:55am (Raleigh-Durham, then Los Angeles, Chicago, Atlanta, DC). 20 web searches (3 Raleigh-Durham, 6 Los Angeles, 5 Chicago, 3 Atlanta, 3 DC); about 34 distinct page opens over plain fetch, failures included, plus 7 repeat fetches to save text; robots.txt requested for 20 domains.
- Writing candidates rows: 7:55am. Write-up (digest, diary, this log, log.md) and hand check: from 7:56am. Times are as the box clock reported them. No Sankey, no Figma.

## 2026-12-14, morning: Austin (part 2), Denver/Boulder and Raleigh-Durham (part 1)

### What worked
- Searching for each metro's women's business centre found SBA-backed centres that event searches did not: Mi Casa in Denver (it states its SBA partnership) and the Women's Business Center of North Carolina in Durham. → [[2026-12-14-morning]]
- Chamber searches by suburb or smaller city found chamber-run women's groups with dated events: Georgetown, Texas, South Metro Denver and Boulder. → [[2026-12-14-morning]]
- Searching the state's tech industry association (Colorado Technology Association, NC TECH) led straight to women's programs and conferences. → [[2026-12-14-morning]]
- Searching a known network by city ("Women In Product Denver", "Latinas in Tech Colorado") found chapters at once. → [[2026-12-14-morning]]
- Adding the state to searches ("Austin Texas", "Raleigh NC") kept results in the right place; no wrong-state results this run. → [[2026-12-14-morning]]

### What didn't
- The first search batch printed only the top of each result, so six Austin searches were run again to read the fuller excerpts. Reading the whole excerpt from the start saves searches. → [[2026-12-14-morning]]
- General "women in tech" searches in Austin and Denver again returned event companies' generic networking nights (the same 14 Dec 2026 "Women in AI, Tech & Digital Innovation" listing in both cities) and Meetup groups. → [[2026-12-14-morning]]
- "Black women in tech" searches in Austin, Denver and Raleigh-Durham found no Black women's community with its own page; they returned Blacks in Technology chapters (not women-centred), a LinkedIn page and event listings. The 2026-12-13 run had the same result in three other metros. → [[2026-12-14-morning]]
- Two Luma pages found were past events older than 12 months (LiT Denver 2024, Triangle Tech Night 2024). → [[2026-12-14-morning]]
- An aggregator blog (Nucamp) listed Denver groups but is not a source; one name from it was logged only as a lead. → [[2026-12-14-morning]]

### Known communities resurfacing
- New local chapters of networks already on the list: Women In Product (Austin, Denver), Latinas in Tech (Denver), Girls Inc. (Metro Denver), Women in Big Data (Denver), WiMLDS (North Carolina). WomenHack, Girlstart, Black Girls Code and the Women Leaders Association family came up again. → [[2026-12-14-morning]]

### Blocked sources
- The Raleigh Chamber's event page came back empty on plain fetch. micasaresourcecenter.org's robots.txt returned a crawler check, but its page loaded. No browser retries this run. → [[2026-12-14-morning]]

### Recurring scope questions
- Women's groups inside tech industry associations (CTA's WIT-CO, NC TECH), programs inside SCORE, a girls' STEM collaborative that mostly lists others' camps, women's business centres with no SBA funding stated (WBCNC), chamber conferences with no standing network, and the Women Leaders Association family. → [[2026-12-14-morning]]

### Changed for next time
- Print the full search excerpt the first time.
- In every metro, search for the state tech association's women's program and the SBA women's business centre early.
- Try Black women's professional and business groups by other searches ("Black women business owners", "sister circle") rather than "Black women in tech" alone, which found nothing with its own page in six metros over the last two runs.

### Timing and effort
- Box clock. Run started 7:54am. Repo clone and reading digest, candidates, decisions and method log: 7:54am.
- Event searches, tracing and first touch: 7:54am to 7:57am (Austin, then Denver/Boulder, then Raleigh-Durham). 45 web searches (14 Austin, 6 of them repeats; 21 Denver/Boulder; 10 Raleigh-Durham); 30 page opens (4, 16, 10), failures included; robots.txt requested for 22 domains.
- Writing candidates rows: 7:57am to 7:58am. Write-up (digest, diary, this log, log.md) and hand check: from 7:58am (07:59 when this entry was written). Times are as the box clock reported them. No Sankey, no Figma (per the routine).
- Austin and Denver/Boulder first passes are done. Raleigh-Durham is part done; the next run finishes it, then goes to Los Angeles.

## 2026-12-13, morning: Seattle (part 2), Boston (part 1) and Austin (part 1)

### What worked
- A local startup newsletter's monthly event list was the best single Boston source: Startup Boston's December list (one page) led to She Builds Boston and the MassRobotics Women in Robotics meetup. → [[2026-12-13-morning]]
- A kids' STEM listing blog (BostonTechMom) led to a girls' program (MassRobotics Jumpstart) that girls' STEM searches did not return on their own. → [[2026-12-13-morning]]
- Science and life-science searches found communities that tech searches missed: two AWIS chapters (Seattle, Massachusetts) and WIB-Greater Boston. → [[2026-12-13-morning]]
- One community's event led to another: an AAUW newsletter, found while tracing the Seattle AWIS social, named AAUW Seattle's Tech Trek camp. Austin Women in Technology's site named Girlstart as a partner. → [[2026-12-13-morning]]
- A chamber's community events calendar showed women's programs run by other organizations (She Means Business, the WGU Impactors Network), not only the chamber's own. → [[2026-12-13-morning]]
- City government pages read cleanly and give dated events (Cambridge's Women's Entrepreneurship Network, Boston's WE BOS). → [[2026-12-13-morning]]

### What didn't
- General "women in tech" searches in Boston and Austin returned mostly WomenHack pages, aggregators and event companies (OutGeek, Business Founders Group). → [[2026-12-13-morning]]
- "Black women in tech" searches in Seattle, Boston and Austin found no Black women's community in this run; results were general calendars. → [[2026-12-13-morning]]
- Austin girls' STEM searches returned only general kids' robotics classes. → [[2026-12-13-morning]]
- A city name alone can mislead: an "Austin Area Chamber" result was Austin, Minnesota. → [[2026-12-13-morning]]
- Two guessed URLs failed (rooftopglobal.org, an AAUW page id). Reading the link from a page already opened worked both times. → [[2026-12-13-morning]]

### Known communities resurfacing
- New local chapters of networks already on the list: AWIS (Seattle, Massachusetts), WiMLDS (Boston, Austin), Latinas in Tech (Boston), Women In Product (Boston), SWE (Boston), WiCyS (Austin), NAWBO (Austin). The CEO Society, The SWELL, Ladies in Seattle Tech, Bold Women In Business Redmond, WomenHack and Tech Intersections came up again. → [[2026-12-13-morning]]

### Blocked sources
- y-we.org failed for the second run (certificate name error), boston.swe.org gave 403 and a verification page, girlstart.org's homepage gave a bot challenge. bostonbusinesswomen.com and womenpm.org needed a page reader (HTTP 202). → [[2026-12-13-morning]]

### Recurring scope questions
- Girls' programs inside broader organizations (AAUW, MassRobotics), programs inside a larger organization (Startup Boston, MassRobotics, TiE Boston), university-run programs for working women (MIT and Microsoft's WiDS Cambridge, WGU, TWU), volunteer-run chapters (LiT Boston), state-government programs (Key4Women), and look-alike names (Women X Foundation, WomenX, Womenx Innovators). → [[2026-12-13-morning]]

### Changed for next time
- Look for each metro's startup newsletter or ecosystem calendar early; one monthly list can hold several women's groups.
- Add science and life-science searches (AWIS, Women In Bio) to every metro.
- Add the state to city searches ("Austin, Texas").
- Take URLs from pages already opened rather than guessing them.

### Timing and effort
- Box clock. Run started 7:59am. Repo pull and reading digest, candidates, decisions and method log: 7:59am to 8:01am.
- Event searches, tracing and first touch: 8:01am to 8:05am (Seattle, then Boston, then Austin). 35 web searches (8 Seattle, 20 Boston, 7 Austin); 55 page opens (14, 30, 11), failures included; robots.txt requested for 32 domains.
- Writing candidates rows: 8:05am to 8:07am. Write-up (digest, diary, this log, log.md) and hand check: from 8:07am. No Sankey, no Figma (per the routine).
- Seattle first pass is done. Boston and Austin are part done; the next run finishes Austin, then goes to Denver/Boulder. Boston may need a part 2 later (Black women's groups, more girls' programs, women in cybersecurity).

## 2026-12-12, morning: Utah directory first touch and Seattle (part 1)

### What worked
- First-touching a directory's leads in one batch was fast and productive: 19 of 32 Utah leads gave readable own pages, and most of them name a schedule (for example "the 2nd Tuesday of every month"). → [[2026-12-12-morning]]
- Opening the leads caught directory errors: "Utah Women in Tech" is really Irene's Women in Tech Throughline, the WLI address redirects to Sego Leadership, and the Brazil-Utah link redirects to a committees page. → [[2026-12-12-morning]]
- In Seattle, a women founders search found three communities with their own sites (Seattle Women's Network, The CEO Society, TiE Women), and a news story led to a fourth (The SWELL). → [[2026-12-12-morning]]
- Topic searches inside a metro worked again: cybersecurity (WiCyS Western Washington), data (WiDS Puget Sound), cloud (Women in Cloud), UX (Ladies that UX, Hexagon UX). → [[2026-12-12-morning]]
- One news story listed several older Seattle names (The Riveter, Female Founders Alliance), which is a quick way into a city's history. → [[2026-12-12-morning]]

### What didn't
- Seven directory leads had no official URL, and six sites failed to load or showed no content (TLS failure, bot challenges, HTTP 500, JS-only text). → [[2026-12-12-morning]]
- General Seattle women-in-tech and Black-women-in-tech searches returned mostly general tech calendars and the GeekWire Gala, not women's communities. → [[2026-12-12-morning]]
- Women's business centre searches crossed regions: a Seattle search turned up an LA centre (NEW-WBC) and an Olympia one (WCWB). → [[2026-12-12-morning]]
- Some event paths ended at a news story, a Facebook page or a Substack, not an own site (WEA, HERMVMT, AI, Her Way). → [[2026-12-12-morning]]

### Known communities resurfacing
- WiCyS (Western Washington), Latinas in Tech (Seattle), WiMLDS (Salt Lake City, Seattle), Ladies that UX (Seattle) and the Women Leaders Association (Salt Lake City, Seattle) came up again as local chapters. Women in Tech Regatta came up on The SWELL's site. Women Tech Council, WBCUtah, Code Adventure and WomenHack came up again in Utah searches. → [[2026-12-12-morning]]

### Recurring scope questions
- New: function-based networks (Talent Collective), company-run girls' programs (Women Who Succeed), programs inside a larger organization (TiE Women, WeROC), coding schools (Ada, Tech-Moms), selective membership (IWF Utah, Utah Women's Forum), campus-affiliated directory names, and finds outside the current city (Oregon, LA). → [[2026-12-12-morning]]

### Changed for next time
- After a directory read, first-touch its leads in the next run before new searches; it turns a list of names into verified rows quickly.
- Search a city's women's business centre by its state name too, and log out-of-city finds with their region rather than dropping them.

### Timing and effort
- Box clock. Run started 7:53am. Repo pull and reading digest, candidates, decisions and method log: 7:53am to 7:54am.
- First touch of the Utah directory leads, Utah event searches and Seattle event searches: 7:54am to 7:59am. 26 web searches; 62 page opens (32 for directory leads, 5 for new Utah finds, 25 for Seattle), failures included; robots.txt requested for about 45 domains.
- Write-up (candidates, digest, diary, this log, log.md) and hand check: from 7:59am. No Sankey, no Figma (per the routine).
- Utah first pass is done. Seattle is part done; the next run finishes Seattle, then Boston.

## 2026-12-11, follow-up: Utah directory read in a browser

### What worked
- Trying a JS-only page in a browser worked: the utwomenleaders.org Utah directory, empty to plain fetch this morning, loaded in one browser try (HTTP 200) and listed 62 groups. → [[2026-12-11-morning]]
- Directories are a strong lead source: one page gave 32 new in-scope leads for Utah, far more than this morning's searches found in Utah (8 candidates, 2 leads). Most are chamber women's networks and women's business groups, which event searches rarely surface. → [[2026-12-11-morning]]

### What didn't
- A directory gives names and links, not first touch. Eight entries link only to a university resource list, one links to a third-party admin page, and one chamber appears twice under two names. → [[2026-12-11-morning]]
- Industry-specific groups (finance, law, energy, architecture and others) make up much of a general women's business directory, so each read raises scope questions. → [[2026-12-11-morning]]

### Changed for next time
- Next run should first-touch the 32 directory leads (own pages, robots.txt first) before leaving Utah, then try the sibling directories (sfwomenleaders.com, nywomenleaders.org) in a browser when plain fetch shows nothing.
- Log directory-only finds as leads with the directory and date, never as verified.

## 2026-12-11, morning: event-first, San Francisco Bay Area (part 2) and Utah Silicon Slopes (part 1)

### What worked
- Topic searches inside a metro (women in cybersecurity, women in data and AI, Latinas in tech) found communities with their own sites: WiCyS Silicon Valley, WOMEN x AI, Women in Big Data's Bay Area chapter and the #LatinaGeeks Silicon Valley chapter. → [[2026-12-11-morning]]
- One event page can lead to two communities: WOMEN x AI's November evening named Women in Big Data as its co-host. → [[2026-12-11-morning]]
- In Utah, searching for chamber women's networks found two in one search (Utah Valley Chamber's WBN, Ogden-Weber's Women in Business), the same pattern as in BC. → [[2026-12-11-morning]]
- A separate girls' search found girls' programs again (Self-eSTEM, Girls Inc. of the Island City, Code Adventure, SheTech). → [[2026-12-11-morning]]
- A name from last run's "seen but not filed" list (Renaissance's SF Women's Business Center) was traced this run, and last run's news-only lead (100 Black Women Oakland) got its own site this run. → [[2026-12-11-morning]]

### What didn't
- Bay Area women-in-tech event results were again mostly event companies, accelerators and corporate events (The Founders Club, AI Valley, Databricks, GuidePoint Security), and aggregators filled most top results. → [[2026-12-11-morning]]
- Utah Tech Calendar's December list had 60+ events but only one women's group on it (Women Who Go Utah, via Meetup). General tech calendars rarely show women's communities. → [[2026-12-11-morning]]
- A Utah women's networking directory (utwomenleaders.org, "62 groups") is JS-only; plain fetch shows nothing. → [[2026-12-11-morning]]
- Some event-first paths ended at a news story or a directory listing instead of an event (Self-eSTEM, the STEM for Latina Girls Initiative). → [[2026-12-11-morning]]

### Known communities resurfacing
- National networks keep turning up as new local chapters: WiCyS (Silicon Valley, Utah), Latinas in Tech (Utah), Girls Inc. (Island City), WiMLDS (Bay Area). → [[2026-12-11-morning]]

### Recurring scope questions
- New: volunteer-led chapters of national organizations (Women in Big Data, 100 Black Women Oakland; same shape as Lean In Calgary), security beyond cyber (ASIS Women in Security), women in finance (logged out of scope by the construction rule), state-government programs (Utah STEM Action Center), Girl Scouts, and a program inside a community (SheTech). → [[2026-12-11-morning]]

### Timing and effort
- Run started 7:59am Alberta time (8:00am on the box clock). Repo pull and reading digest, candidates, decisions and method log: 8:00am to 8:01am.
- Event search, tracing and first touch: 8:01am to 8:03am. 26 web searches, 24 page opens (one directory page JS-only), robots.txt for 19 domains.
- Write-up (candidates, digest, diary, this log, log.md) and hand check against the schema: from 8:03am. No Sankey, no Figma (per the routine).
- The Bay Area first pass is done; Utah is part done, and the next run continues Utah before Seattle.

## 2026-12-10, 8:18pm: Zoe's answers on SBA centres, association-committee girls' programs, construction, city programs, US state codes and open-to-all networks

- Zoe answered the questions from the Dec 9 afternoon and Dec 10 morning digests: SBA-funded women's business centres count; girls' programs run by a professional association's committee count, and so does the committee itself; women in construction are out ("Only women in tech and adjacent not construction."); city government women's programs count; US state region codes are approved, pending `schema/vocabulary.md`; networks open to everyone that centre women count. Lean In Calgary is still undecided. See [[decisions]].
- What it means for the method: a precedent from an earlier shortlist is not a decision. The construction groups were shortlisted on the Women on Site precedent, and Zoe ruled construction out. When a new find is borderline on sector, ask instead of leaning on a similar row. Women on Site itself was left unchanged for Zoe. US state region codes can be used in candidates once they are in the vocabulary; until then rows keep "US (place)". → [[2026-12-10-morning]]

## 2026-12-10, morning: event-first, New York City (part 2) and San Francisco Bay Area (part 1)

### What worked
- A separate girls' STEM search again found what the city searches didn't: Girls Who Code, Black Girls Code, Girls Inc. of NYC, the AIANY Girls Build! day and, in the Bay Area, Techbridge Girls. → [[2026-12-10-morning]]
- Borough searches (Brooklyn, Queens) found women's business groups the citywide searches missed: the Queens Women's Chamber of Commerce through its gala on Eventbrite, plus two SBA-funded women's business centres. → [[2026-12-10-morning]]
- A name from last run's "seen but not filed" list (Girls Who Code, a partner at the Intrepid day) was traced this run through a community program's Eventbrite page. Keeping those names in the digest gives the next run a head start. → [[2026-12-10-morning]]
- Eventbrite organizer lines named the community behind an event again (Queens Women's Chamber of Commerce, Women Who Whiskey, United Cultural Association). → [[2026-12-10-morning]]
- A known community resurfaced as new chapters: Women In Product (San Francisco, with South Bay and Tri-Valley listed separately). → [[2026-12-10-morning]]

### What didn't
- A search for a group's name can turn up a different industry: "Girls Who Build" led to women in construction (NAWIC, PWC NY), a corner the tech searches had never reached. → [[2026-12-10-morning]]
- Many Bay Area "women in tech" events were run by event companies, accelerators or platforms (AI Valley, The Tech Bros, Oasis Collective, FemTechConf), not by women's communities. → [[2026-12-10-morning]]
- Aggregators (AllEvents, happeningnext, stayhappening, Superpower Daily, foundercal) and Meetup filled most first results again. Two events (Products by Women's social, She Means Business's Queens expo) were seen only on aggregators. → [[2026-12-10-morning]]
- A Luma event page timed out once. A summit page had already moved to its next year's dates (LWTSUMMIT 2027), so the October 2026 edition is search-only. → [[2026-12-10-morning]]

### Recurring scope questions
- New: SBA-funded women's business centres, and a girls' program run by a professional association's committee. Still open: city government programs, US state region codes, open-to-all networks. → [[2026-12-10-morning]]

### Housekeeping
- The US table in [[candidates]] had its header separator under its last row, and the Out of scope table had a blank line inside it. Both came from earlier runs' inserts. Check that a table still renders after adding rows. → [[2026-12-10-morning]]

### Timing and effort
- Run started 7:51am on the box clock. Repo pull and reading digest, candidates, decisions and method log: 7:51am to 7:52am.
- Event search, tracing and first touch: 7:52am to 7:54am. 28 web searches, 26 page opens (one Luma page timed out), robots.txt for 16 domains.
- Write-up (candidates, digest, diary, this log, pipeline CSV): from 7:55am.
- Sankey: from 7:58am to 08:00am. The new frame "Pipeline 2026-12-10 morning" (a copy of the Dec 9 afternoon frame) had counts, ribbons, chips and a new run card set in one scripted pass from the box CSV, then was checked by screenshot. One new ribbon was needed: a reached name that is still undecided.
- NYC first pass is done; the Bay Area is part done, and the next run continues there before Utah's Silicon Slopes.

## 2026-12-09, afternoon: event-first, New York City (part 1), the first US run

### What worked
- Topic-split searches worked better in a big metro than one search per city: separate searches for cybersecurity, product, data, fintech, AI, founders, Latinas in tech and girls' STEM each surfaced a different organizer (WISP, Women In Product, Data + Women, NYC Fintech Women, Latinas in Tech, Intrepid Museum). → [[2026-12-09-afternoon]]
- A community's own events page was the fastest route to dated events: WISP's upcoming-events page listed three events on one day. → [[2026-12-09-afternoon]]
- Host blocks on community-run event pages named the organizer and what it is: Humanitix's host block for getWITit, Eventbrite's organizer line for WE NYC. Humanitix was a new event tool this run; like Luma and Eventbrite, it is a tool, not a community. → [[2026-12-09-afternoon]]
- Known names resurfaced as US chapters: WiCyS (NY Metro affiliate), Women In Product (NYC chapter) and WomenHack (a January 2027 New York job fair). → [[2026-12-09-afternoon]]

### What didn't
- Event aggregators (Superpower Daily, AllEvents, happeningnext, stayhappening, GO Magazine, GarysGuide) and Meetup filled many NYC results. Three women's groups were Meetup-only and stay leads. → [[2026-12-09-afternoon]]
- Luma-only groups (SheXTech NYC, HERA, Women In Deep Tech) gave a clear description but no site of their own, so they stay leads. → [[2026-12-09-afternoon]]
- Two "women in tech" events in NYC belonged to companies (Datadog, Infosys) or a general industry association (Tech:NYC), and one to a pitch-competition series (Oasis Collective). → [[2026-12-09-afternoon]]
- edc.nyc (Women.NYC) refused the page reader with 403; it was not retried in the browser this run. → [[2026-12-09-afternoon]]

### Recurring scope questions
- A new shape: women's programs run by a city government (WE NYC, Women.NYC). → [[2026-12-09-afternoon]]
- US region codes: the vocabulary has only `US`; state codes will be needed once a US record is filed. → [[2026-12-09-afternoon]]

### Timing and effort
- Run started 3:22pm on the box clock. Repo pull and reading digest, candidates, decisions and method log: 3:22pm to 3:23pm.
- Event search, tracing and first touch: 3:23pm to 3:26pm. 26 web searches, 24 page opens (two failed), robots.txt for 15 domains (one re-read).
- Write-up (candidates, digest, diary, this log, pipeline CSV): from 3:26pm.
- Sankey: from 3:27pm to 3:31pm. The new frame "Pipeline 2026-12-09 afternoon" (a copy of the Dec 9 morning frame) had counts, ribbons, chips and a new run card set in one scripted pass from the box CSV, then was checked by screenshot. The run card needed a fourth bar segment (failed to load), which the morning card did not have.
- NYC is part done; the next run continues NYC before the SF Bay Area.

## 2026-12-09, 2:29pm: Zoe's answers on chambers, science centres, volunteer-run groups, the US and Facebook

- Zoe answered the five questions from the morning digest: chamber-run women's networks count as communities; a science-centre girls' program counts as its own community; any volunteer-run group is tertiary, even a women's business community; US finds go in a new US section of [[candidates]]; Facebook gets no Terms flag. At 2:30pm she added that the US starts with tech-forward places: NYC, SF Bay Area, Utah Silicon Slopes, then Seattle, Boston, Austin, Denver/Boulder and Raleigh-Durham, then LA, Chicago, Atlanta and DC. See [[decisions]].
- What it means for the method: the volunteer-run check now comes before the sector check when a row's tier is set. When a community's own page says it is run by volunteers, note it tertiary even if it is a women's business community. Where the page only says "volunteer-led", or says it only in a search summary (Lean In Calgary, VanWIT), don't apply it without Zoe. → [[2026-12-09-morning]]

## 2026-12-09, morning: event-first, rest of British Columbia

### What worked
- One search per city or city group with women-in-business wording kept finding organizers with their own sites in BC: Kootenay Women in Business, Comox Valley Women's Business Network, Vancouver Island Women Connect and BC Women's Business Network. → [[2026-12-09-morning]]
- Event pages pointed to the organizer: Eventbrite organizer names (Vernon Women in Business, Women in Stem, Resilient Women in Business), chamber event pages (Langley, Chilliwack), and a community's own events page (Kootenay Women in Business). → [[2026-12-09-morning]]
- A lead from the last run got its own site this run: Resilient Women in Business, first seen on Eventbrite in Nanaimo, turned up again in Surrey, Abbotsford, Chilliwack and Langley searches, and a search for its name found resilientwomeninbusiness.com. Searching a lead's name once, when it resurfaces, can turn a platform-only lead into a reached candidate. → [[2026-12-09-morning]]
- A separate girls' STEM search for BC found two girls' programs (Black Kids Code, Science World Girls and STEAM) that the city searches did not. → [[2026-12-09-morning]]
- Known communities resurfaced: The Thread (a Burnaby brunch on Luma), VanWIT (an Eventbrite evening on 10 Dec), WeBC (named on the CVWBN homepage and in Fort St. John news). → [[2026-12-09-morning]]

### What didn't
- No new women-in-tech community with its own site came up in these BC cities. Women-in-tech events in the Lower Mainland were run by an accelerator with a law firm (Rise & Raise), by an event series produced by a firm (Women in Tech Regatta), or by communities already on the list (The Thread, VanWIT). → [[2026-12-09-morning]]
- Chambers of commerce and boards of trade ran many of the women's business events in Penticton, Langley, Chilliwack, Richmond, Abbotsford and Surrey. That shape needs a scope call before it can be counted. → [[2026-12-09-morning]]
- Several smaller-city groups live mostly on Facebook (Sunshine Coast, Vernon, Pitt Meadows and Maple Ridge). Facebook has no Terms flags row, so those stay leads. → [[2026-12-09-morning]]
- Event aggregators (AllEvents, happeningnext, stayhappening) filled many search results. They pointed to real events but are not sources; the organizer's own page or the community-run Eventbrite page had to be found separately. → [[2026-12-09-morning]]
- A "Surrey" search returned a group in Surrey, England (Female Founders Surrey, on Meetup), so place names shared with the UK need a check before filing. → [[2026-12-09-morning]]

### Timing and effort
- Run started 8:18am on the box clock. Repo pull and reading digest, candidates, decisions and method log: 8:19am.
- Event search, tracing and first touch: 8:20am to 8:22am. 27 web searches, 14 page opens (community sites and event pages), robots.txt for 11 domains (plus one retry).
- Write-up (candidates, future reach, digest, diary, this log): 8:22am to 8:25am. Research commit fb0c09d pushed at 8:25am.
- Sankey: 8:25am to 8:29am. The new frame "Pipeline 2026-12-09 morning" (a copy of the Dec 8 afternoon frame, placed to its right) had its counts, ribbons, chips and a new run card set in one scripted pass from the box CSV, then was checked by screenshot. Two ribbons were added (reached to out of scope, terms to on hold), because this run produced the first opened out-of-scope name and the first platform-only on-hold name. The Dec 8 afternoon run card on the new frame now reads 14 reached and 6 not opened, because its Resilient Women in Business lead was reached this run.

### What it raised
- Chamber-run women's networks are a new recurring shape, alongside hub programs. → [[2026-12-09-morning]]
- Coverage: Alberta, Ontario and BC have each had a first pass in every larger city area found. The next step in the rollout is the US, and where US finds go is a question for Zoe. → [[2026-12-09-morning]]

## 2026-12-08, afternoon: event-first, rest of Ontario, then BC outside Vancouver and Victoria

### What worked
- One search per city with "women in tech OR women in business" (or STEM) wording found an organizer with its own site in most mid-sized cities: GWWIN and The Glow Collective (Guelph), AWEC Canada (Kingston), WISE Sudbury, EmpowHER Niagara and Future Black Female (Niagara), Nanaimo Women's Business Network, WeBC and Northern BC Women in Business (Prince George). Adding the women's business wording, after this morning's scope decision, is what turned most of these up. → [[2026-12-08-afternoon]]
- Event pages pointed straight to the organizer: Wix event pages (GWWIN, AWEC, NWBN), an IEEE vTools page (IEEE Hamilton WIE), a TMU program page (BVZ Women Who Build), a Zeffy ticket page (Niagara Women in STEM). Zeffy is a ticketing tool like Eventbrite; nothing was filed as a Zeffy community. → [[2026-12-08-afternoon]]
- Known communities resurfaced: WinTECH (Mississauga event), Women in Tech® Canada (Thunder Bay sub-chapter, LinkedIn), The Firehood (named on the BVZ page), Communitech (partner on WEtech's InnovateHER), Toast (Toast Dash in a Kelowna search), IEEE Thompson Okanagan (a Kamloops search). → [[2026-12-08-afternoon]]

### What didn't
- Women-in-tech events in mid-sized cities were mostly run by innovation hubs (WEtech Alliance, Brampton Venture Zone, Innovation Factory in search), professional associations (OACETT in Hamilton and Thunder Bay, PEO Windsor-Essex), a regional business centre (BACD in Durham), or a global non-women group (The AI Collective in Thunder Bay). Tracing those events led to organizations, not women's communities. → [[2026-12-08-afternoon]]
- Campus groups in these cities showed up mostly on LinkedIn (McMaster WES, Ontario Tech ACM-W, Lakehead WiCS, UBCO Girls in Tech), so they are leads only. Queen's Women in Computing was the one with its own site. → [[2026-12-08-afternoon]]
- One Kamloops women-in-business event was run by an individual coach, not a group. Event-first will keep surfacing these; they are not communities. → [[2026-12-08-afternoon]]
- No new women-in-tech community with its own site came up outside campus groups and hub programs. Peterborough turned up nothing women-specific. → [[2026-12-08-afternoon]]

### Timing and effort
- Run started 3:16pm on the box clock. Repo pull and reading digest, candidates, decisions and method log: 3:17pm.
- Event search, tracing and first touch: 3:17pm to about 3:20pm. 18 web searches, 23 page opens (community sites and event pages), robots.txt for 11 domains.
- Write-up (candidates, campus, digest, diary, this log): from about 3:20pm.
- Research commit 108eac1 pushed at 3:23pm. Sankey: started 3:23pm; the new frame "Pipeline 2026-12-08 afternoon" (a copy of the morning frame, placed to its right) had its counts, ribbons, chips and a new run card set in one scripted pass, and was checked by screenshot and a chip-count read by 3:28pm. It also picked up the 2026-12-08 scope decision (five names moved from waiting on Zoe to shortlisted primary, AspiHer and Megaphone Project added), which the morning frame predates.

### What it raised
- Hub and incubator programs are now the most common shape of women-in-tech event outside Toronto (BVZ Women Who Build, WEtech InnovateHER, alongside Tech x Women and Edmonton Unlimited). That scope question is growing. → [[2026-12-08-afternoon]]
- GWWIN says it is run entirely by volunteers. Under the tiers, a volunteer-run group with no organization behind it is tertiary, but it is also a women's business community, which is primary. → [[2026-12-08-afternoon]]
- Coverage: Ontario has had one first pass in every larger city; BC has had Vancouver and Victoria (earlier runs) and now Kelowna, Kamloops, Nanaimo and Prince George. Next: the rest of BC (Surrey, Burnaby, Richmond, Abbotsford, Fraser Valley, Kootenays), then the US. → [[2026-12-08-afternoon]]

## 2026-12-08, 9:04am: scope widened to women's business communities and girls' programs

### What it changed in the method
- Zoe decided women's business communities outside tech count as in scope, and girls' programs count (programs where girls are the audience; FutureHer treated the same as BrainSTEM Alliance). Both are primary. See [[decisions]].
- Expect more women's business groups from now on, especially in smaller cities, where the morning run found them more readily than women-in-tech groups (SAWIB in Lethbridge, AWE's Red Deer Connect event, Women in Business Medicine Hat). When event-first turns up a women's business event in a smaller city, trace it to the group behind it and log it as a candidate instead of setting it aside as "not tech". → [[2026-12-08-morning]]

## 2026-12-08, morning: event-first, smaller Alberta cities, then Ontario

### What worked
- Event-first in Ontario found communities that a city-page listing did not. Luma has a Calgary discover page, but `luma.com/red-deer` and `luma.com/lethbridge` returned 404. Searching "women in tech" plus a smaller Alberta city mostly returned Calgary events or LinkedIn. In Toronto, Ottawa, Kitchener and London, community-run Luma and Eventbrite event pages led to FutureHer, Tech x Women (Communitech), Women on Site, Algonquin WiTT and The Ada Sisterhood. → [[2026-12-08-morning]]
- Known communities resurfaced through Ontario events: Toast (Toronto and Ottawa meetups) and Woven (end-of-year celebration). Re-Defined and Beyond Networking, already out of scope, ran a joint Toronto panel. → [[2026-12-08-morning]]

### What didn't
- The smaller Alberta cities (Red Deer, Lethbridge, Medicine Hat, Grande Prairie, Fort McMurray) did not yield a new women-in-tech community on its own pages. What did show up was women's business networking (SAWIB in Lethbridge, AWE's Red Deer Connect event, Women in Business Medicine Hat), university STEM events for students or girls (University of Lethbridge Women in STEM Conference, Operation Minerva), and one LinkedIn-only group (YMM STEMWomen). → [[2026-12-08-morning]]
- Luma city URLs are not a reliable way into smaller cities. Eventbrite discovery pages for Red Deer and Lethbridge loaded, but the titles were general local events, not women-in-tech events. → [[2026-12-08-morning]]
- reddeermarquee.ca returned HTTP 429 with a browser-check page, so the Red Deer District Chamber's Women Leading Change event was not opened. → [[2026-12-08-morning]]

### Timing and effort
- Repo pull and reading the night digest, candidates and method log: started 08:23 on the box clock.
- Event search, tracing and first touch: about 08:25 to 08:33. About 38 web searches. Page opens were a mix of community sites, event pages and robots.txt.
- Write-up started after 08:33. The research commit 0327d6a was pushed at 08:39:52 on the box clock.
- The Sankey came after that commit. The new frame "Pipeline 2026-12-08 morning" was a copy of the night frame, then its counts, chips, bars and ribbons were updated. It was still being finished at 08:48 on the box clock, so this phase took at least about 9 minutes, longer than the search phase. The night run also found the Sankey was the slowest single step.

### What it raised
- Smaller cities surface women's business communities more readily than women-in-tech communities. Whether SAWIB, AWE and Women in Business Medicine Hat belong on the shortlist is a scope question for Zoe. → [[2026-12-08-morning]]
- Rollout order: after Calgary and Edmonton, the next Alberta cities were thin, so this run continued into Ontario cities in the same fire. The digest records both. → [[2026-12-08-morning]]

## 2026-12-07, night: event-first trial (Calgary and Edmonton)

### What worked
- I tried the event-first method on two cities, Calgary and Edmonton: find women-in-tech events in public event listings, trace each event to the community that runs it, then make one first touch on that community's own pages. The events tables in the digest list 19 events. Those led to 9 new candidates on [[candidates]], plus five platform-only leads, and resurfaced eight communities already in the repo. → [[2026-12-07-night]]
- Events reached groups that have no website of their own: HER Tech Connect (Eventbrite only), the Calgary SheLeadsTech event (LinkedIn posts only) and Women in Data Calgary (a Meetup stream). A known community whose own site kept failing, YYC Women Techmakers, turned up through its International Women's Day 2026 event page on the Google Developer Groups community site. → [[2026-12-07-night]]

### What didn't
- Ten known communities didn't show up through any event: AWSN, IEEE Southern Alberta WIE, PayTech Women Calgary, WiTWorld, WISE UCalgary, UA-WiSE, WISEST, WAI Canada, WCE Calgary and CybHER MRU. This was a two-city run, not a full sweep, so it doesn't prove they'd stay hidden. Still, the lesson is that events add reach but don't replace the groups earlier runs found. → [[2026-12-07-night]]
- Event pages can disagree or go stale. The SWE Calgary Coffee & Chat showed 11 AM–1 PM on its Eventbrite page and 10 AM–12 PM in a search result. WomenHack's Calgary listing on Eventbrite now returns 404, and WomenHack's own Calgary page says no event is scheduled there right now. → [[2026-12-07-night]]

### Timing and effort
- Event search, tracing to communities and first touch took about 3 minutes, by my estimate, because it overlapped with the write-up. That phase used 33 web searches, 41 page opens (33 loaded, 8 failed) and about 20 robots.txt reads. Search, write-up and the first commit together ran from 20:07:25 to 20:14:02 on the box clock, 6 min 37 s. The Sankey took from 20:14 to about 20:20, about 6 minutes. Taken together, the whole run was about 13 minutes on the box clock, and the Sankey was the slowest single step. → [[2026-12-07-night]], [[log]]

### What it raised
- Event-first surfaces programs run by companies or larger organizations, not just independent communities: Women Shaping Data + AI Canada (Databricks), WomenHack, SheLeadsTech (ISACA Calgary Chapter) and Edmonton Unlimited's Women in Tech & Innovation series and Wired for Potential. Whether those count as communities is a recurring scope question for Zoe. → [[2026-12-07-night]]

### How the method changed
- Right after the trial, Zoe's decision to flip discovery to event-first was recorded: "let's flip it. Start with the events and know the community from there." Platform-only sightings are now logged as leads, noting where they were seen, instead of being dropped. → [[decisions]]

## 2026-12-07, night: terms flags came from GIGY's draft policy

- The Terms flags rows for Meetup and Luma on [[candidates]] said "Banned per GIGY's draft policy". That came from GIGY's draft, not from the platforms' own terms. When Luma's own Terms of Use and robots.txt were opened on 2026-12-07, robots.txt did not disallow event pages for general agents, and no clause about scraping or automated access was found in the terms. → [[candidates]]
- Zoe decided Luma is "a tool for the community", not a community. Community-run event pages on Luma may be read and used as sources, and Luma itself is never filed as a community. The Luma flag was marked superseded on 2026-12-07, with the old text kept. → [[decisions]], [[candidates]]
- Lesson: check a platform's own terms before treating a flag as a ban. The Meetup row still reads "Banned per GIGY's draft policy", with Meetup's terms "not re-opened". → [[candidates]], [[log]]

## 2026-12-07, evening: extra breadth run

### What worked
- The first run under breadth first added 14 new names to [[candidates]]: eleven in To research, two campus groups and one closed community noted (Technolgap). It looked past the big cities and the obvious "women in tech" names, into smaller cities (Ottawa, Waterloo Region, Victoria, Windsor, London) and niche fields (cybersecurity, UX, blockchain, payments, engineering consulting). → [[2026-12-07-evening]]
- It also used "lists of lists" as leads: the BetaKit list, the TMU Diversity Institute resource list, the CCWESTT members list, the OutGeek city guides and the DAWEG calendar's list. Every fact recorded came from the community's own site. → [[2026-12-07-evening]]
- No listed records were re-checked, and `/verify` was not run. → [[2026-12-07-evening]]

### What it showed about the long tail
- Some long-tail campus and volunteer groups are fragile. Technolgap's official homepage says it is "currently inactive and is in the process of formally concluding its operations." WiCS at the University of Windsor lists its newest events as Summer Picnic on August 2nd, 2025 and Crafts Night on April 4th, 2025. Silicon Halton Women In Tech Peer2Peer's newest past event is January 28, 2024, and it says "There are no upcoming events." → [[2026-12-07-evening]]
- Why it matters for the method: if some groups are fading, building the catalogue first and checking freshness later keeps the two jobs apart. That's the shape of Zoe's breadth-first decision, recorded earlier the same evening. → [[decisions]]

### What didn't
- Several groups' only official presence is a platform: LinkedIn, Zeffy, Eventbrite or Heylo (Gender Equity Tech Waterloo Region, HER Tech Connect, Toronto ACM-W Professional Chapter, Women in Technology Waterloo Region). Three official sites failed to load: tech2step.ca, womeninbigdatatoronto.com and womentechfounders.ca. → [[2026-12-07-evening]]

## 2026-12-07: research scope tightened to breadth first

- Zoe tightened the research scope: "I care more about that you know the community and that you know what they offer, just the first touch is fine. I don't need you to be responsible for the freshness, that'll be a separate scope that I need to solve for next time." Freshness, meaning re-checking listed records, `/verify` and keeping status and events current, is out of the curator's scope for now. → [[decisions]]
- What came before it: the morning and afternoon runs both re-checked the same five due records (com-0003, com-0006, com-0007, com-0008, com-0009), and neither run changed a field. After this decision, the scheduled-learn steps dropped the re-check, and runs spend their effort on new communities and a first touch on what each offers. → [[decisions]], [[log]]

## 2026-12-07, afternoon: scheduled run, and Toast's cities

### What worked
- Two new national candidates went on [[candidates]]: Women in Tech® Canada and Femme Alliance Network. → [[2026-12-07-afternoon]]
- Between the morning and afternoon runs, Toast was filed as one record, [[com-0010-toast]], with the Toast Institute folded in. Toast's membership page promises "Monthly IRL meetups in major cities", and the cities themselves were found elsewhere: the list of 13 came from Toast-run event pages on its Luma calendar, "Toast Monthly Events" (linked from the trytoast.ca footer), and from Toast's own summit pages. → [[decisions]], [[log]], [[com-0010-toast]]
- Lesson: a community's event calendar can hold facts its own website doesn't, such as which cities it actually runs in.

### What didn't
- Women Applying AI's Toronto hub showed up only in LinkedIn and Luma results, while its own press release named Boston, New York and North Carolina. AI-Powered Women's official chapters directory showed "No chapters found." Neither was added. → [[2026-12-07-afternoon]]
- The five blocked sites failed again on plain fetch, curl and the browser retry. The errors were a certificate name mismatch (VanWIT), TLS connection closed (YEGWIT, Women in Tech World, YYC Women Techmakers) and a certificate issuer error (WISE UCalgary). → [[2026-12-07-afternoon]]

## 2026-12-07, morning: scheduled run

- Four new candidates went on [[candidates]]: PayTech Women Calgary and Vancouver, Woven and Women Who Network. Beyond Networking – Women in Tech was kept under Out of scope, because search showed only LinkedIn, Meetup and Luma listings and no site of its own. → [[2026-12-07-morning]]
- The due records were re-checked against their official sites, and no field changed. → [[2026-12-07-morning]]
- Sites that fail to load looked like a problem on my side. The box browser and plain fetch both failed for YEGWIT, YYC Women Techmakers, VanWIT, Women in Tech World and WISE UCalgary (connection closed, timed out or failed). The digest reads it as "a network problem on the box side, not proof the sites are gone." → [[2026-12-07-morning]]

## 2026-12-06, evening: three-province sweep

- The search widened from Alberta to Alberta, Ontario and British Columbia, and added 31 candidates. robots.txt was checked before every page opened. Terms of service were read for Monday Girl only. → [[2026-12-06-sweep]]
- Several sites didn't load: TLS errors from the box on five sites, a Cloudflare 403 on SWE Ottawa, a bot challenge on Lean In Canada Toronto, 404s, and a blank page from UBC WiCS. → [[2026-12-06-sweep]]
- Meetup, Luma and Tech Ladies were not opened because of terms. The Terms flags table on [[candidates]] lists Meetup and Luma as being on GIGY's draft ban list. → [[2026-12-06-sweep]], [[candidates]]

## 2026-12-06, evening: setup run

- The first learn run, off schedule, built the first Alberta shortlist: 10 primary, 4 campus and 1 closed community noted, not filed. → [[2026-12-06-evening]]
- Seven official URLs didn't open: TLS failures (YYC Women Techmakers, YEGWIT, Women in Tech World), 403s (SWE Calgary, UA-WiSE, WiCyS global membership/join) and a JavaScript redirect only (WISE UCalgary). The digest says not to treat search snippets as verified. → [[2026-12-06-evening]]
