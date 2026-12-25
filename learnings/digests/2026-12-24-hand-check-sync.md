# 2026-12-24 hand-check sync

Zoe hand-checked rows in her review sheet of the registry and marked the finished ones green. She said she is still working on the rest. Only the green rows were synced: sheet rows 4 (com-0003 Monday Girl) and 7 (com-0006 WiSCA). Both are filed records. No website was opened; everything here comes from the sheet and the repo.

## What Zoe recorded

- **Monday Girl (row 4):** hand-checked "Dec 24, 2026", source "Manual, Zoe", verdict "Good to go". Status cell "unverified (2026-12-24)". She replaced the short cells with quotes from the site: who can join ("safe space for all women and marginalized genders", "Monday Girl is Trans inclusive."), career stage, focus, cities, format ("Digital and IRL gatherings"), cost, membership ("private members club"), offers and gaps.
- **WiSCA (row 7):** hand-checked "Dec 24, 2026". Status cell "unverified (2026-12-24)". Quotes on who can join, focus, cities, offers; format "Not stated on the pages checked"; cost "Not listed". Her notes say no terms link and no robots.txt (404), checked 2026-12-24. Her verdict cell describes how to join WiSCA and the other spinoff groups; no keep or remove verdict.

## What changed

- Both records: `last_verified` 2026-12-24, `last_verified_by: curator`; previous 2026-12-06 by assistant kept in a new dated hand-check section. Status stays `unverified`. Source row added for Zoe's hand check.
- Monday Girl: `who_can_join` women-only to women-and-gender-diverse, previous value kept. "Good to go" recorded in decisions.md as Zoe's decision that the record stays.
- WiSCA: no field values changed. Format stays hybrid, with her "not stated" noted.

## Questions for Zoe

1. Monday Girl: is `women-and-gender-diverse` the right value for who can join?
2. Monday Girl: should the "JOB BOARD" menu link she recorded be added as an offer?
3. Monday Girl: should Montreal, Ottawa and Halifax, which she listed as where members are from, be added to cities?
4. Monday Girl and WiSCA: which career stages should be filed from her career-stage notes?
5. WiSCA: events welcome "anyone who is there for this purpose". Should who can join change from women-only?
6. WiSCA: format is hybrid, but she recorded format as not stated. Keep hybrid?
7. Both: she kept status unverified. Should a hand check with no dated recent event stay unverified, or become active?

## Addendum: Zoe's answers to the follow-up questions (2026-12-24)

Zoe answered the questions above. Applied to the two records; no website of Monday Girl's was opened (its terms ban automated access).

- **Status:** both records moved from `unverified` to `active`, with `last_verified: 2026-12-24` and `last_verified_by: curator`. Zoe first suggested "active-manual" as a specific status, then said it is essentially "active" and asked for a better way to note her manual check. Filed as `active` plus `curator`. Recorded in decisions.md. No vocabulary value added.
- **Monday Girl:** `job-board` offer added ("the job board is an offer"). Montreal, Ottawa and Halifax added to `cities`; `CA-QC` and `CA-NS` added to `regions`. `career_stages: [early-career, mid-career, senior, executive, founder]` filed. Platinum membership described in `price_notes` from search-result snippets of Monday Girl's own Platinum pages: a vetted tier for founders, C-suite executives and senior operators, $2,999 CAD per year, beside Monday Girl Core for early to mid-stage women.
- **WiSCA:** `who_can_join: women-only` kept; a note quotes the Code of Conduct: "Our events are intended to inspire women to excel in technology careers, and anyone who is there for this purpose is welcome." `format` cleared (was `hybrid`). Past events checked on Luma: one hosted event, "Women in Software Computing: Summer Kick-Off Social", June 27, 2024, in person at High Park, Toronto (https://luma.com/ep2vq98k); Vancouver Luma profile shows no events. Format not set from this.
- `registry/registry.md`: WiSCA index line updated from unverified to active, previous value noted.

### Still open

1. Status: does Zoe want a separate `active-manual` value in the vocabulary? Not added.
2. WiSCA `format` is blank, but the schema marks `format` as required. Add an "unknown" value?
3. Monday Girl: should `founder` stay in `career_stages`?
4. Monday Girl: the schema describes `cities` as cities with chapters or regular in-person activity; Montreal, Ottawa and Halifax were listed by Zoe as where members are from.
5. WiSCA: the only dated public event found is June 27, 2024, outside the 6-month window; it is `active` on Zoe's hand check.

### Zoe's confirmations (2026-12-24, later the same day)

- Monday Girl: "Yes, founder should stay." `career_stages` unchanged.
- Monday Girl: Montreal, Ottawa and Halifax stay, "Keep them because there are events happening in those provinces."
- WiSCA: "Yes, my hand check is enough to call it active." Added to the hand-check rule in decisions.md. Still open: whether Zoe wants a separate `active-manual` value.
- WiSCA format: "yes file it as in person for wisca". `format: in-person`; history kept (hybrid, then cleared).
- Sheet note "Zoe has not yet decided on this record." removed from O4 at Zoe's request ("Yes remove that note"). Not present in the repo.

### Sheet row 8: Coralus (2026-12-24)

- com-0007 Coralus, verdict "Good". Q8 (hand-checked by and date) blank; dated 2026-12-24.
- Status `unverified` to `active`, `last_verified: 2026-12-24`, `last_verified_by: curator`. Previous values kept.
- Her row matches format, cost and membership. Left for Zoe: join link (B8) differs from `join_url`; who can join (D8) says the join page states no gender requirement; career stage (E8) not stated; focus (F8) "Industry-agnostic"; regions (G8) global, plus UK, New Zealand, Australia; offers (K8) adds Illuminate gatherings, retreats and gatherings, and pod conversations.

#### Zoe's answers on row 8 (2026-12-24, later the same day)

- B8: join link now https://coralus.world/join; previous activate link kept.
- D8, E8, F8: kept as filed, with her confirmations noted.
- G8: exact countries recorded. UK, New Zealand and Australia have no vocabulary codes, so `regions` stays [CA, US].
- K8: three offers added.

- Region codes: Zoe said "Add the codes". `AU`, `GB` and `NZ` added to schema/vocabulary.md. Coralus `regions` is now [CA, US, GB, NZ, AU]; previous [CA, US] kept.

### Sheet row 9: Lean In Toronto (2026-12-24)

- com-0008 Lean In Toronto, verdict "Good". Q9 blank; dated 2026-12-24. Her status cell already reads "active (2026-12-24)".
- Status `unverified` to `active`, `last_verified: 2026-12-24`, `last_verified_by: curator`. Previous values kept.
- Her row matches career stage (all stages, empty list), regions and cities, format and cost. Left for Zoe: join link (B9) lists both the network sign-up and Join a Circle; who can join (D9) "Women-focused, not women only"; focus (F9) women's leadership, industry-agnostic; offers (K9) adds a newsletter and Circle guides.

### Zoe's Lean In decision (2026-12-24)

- Lean In city networks and Circles are chapters "powered by" Lean In, filed as `org_type: chapter` under new parent [[com-0011-lean-in]].
- Lean In Toronto: `parent_id: com-0011`; join link kept as Join a Circle (B9).
- Candidate rows noted, not promoted: Lean In Calgary, LA Women in Tech (a Lean In Circle), NC TECH — Lean In Circles and Women in Tech, Triangle Women Entrepreneurs — A Lean In Circle.
- leanin.org terms ban automated access; parent record is minimal and unverified.

### Zoe's row 9 answers and the cross-industry sector (2026-12-24)

- `cross-industry` added to the vocabulary on Zoe's approval; applied to Monday Girl, Coralus, Lean In Toronto and Lean In.
- D9: Lean In Toronto `who_can_join` now `women-focused-open-to-all`.
- K9: newsletter and Circle guides added to the Lean In parent; Toronto lists only `networking-events`.
- Lean In parent filled from two leanin.org pages read once at Zoe's request; still `unverified`.
