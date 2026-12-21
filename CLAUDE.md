# Bar Franco — Website (CLAUDE.md)

This file tells Claude Code how this site is built and how to edit it. Read it before making changes.

## One stylesheet
- **Every page loads `static/franco.css` + `static/franco.js` + `static/chrome.js`** and nothing else
  (the Events Pack adds `static/events-pack.js`, Functions adds `static/functions.js`). No `<style>` blocks, no `style=""` (except `object-position`
  on an `<img>`). The design brief behind it is `DESIGN-FIXES.md`.
- **Google Ads lives in one file: `static/vf-tracking.js`**, loaded in every page's `<head>` as
  `<script src="/static/vf-tracking.js"></script>` (keep that line on every page, new ones too). It loads the tag
  (AW-18456342571), fires the phone, email and VenueFlow enquiry conversions (once per enquiry, enquiry ID as
  `transaction_id`, enhanced-conversion email and phone), keeps gclid / gbraid / wbraid in a 90-day first-party
  cookie and adds them to the VenueFlow iframe. Never paste the Google tag or a conversion listener inline again;
  change labels in that file. `partial` fires on VenueFlow's `vf-partial-captured`; `bookClick` (Book a table, NowBookIt) is in LABELS but deliberately fires nothing: the owner does not want Book a table clicks counted as conversions.
- **Tokens** (top of franco.css): Deep Red `--deep #6C0600` (ink), Almond `--almond #FAD7C3`, Bright Red
  `--bright #AF0F00` (heads), Spritz `--spritz #F00000` (**focus rings only, never text**),
  `--hairline rgba(108,6,0,.15)`. These four are the brand's approved palette (BarFranco_VisualIdentity.pdf, p.12) and the only
  colours on the site; hairlines are tints of them. **There is no Paper**: every page sits on Almond. No black, white, greys,
  gradients or shadows. Never write a raw hex outside the tokens.
- **Chapters**: every section is one of `ch-menu` (Almond, the page ground), `ch-aframe` (Almond, set apart by the Deep Red masthead rule above and below), `ch-night` (Deep Red),
  `ch-poster` (Bright Red), which sets its ground and inks. Pages open on `ch-menu`; at most two `ch-aframe`/`ch-night`/`ch-poster` chapters
  plus the Night footer; never two of one colour adjacent; the band before the footer is never Night; one poster at most.
- **Type**: Marsha `.m1`–`.m4` only (never below 24px, always capitals); Affairs `.a1`–`.a4`, `.fine`.
  One `<h1>` per page; heading levels descend without skips.
- **Grammar**: `.wrap .grid` + column classes; photographs `.ph r-169|r-32|r-45` (no captions, no thumbnails);
  `.frame` (double rule) for printed objects; `.ml` menu lines (`.v.r` for prices/capacities); `.line` primary
  asks (`<span>words</span><i class="lead"></i><em class="v">fact</em>` — the leader runs to a short fact where a price
  would be: Book a table … 4pm till late · Plan an event … up to 240 · Read the full menus … food & drinks ·
  Christmas parties … December; the dock and Send are the words alone. **No arrows anywhere**), `.ask` secondary; `.btn` the square ask (`.fill` for the primary of a pair); `.card` (one photograph `.ph`, a `.card-row` with the `h2.m4` name and the `.card-num` fact where a price would be, one `.card-sub` line, one `.btn`), laid out by `.cards`; `.qa` questions; `.tabs` (franco.js wires `role=tab` buttons to their panels).
- **The Table** (the design the whole site is built on; brief in `DESIGN-PHILOSOPHY.md` of the handoff): one object per
  section, say it once, photographs do emotion and type does facts. Its pieces: `.word` (a Marsha statement with an
  Affairs-italic `<em>` turn; `.h1` for the page title, `.rules` on Almond, `.night` on Night, `.close` for the last
  word, `.deep` for Deep Red ink), `.quiet` (a centred statement with its `.lines`), `.two` (two photographs side by
  side, Downstairs then upstairs), `.hosts` (the hosts' line), `.runhead` (the one-line running head under the masthead
  on pages that have no cover). Every page ends on two asks: dining pages Book a table · Plan an event, event pages Call ·
  Check your date. Menus: food is `.dish`, drinks are `.ml` with a spaced en dash. Lines that stay: (upstairs) ·
  We host. You stay. · Not a bar. A world. · Some places want to be seen. Bar Franco wants to be felt. · Come as you
  are. Leave slower than you arrived. · Ti aspettiamo. Never: "Franco means frank", any country name, "the table is my
  grandmother's". The story facts live in `/our-story/` and nowhere else is allowed to contradict them.
- **Structure like Milan, behave like Italy.** The grammar above is the discipline; each page may add one deliberate act of
  misbehaviour, never more. The page follows the building: in every Level 1 / Level 2 pair (`.two`) downstairs sits
  lower than upstairs, and in the three-chapter strips (`.fn-three`, `.x-three`, `.ev-three`) 02 Upstairs sits highest.
  **Text never overlaps a photograph**, with one exception the owner chose: Home's hero (the editorial layout below). **No oversized words or numbers**
  (no giant 240, STAY or 17:00 spread across a page): the owner rejected them; facts stay at heading size or smaller.
  No checkerboards, Vespas, postcards or trattoria red-and-white.
- **Art direction, three standing rules.** Cinema: on desktop full-bleed photographs (`.ph.full.r-169`) are cut 2.39:1,
  film stills not banners (a map keeps its height). No watermark: photographs never carry the Franco script (`.mark` is retired);
  the Bar Franco script (`static/logos/bar-franco-script-incline/`) heads Home's hero above the running line. One grade: every photograph carries the same warm matte grade (`.ph>img` filter), so the library reads as one shoot.
- **Every page opens on a hero photograph** (`<div class="ph opener" data-unmask>` first in `<main>`, before the running
  head): full width, cut wide on desktop (`clamp(340px, 100svh - 300px, 760px)` tall), 4:5 on phones, no text on it.
  Home's hero is the table from above under the Bar Franco script. The hero counts toward one photograph, one page.
- **Editorial hero on every page (except Functions and Christmas, left as they were):** each page opens on `.pg-hero`, the
  hero photograph with the running line (`.pg-hero-k`) and the page title (`h1.pg-h1`) set on it; the masthead lies
  transparent over it in Almond (no rule, no dachshund). Chapter labels carry their number in `.ch-n`, which hangs in the
  left margin on wide screens. **On phones every page follows Home's phone layout** (the last block of franco.css): the chapter
  number and its rule sit in a narrow left margin, text is indented from it and reads left (no centred sections), photographs
  break out to alternate edges (odd chapters bleed right, even chapters bleed left; `.two` and the three-chapter strips
  alternate photo by photo), and frames and cards keep the full measure.
- **Less text (owner's call):** no "Good to know" / question sections on any page except Functions, Christmas and the
  Events pack, and so no FAQPage schema on those pages; event pages keep one quote and no "Set up your way" list.
  On phones the type is calm: two display sizes, one reading size (18px), one small italic (15px); menu lines drop
  their dotted leader so the fact sits right on the first line. Paragraphs are one short sentence. On a page that is not Menus, never print half a menu: the dining and event pages show a framed menu cover (the
  letterspaced name, which menu, one line, one `.btn.fill`) that opens the full typed menu on `/menus/#sheet-…`. On phones the
  dock carries the page's ask from the first screen (chrome.js `calm`), so the cover's and closing section's copies of it hide.
  Say it once and short: one lead sentence under the hero, no paragraph repeating a card or a heading, no line under
  a closing word or a poster title that the ask already says; chapter numbers run 01, 02, 03 with no gaps.
- Between pages the masthead holds still while the page turns (CSS view transitions; the inline `fx` script in each `<head>` carries their handler).
- **Motion** only via `data-set` (page title), `data-unmask` (a chapter's lead photo), `data-settle` (framed objects).
  franco.js shows whatever is on the first screen at once (`data-now`) and moves the rest once as it is seen; at 2.5 s
  everything is on regardless, and reduced-motion gets no movement at all.
  One scroll-driven movement lives in CSS only (where the browser supports `animation-timeline`, never under reduced
  motion): full-bleed photographs (`.ph.full`) drift a few percent inside their frames.
- Page-specific CSS lives at the end of franco.css, one `/* ==== page ==== */` block each, every selector
  prefixed by the page's `<main class="pg-…">`.

## One design language (Nov 2026)
Home is the reference (`index.html`, `html.ed`, `static/home-ed.css` + `home-ed.js`). Every other page loads `static/site-ed.css`
(after its other stylesheets) and `static/site-ed.js` (after `editorial.js`), which carry Home's rules everywhere:
one ground (Paper since November; see below), Home's outer margins (`--gx`, `.wrap` up to 1440px), Marsha set tight
(`.d1`/`.d2` line-height .92), no gradients over photographs (the masthead sits on a Deep Red strip above an opening photograph;
a flat Deep Red veil only where words sit on a picture), one button rule (filled box for the main ask, an italic line that draws
its underline for the second; dock, sticky bars and masthead keep boxes), and Home's motion (section headings rise line by line
from a mask, labels and ledes follow quietly, `.rv` photographs open through a mask while settling from 1.08; once each; nothing
on the first screen or the events covers; none under reduced motion). New pages: add both lines.

## Owner's November 2026 changes
- **Paper is the ground again** (owner reversed "there is no Paper"): every light section on every page sits on Paper `--pp #F1EEE6`;
  the events cream maps to it; Almond stays the ink on Deep Red and the hero cards. Home: end of `home-ed.css`; other pages: `site-ed.css`.
- **One hero photograph per page:** where a hero carried two photographs (Aperitivo, Pasta fresca, Negroni bar, Before the stadium,
  Weddings, Events pack), `site-ed.css` keeps one at full width on every screen (the one the phone showed, `.ph-m`, else the first).
- **Film:** every photograph carries a light Kodak Portra 400 feel: `editorial.js` adds `<i class="film">` after each `/images/` photo that
  fills its frame; `editorial.css` gives it a warm Almond soft-light wash and fine grain (`static/film-grain.png`, overlay). The photo
  files are untouched. To remove it, delete the Film blocks at the end of both files.
- **No tint over photographs** (owner): the film layer is the only treatment. Where small words would sit on a bright picture
  they go on a solid Deep Red card instead (Restaurant hero); the masthead sits on its Deep Red strip above opening photographs.
- **HARD RULE: every sentence starts on a new line.** A line must never begin halfway through a sentence ("Stay for /
  dinner upstairs" is not allowed). `editorial.js` turns each sentence end in body paragraphs into a line break on every page;
  write copy as short sentences so each one fits its line, and never join two sentences on one line.
- **Phone masthead (a letterhead, owner Nov 2026):** the script is centred, the two thin menu lines sit on the far left, and under the
  script runs one quiet italic line, "Book a table · Plan an event" (no underline, no box; `.mast-ph`, built by `editorial.js`). The
  strip is 112px on phones (`--nv`). The slim bar on the way up keeps one row: menu lines, the script centred, one ask on the right
  (Book a table; Plan an event on the events pages). With the menu open the line hides (the menu has its own Book a table).
  Home's first screen has no script in the bar (it is in the photograph), so the line sits level with the menu lines.
  Styles: the last block of `editorial.css`. The boxed Book a table is desktop only.
- **Booking on phones:** every Book a table (masthead, heroes, Home's panel, `#book`) opens NowBookIt's own page full screen,
  and the widget boxes on Book a table and Restaurant become one full-width "Choose a date and time" button (`.bk-go`). A widget
  inside the page scrolled separately from it, which made booking on a phone hard. Desktop keeps the widget. Both in `editorial.js`/`.css`.
- **Functions, calmer (Nov 2026):** five numbered chapters in order (01 The spaces with the room finder, 02 The night, 03 Food & drink,
  04 Good to know, 05 Enquire), the guest quote after the night; a small index of those chapters under the At a glance facts on desktop
  (`.fn-idx`); the floors are told once (the second spaces section and the second photo pair are gone); one filled ask on the cover, the
  rest italic lines. Styles: the `.pg-fn` block at the end of `sd-events.css`. The dachshund walks slowly on every events page
  (`Dog.prototype.go` about 7ms a pixel, the cover walk about 170px a second, `sdTrot` 1.15s).
- **The menu bar (Nov 2026, owner):** the menu is the page's own colour, never a different one: at the top of a page it sits on a
  Paper strip above the opening photograph (the hero's top border; Deep Red after 9pm, when the page goes Deep Red) with the Deep Red
  script, and it belongs to the page, so it scrolls away with the photographs (`position:absolute` until `html.tb-bar`). Scrolling
  down shows nothing; scrolling up slides in one slim bar in the same Paper (Deep Red at night); back at the very top the bar hands
  over to the page's own masthead with a short fade (`tb-fade`). Home keeps its menu on the hero photograph. States in
  `editorial.js` (`set`, `tick`, `snap`, `fade`; `toneAt` reads the strip as light), styles in `editorial.css`, strip in `site-ed.css`.
- **No coloured box over a photograph, on any screen (owner, Nov 2026: phones first, then "everywhere").** The opening photograph
  stands alone and the page's words (label, title in Bright Red, one line, the ask) follow under it on the page's ground: no Deep Red
  card (Restaurant, Menus, Book a table, Vouchers, Contact) and no framed Almond card (Aperitivo, Negroni bar, Pasta fresca, Before the
  stadium, Weddings, Events pack). Phones: the photograph 4:5, the words in one column. Desktop: the photograph cut wide
  (`clamp(360px,64svh,720px)`), the title on the left and the line and the ask on the right. Home's hero keeps its title on the
  photograph (the owner's one exception) and its Plan an event is an italic line, not an outlined box. Never put a filled or
  framed text box on a photograph again. Styles: the last block of `site-ed.css`; Restaurant and Home at the end of `home-ed.css`.
- **After the boxes came off (Nov 2026):** the opening photographs are re-aimed for the wide desktop cut by file name (the last
  block of `site-ed.css`; Restaurant in `home-ed.css`), and the six heroes that now run full width ask for the full file
  (`sizes="100vw"`). Restaurant no longer shows the second daylight room photograph. Aperitivo no longer has "A table by the
  screen" (owner: there is nothing by the screen; do not use `bistro-table.jpg` or that line again). On phones Home's line
  under the script runs on two small spaced lines. Nothing scrolls sideways at 320px (chapter headings, Restaurant's title and
  the footer sign-off scale down under 350px).
- **The calm pass, every page (owner, Nov 2026: "less busy, more minimal, still curated").** Christmas, Corporate events and Private
  dining follow Functions: one filled ask on the cover and two italic lines, the page's index under the four facts (`.fn-idx`; the
  hover INDEX strip `#sdIdx` is gone), one quote a page (never the same quote in the facts strip and in a band), no framed "The night"
  card, no photo collage before the form, and on Corporate the second spaces section and the extra photo pairs are gone. The styles
  that were `.pg-fn` are now `html.sd` (end of `sd-events.css`). Card names are the links (Christmas keeps `data-track` on them).
  Elsewhere: a heading's `.w` word reads as the heading (it was clipped to "THE … BAR"); the line above the two floors (`.lv-head`)
  is hidden; Menus and Book a table have no button in the hero (the menu and the widget sit right under it); Home's Host at Franco
  has no quote; Pasta fresca has no Getting here chapter; Private dining's At a glance does not repeat the facts strip. On phones the
  four facts read as ruled lines on every page with the strip. Still open: about twenty photographs appear on more than one page
  (the events pages share most); that needs new photographs from the owner.
- **The two booking systems on phones (checked Nov 2026).** NowBookIt (tables): every Book a table on a phone opens NowBookIt's own
  page in the same tab (Back returns to the same place); the page preconnects to `bookings.nowbookit.com` on phones. VenueFlow
  (event enquiries): the iframe `src` carries `bg=F1EEE6&radius=0&shadow=off` (VenueFlow's own embed options; keep them) so the form
  is a square Paper panel; `editorial.js` listens to the form on every page: `vf-embed-height` sets `--vfh` so the frame is exactly
  as tall as the form (never a fixed height: Weddings had 880px, half of it blank), and `vf-step-changed` / `vf-enquiry-submitted`
  bring the form's top back into view after Next and after Send. On phones the form takes the full column width with no frame round
  it. Never press Next or Send on the live form when testing: a name and an email create a real lead. NowBookIt refuses the
  automated desktop test browser ("couldn't load the venue"), so the desktop widget can only be checked by a person.
- **The Robbie Williams promotion is over (owner, 26 Nov 2026: "remove the Robbie Williams").** The line under the enquiry form on
  Functions and Christmas is gone, `/robbie/` is a forward to `/functions/` (noindex) and it is out of `sitemap.xml`. Do not bring
  the promotion or its wording back.
- **Event prices exclude GST, and every place that shows one says so (owner, 29 Nov 2026).** The wording is "All prices exclude GST"
  (or "plus GST" / "+ GST" inside a line). It sits on the EVENTI card on Functions and Corporate events (`.card-gst`), under
  Christmas's three menu cards, on Christmas's menu card, deposit ("from $500 + GST") and its two answers that quote a price (visible
  text and FAQPage schema alike), on the menu covers on Weddings and Private dining, in Private dining's page description, on every
  event sheet on Menus, on the Events pack page and in both PDFs. When you add an event price anywhere, add the GST wording with it.
  The everyday food and drinks menus are consumer prices and carry no GST note.
- **Walk-ins are "always welcome" (owner, Dec 2026), never "at the bar":** the Walk-ins line on Restaurant, Book a table and Pasta
  fresca reads "always welcome", and Home's A table tonight says "Walk-ins always welcome."
- **December 2026 design fixes (owner: "fix everything").** Our story is set to be read on desktop: the reading column starts about a
  quarter of the way in, at a larger size, with less air between its short sections (`.pg-story` block at the end of `editorial.css`).
  On phones the food sheet on Menus is at reading size like the drinks sheet (15px, the frame, title and centred courses kept); this
  replaces the earlier "printed page scaled to the screen" call. Negroni bar has one section for the recipe and the drinks menu (the
  second framed card is gone) and its room chapter is 02. Christmas shows prices once, on the menu card (the three top cards carry
  the name and one line). **The evening version no longer switches itself on after 9pm** (`isNight()` in `editorial.js`; it made the
  dining pages Deep Red while Home, Restaurant and the events pages stayed Paper); `?lights=night` still previews it.
- **The curated pass (owner, Dec 2026: "more premium and high-end, curated and designed").** Home's chapter mark runs through every
  page: a numbered label is written `<p class="eb ch"><span class="ch-n">01</span><span class="ch-d"> · </span>label</p>` and the number
  stands upright over a short hairline (full width on phones). From 1240px a two-part chapter (`.sec > .wrap.g2`, not the events
  pages) sits on Home's twelve columns: the mark in the margin, the words from column 3, the card, list or photograph from column 9;
  a chapter with no number carries its label in the margin instead. The words under an opening photograph use the same columns
  (title 1 to 8, line and ask from 9). Bookends: the closing section (`.sec.cta`) sets its last word on the left and its ask on
  the right. On phones a chapter that opens on a photograph shows its mark first. A closing word wholly in italic takes
  `class="d1 d1-it"`. All in the last block of `site-ed.css`; write new chapters with the same markup.
- **Groups of eight or more dine on Trust Franco (owner, Dec 2026).** The line beside the booking widget on Book a table and
  Restaurant reads "Eight or more … dine on Trust Franco" (linked to `/menus/#sheet-food`); it replaced "Ten or more: the functions
  team tailors the night". Home's booking panel (`hm-experience.js`) says the same. The text inside the NowBookIt widget itself is
  set in NowBookIt's own settings, not in this repo.
- **Housekeeping pass (owner, 17 Dec 2026: "fix everything").**
  - **Dated things take themselves down.** An element with `data-until="2026-12-24"` leaves the page from that day on
    (`editorial.js`, New Zealand summer time). In use: the Christmas link in every main menu and Functions' Christmas band
    (24 December), Corporate's "Christmas at Franco" label, and the holiday closure lines (6 January). The footer year updates itself.
    Next season, put the Christmas link back in the menus with a new date.
  - **Holiday hours for diners (corrected 21 Dec 2026 from the owner's own emails to The Crossing and to her team):** closed 24 and
    25 December, open Boxing Day and Sunday 27 December, closed from 28 December, back Tuesday 5 January. Two lines say so beside
    the booking widget on Book a table and Restaurant and in Contact's list ("Christmas … closed 24 and 25 December", gone on the
    26th; "New Year … closed from 28 December, back 5 January", gone on 5 January), one sentence on Home's A table tonight, and two
    closed ranges in `specialOpeningHoursSpecification` on Home and Contact. The first version said "closed 24 December to
    5 January", which is the events rule, not the diners' hours: never assume the two are the same. The events pages keep
    "Closed 24 December to 5 January" for functions.
  - **No year on the Events pack or the Weddings menu cover** (the page title, the `h1` and the labels); the PDFs keep their file names.
  - **A reviews line** ("Reviews … read them on Google") sits beside the booking widget on Book a table and Restaurant. No star
    figure is printed anywhere: never invent one.
  - **Before the stadium's group chapter** reads "Eight or more? Dine on Trust Franco. The events team sets you up."
  - **Events pages, one photo set fewer:** the two-photo band under the facts (`.sd-band2`) is gone from Functions, Corporate events,
    Christmas and Private dining; the page goes from the facts straight to chapter 01. The second hero photograph the stylesheet was
    hiding is out of the markup on Aperitivo, Negroni bar, Pasta fresca, Before the stadium, Weddings and the Events pack.
  - **Repeated photographs: 26 shots down to 10.** Corporate events, Christmas and Private dining took photographs no other page
    shows (the `events-2026/` set, `hero-table`, `bar-room-day`, `red-plaster-booth`, `curtains-through` and the photographs freed
    from the bands). Still repeating: the Events pack shares six with Home, Christmas and Corporate; Home's gallery shares the
    parmigiana with Menus; `open-kitchen` (Restaurant, Private dining); `level2-dining-room` (Home, Christmas). Those need new
    photographs. Not used on purpose: `level2-restaurant` (too dark) and every unused file that shows the old artichoke lamps.
- **Opening photographs, sharper on wide screens (Dec 2026).** The opening photographs are upright files about 934px wide, so a wide
  screen showed one band of each, enlarged and soft. From 1100px each opening photograph (Home, Restaurant, Menus, Book a table,
  Aperitivo, Negroni bar, Pasta fresca, Before the stadium, Weddings, Events pack, Contact) is served a ready-made copy of that band
  from `images/wide/` (2000px, enlarged with a sharper filter and a light unsharp mask) through
  `<picture><source media="(min-width:1100px)" …><img class="wide-ok" …></picture>`; phones and tablets keep the upright file.
  `tools/wide-hero.py` makes the copy (file, then the band's centre as a fraction down the picture). **When you change an opening
  photograph, make its wide copy again or take the `<source>` out.** `<picture>` is `display:contents`; `editorial.js` puts the film
  layer after it. Vouchers' photograph is already 1800px wide and has no copy. This is crisper, not new detail: real sharpness
  still needs wide originals from the owner.
- **Events covers read from the left on wide screens (Dec 2026).** On Functions, Corporate events, Christmas and Private dining, from
  1100px the banner word keeps the full width and under it the line and the lede sit on the left, the notes and the three asks
  (wrapped in `.sd-acts`) on the right from column 9. Phones and tablets keep the centred cover. Last block of `sd-events.css`.
- **Weddings' opening photograph is `restaurant-set-for-event.jpg`** (the white-table room; it carried `.ph-m`, the one the page
  showed). The housekeeping pass removed it by mistake and showed `event-table-setting.jpg` for three days; that candlelit table is
  now Private dining's first night photograph. Before removing "the hidden" one of two hero photographs, check which has `.ph-m`.
- **Opening photographs from the October 2026 shoot (owner, 21 Dec 2026: "you do this … wide photos for the tops of the pages").**
  The owner's Google Drive holds two photographers' deliveries. "Bar Franco - Oct 2026 - Jacob FK" (35 wide daylight photographs,
  link-shared, fetched at 2400px from each file's share link) and "Bar Franco May26" (the warm film photographs most of the site
  uses; private, so they cannot be fetched from a session: ask the owner to share that folder by link to rebuild the remaining
  upright heroes from originals). Four pages now open on October photographs, toned warm and matte to sit with the rest (lift the
  blacks, warm the white balance, slightly less colour): Restaurant `room-pendants-day`, Menus `vongole-focaccia-overhead`,
  Pasta fresca `vongole-fork`, Book a table `table-set-spritz`. They are wide 2000px files with `-1400w/-800w/-480w` copies, so
  they need no `images/wide/` copy and no `<picture>`: the inline `object-position` aims the upright phone cut and the lines at
  the end of `site-ed.css` aim the wide desktop cut. Two more replace repeats: Private dining's kitchen (`kitchen-pass-day`) and
  Christmas's Restaurant photograph (`room-copper-lamps-day`). Repeated shots are now 7, every one of them shared with the Events
  pack. The old hero files stay in `images/` unused (`restaurant-room-hero`, `pici-cacio-e-pepe`, `fig1-the-pour`).
- **The Christmas page rolls itself into next season (Dec 2026).** From 24 December the "December Fridays" strip leaves
  (`data-until`), and every events calendar with `data-close` starts from January once this December's last day has passed, so
  Christmas shows next November and December. The page title and descriptions carry no year. Next season: put the strip back
  with the new Fridays in `<b id="sdAvailD" data-year="…">` and the Christmas link back in the menus.
- **Restaurant is on Home's system** (`html.ed.ed-rest`, `home-ed.css` + `home-ed.js` instead of `site-ed.*`): a full-screen room hero
  with the title on it (flat Deep Red veil), 01 The room, a daylight film still, 02 What we cook (a dish and the printed pasta card),
  03 The evening on Deep Red, 04 Getting here, 05 Book with the widget. Restaurant-only styles at the end of `home-ed.css`.

## URLs

- **One scheme: lowercase, folder-style, trailing slash.** `/`, `/menus/`, `/bookings/`, `/functions/`, `/contact/`,
  `/vouchers/`, `/christmas-functions/`, `/events-pack/`, `/weddings/` … Each page is `<folder>/index.html`.
- **Link with root paths** (`/menus/`, `/functions/#enquire`), never `Menus.html` or `../`, so a link reads the same
  at any depth. Every page carries `<link rel="canonical">` to its own address (not 404.html, which is noindex).
- **Hosting is GitHub Pages** (`CNAME` → www.barfranco.nz). It is case-sensitive and cannot send 301s, so:
  - the old addresses (`Menus.html`, `Bookings.html`, `Functions.html`, `Contact.html`, `Vouchers.html`, and the
    vanity folders `events/`, `reservations/`, `our-menus/` …) are stub pages: instant meta refresh + `location.replace`
    keeping `?query#hash`, canonical to the new address, `noindex, follow`;
  - `404.html` forwards any other casing or form (`/MENUS`, `/menus.html`, `/Functions`) to the canonical page;
  - `/menus` → `/menus/` is GitHub's own 301.
  Never point an internal link at a stub. Don't add `menus.html`-style lowercase files: a Mac checkout can't hold
  both `Menus.html` and `menus.html`.

## What this is
The **complete, production website for Bar Franco** — a modern Italian restaurant, cocktail bar
and private event venue in central Christchurch, NZ. It is a **static HTML site** (no build step,
no framework, no server). The files here ARE the site — what you edit is what deploys.

**Do not** convert this to React/Vue/Next/etc. unless explicitly asked. Edit the HTML/CSS directly.

## How to work on it
- Open any `.html` file and edit the markup directly. Build with franco.css classes before writing new CSS.
- **The chrome is repeated on every page** (there is no templating): the masthead `<header class="bf-mast">`
  (open page marked `aria-current="page"` with Franco the dachshund under it; on phones the nav hides and the
  Index button shows), the phone Index `#ora-index`, the Night footer (it opens on the sign-off "Ti aspettiamo, we're waiting for you."; **no live status,
  clock or date anywhere on the site**, the owner removed them; chrome.js fills `data-bf-year`) and the phone dock.
  Change them on every page. The footer (`.bf-foot.ft`) is curated: the sign-off set as a word, four quiet columns under one
  hairline (Find us · Say ciao · Franco · More, the open page underlined), then a base line (© · emblem · Instagram · Facebook);
  each fact once, no asks in it. Home and Contact use the lite footer (`.bf-lite`: no Find us / Say ciao, as they show them above).
  Functions and Christmas still carry the older footer until the owner says otherwise.
  Christmas has its own campaign masthead (`.mast-campaign`: Hold a date · Call; the Index button always shown).
  Pages without a cover photograph carry the `.runhead` line under the masthead instead.
  **Home is phone-first, the dock is the store:** on phones Home's dock (Book a table · Plan an event) shows from the first
  screen to the footer and never hides (chrome.js `always`); Home's inline copies of those two asks (`.g-hero-ask`, `.hm-dup`) hide on
  phones. Every phone screen passes the desire test (a photograph, a line or a colour moment, plus the dock); the first screen
  is script, photograph and Not a bar. A world. above the dock on phones from 375×667 up.
- franco.js also runs the FormSubmit contact form (`<form data-email data-subject>`, honeypot, Ads conversion)
  and the VenueFlow iframe height.
- To preview: a static server from the repo root (`python3 -m http.server`) — pages use root paths.
- Keep the writing voice warm, witty, never corporate (see Brand below).

## Pages
| File | Purpose |
|------|---------|
| `index.html` | Homepage, on the owner's editorial reference layout with the live site's copy: **no masthead band on Home** (`.bf-mast` hidden); the tray hero (`cocktail-tray.jpg`) with the Bar Franco script, the nav and a boxed Book a table on it (Index on phones), `h1` Modern Italian restaurant & Negroni bar over the photograph, the note Aperitivo sempre; Dine & host (intro sentence, Book a table · Plan an event); numbered chapters 01 Dine at Franco (three dishes, Read the full menus), 02 The Negroni Bar (Deep Red, photograph right), 03 Host at Franco (wide photograph), 04 Come say ciao (details). JSON-LD Restaurant (`#restaurant`) + WebSite |
| `our-story/` | Our story: the approved copy from the handoff (cover, the rules on Almond, the letter, Two levels on Night, Come as you are). The only place the story facts are told; the press bio lives here too |
| `bookings/` | Reservations, on the Table: cover with the NowBookIt widget, Pick a level, the Planning something bigger? Poster |
| `functions/` | Private events, on the Table: the nameplate cover, At a glance `#hook`, The night on Night, `#spaces`, `#food` (the EVENTI card), `#questions` (six), `#enquire` (the VenueFlow card with the coaster beside it: turns over, cycles `images/coaster/`, the one drop-shadow on the site), the seasonal Christmas Poster band `#christmas` (remove after December). JSON-LD EventVenue `#venue` (the one the event pages reference). Behaviour in `static/functions.js` |
| `menus/` | Food & drinks menu overview (the folder also holds the printed menu PDFs) |
| `vouchers/` | Gift vouchers |
| `contact/` | Location, hours, contact details |
| `christmas-functions/` | Christmas landing page, on the Table: campaign masthead `.mast-nav.mast-campaign` (Hold a date · Call; phones show Hold a date only), the CHRISTMAS sign cover, `#menu` on Almond, `#night` on Night, `#rooms`, `#details`, `#enquire`, Call / Enquire phone dock. Keep the `vf-tracking.js` line and the `bf_*` dataLayer pushes verbatim |
| `aperitivo/`, `negroni-bar/`, `fresh-pasta/`, `pre-stadium-dining/`, `corporate-events/`, `weddings/`, `private-dining/` | SEO landing pages on the Table (the four dining pages share `.pg-dine`: cover, the sign, the recipe card, nights, and Before the stadium keeps its Te Kaha fixtures lines by hand; weddings, corporate and private dining & birthdays share the `.ev-*` template) |
| `404.html` | Not-found page (absolute `/` paths) |
| `photos/` | An unlisted page, a link to send to people who ask for photos of the bar: an interactive gallery (slideshow that dissolves, thumbnails, click-to-zoom, full screen, an All photographs view; `#photo-3` opens a photo, `#all` the set). Built on the Robbie page's pattern (own `<style>` and inline script). `noindex, nofollow`; not in the menu, the footer or `sitemap.xml`. Photographs in `images/gallery/` (1800px, thumbnails in `thumbs/`); to add one, add the file, a thumbnail and a figure in each of the two views. Delete the page and the folder to remove it |
| `events-pack/` | Events Pack 2026 — a masthead cover, then eight chapters that open underneath their title (tap or click to open; Welcome open on load; one open at a time; `#ch-food` etc. deep-link). Behaviour in `static/events-pack.js`; photos in `images/pack-2026/`. Uses the shared masthead, footer and dock like every page. The old `Bar Franco Events Pack.html` redirects here |
| `Brand Guide.html` | Internal one-page brand guide (not linked in site nav) |

`index.html` is the home page (named `index.html` so hosts serve it automatically). Internal links
point to `/`.

## Folder structure
- `index.html` + `<folder>/index.html` — the site pages
- `static/franco.css`, `static/franco.js`, `static/chrome.js` — the one stylesheet and the shared behaviour
- `static/events-pack.js` — the Events Pack chapters; `static/menu-data.js` — older menu data, not loaded by the pages
- `static/fonts/`, `static/logos/`, `static/illustrations/` — the brand kit the pages use
- `menus/BarFranco-*-Menu.pdf` and `menus/BarFranco-Event-Menus-2026.pdf` — the printed menus as PDFs (linked from the menus page; the Event menus are also its third tab, `/menus/#sheet-events`)
- `downloads/Bar-Franco-Events-Pack-2026.pdf` — the printable events pack ("View / Download the PDF pack").
  To update it, replace the file under the same name.
- `brand/` — fonts (.otf) + brand marks (wordmark, dachshund, Negroni glass)
- `brand-assets/` — organized brand kit (marks + fonts + README) for designers/printers
- `images/` — all website photography, optimized for web (~150–280KB each)
- `sitemap.xml`, `robots.txt` — SEO files
- `favicon.svg`, `favicon.png`, `apple-touch-icon.png`, `og-image.jpg` — icons + social share image

## Photos
All photos are **baked in** as `<img src="/images/….jpg" width height alt>` inside a `.ph` figure (ratios 16:9, 3:2 or 4:5). To change a photo:
1. Add the new image to `images/` (resize to ~1400px long edge, JPEG quality ~0.82 — keep files small).
2. Update the `src=""` on the relevant `<img>` and write a descriptive `alt=""` (good for SEO).
3. Phones get smaller copies: each photo has `-480w.jpg` and `-800w.jpg` siblings and its `<img>` carries `srcset` + `sizes`
   (worked out from how wide the photo shows on a phone, a tablet and a desktop, crops included). When you add or swap a photo,
   make the two copies (same name plus `-480w` / `-800w`, JPEG quality 80) and give the `<img>` the same `srcset`/`sizes` pattern,
   or leave both off and it simply loads the full file.

**Banned photographs (owner's call, never use again):** the bartender in the striped shirt at the back bar
(was `bar-bartender.jpg`), the chef with the steel bowl in the open kitchen (was `chef-open-kitchen.jpg`), and
any photo showing the old yellow artichoke pendant lamps; the site shows the new pendants only.

**Curated: one photograph, one page.** No photograph appears on two pages (the coaster set aside). Each page's
pictures are chosen as a set for its subject; before using a photo, check it isn't already on another page:
`grep -l 'images/<name>.jpg' index.html */index.html`. **Careful: many files are the same shot under another name**
(e.g. `hero-table` = `aperitivo-table-cheers` = `aperitivo-table-menus`; `dining-pasta` = `pasta-marble-table`;
`server-tray` = `level-negroni-graded`; `bar-dancing` = `party-dancing-bar`), so compare the pictures, not the names. The library
is close to used up: ask the owner for new photographs rather than repeating one. Header photographs never repeat across pages.

**Functions, Christmas, Private dining and Corporate events are on the owner's events design (from her Claude Design handoff, `Bar_Franco_xmas.zip`).** They
load `static/sd-events.css` after `editorial.css` and `static/sd-events.js` (`defer`, before `editorial.js`). The `<html>` class is the
switch: Christmas `sd`, Functions and Private dining `sd sd-lift` (letters rise instead of hanging on a thread). Both open on the cream cover
(`#sdCover[data-hero]`: a three-photo strip, the banner word in VTC Marsha with the dachshund, a subtitle, a facts line, the three
buttons, one quote), then a two-photo band, the hover index, the page's sections, the "Pick your night" calendar and the VenueFlow
form in the Eventi frame. **Keep on every edit:** the live `<title>` (the handoff's "Samuel Day ·" prefix was removed), the
`<script src="/static/vf-tracking.js">` line in `<head>` (it carries the Google Ads tag; the handoff once dropped the tag),
and Christmas's `bf_*` dataLayer pushes and `data-track` attributes. **Calendar and form:** `#sdHold` can carry `data-months="10,11"` (Christmas shows only November and December and opens on December via `data-mo="11"`). The picked date is appended to the VenueFlow iframe `src` as `prefillDate` (plus `prefillGuests` / `prefillFormat` where the room finder exists). Lunch is stated on all three pages (cover facts, lede, FAQ). **Owner's October 2026 rules for the events pages:** one capacity everywhere, Seated 165 · Standing 240 (no per-floor seat numbers; the room finder reads `data-seat`/`data-stand` on `#sdRow` and just says whether the group fits); prices always with a $ sign: Canapés from $9pp · Grazing $40pp · Shared Franco $80pp · Tutto Franco $110pp; **minimum spend on application**, never a figure, and always no venue hire fee (owner's call, October 2026: the site, the calendars and both PDFs); open until 23 December, closed 24 December to 5 January (website, calendars and the PDF pack); Christmas always opens its calendar on December; "Private lunch functions available on request." (`.sd-note`) under the cover facts on Functions and Christmas; Christmas copy says "Christmas lunches and dinners"; the December availability strip under the Christmas cover (`#sdAvail`, edit the dates in `<b id="sdAvailD">`, past Fridays drop off by themselves); the proof block (`.sd-rev`: Google reviews link and three quotes) sits directly above the enquiry form on both pages. **At a glance strip (`.fx`, owner's idea 06, styles at the end of `editorial.css`):** straight under the hero on Functions, Christmas, Corporate events, Private dining and Weddings, one ruled strip of four facts (Guests 10 to 240 · Venue hire fee None · Private lunches On request · We reply Within one business day), then the page's one cover quote and the ask line (Check your date … up to 240; Christmas: Enquire now … 1–23 December, with `data-track`). The quote lives there now, not in the cover (`.sd-proof` is gone) or in Weddings' Why Franco. Corporate events is a copy of Functions (`sd sd-lift`, the room finder, levels, questions, calendar) with Corporate's own head (title, meta, Ads tracking, no FAQPage schema), its wording and the photos moved around. Private dining has no room finder (the script copes
without one); its calendar closes 24 December to 5 January (`data-close="24"`) and `data-guests="0"` keeps the guest count out of
its held-date message. Functions keeps the room finder (a guest slider that lights the floors that fit); its opening photo is
`images/negroni-night-dancing.jpg`. All three calendars close from 24 December (the venue is open until the 23rd). Our story keeps one
small portrait of Ana‑Maria beside the title (`.st-open`). **Every other page keeps the layout it has on the live site**: the owner
asked for no changes beyond Functions, Christmas, Private dining and Our story.

Two level photos (`images/level-negroni-graded.jpg`, `images/level-restaurant-graded.jpg`) were
**colour-graded** to match each other (warm, moody, matte blacks). If you swap them, try to keep a
consistent warm/low-key grade so the set stays cohesive. Originals like `server-tray.jpg` and
`dining-room.jpg` are kept in `images/` unmodified.

## Brand (keep edits on-brand)
- **Colours:** Deep Red `#6C0600` ink, Bright Red `#AF0F00` heads, Almond `#FAD7C3` the ground,
  Spritz `#F00000` the focus ring only. Nothing else. Each chapter fixes its inks — see "One stylesheet" above.
- **Type:** VTC Marsha Bold (display, always UPPERCASE) + Affairs Regular/Italic (body; never set in
  capitals, never fake-bold). Radius 0 and no shadows anywhere.
- **Marks:** wordmark (the name), the dachshund (playful accent), the Negroni glass (the ritual).
- **Voice:** warm, direct, a little witty. "Come say ciao," not "Contact us."
- **Leader dots (owner's rule):** dots between a name and its price or fact sit LOW on the baseline,
  like full stops, never in the middle of the line. One rule in `static/editorial.css` draws every leader.
  On phones (≤620px) there are no leader dots at all (owner's call); the fact still sits at the end of the line.
- **Menus page = the printed menus.** The Food and Drinks sheets on `/menus/` are typed exactly as the
  printed PDFs in `menus/`: food centred, one dish per line, a short run of dots, then the price; drinks
  left-aligned, `Name – italic description`, dots across to the price; Birra and Non-alc side by side.
  Normal case (never capitals) for dishes and drinks. When the PDFs change, retype the sheets to match.
- Full detail in `Brand Guide.html`.

## Key facts (keep accurate across pages if they change)
- Address: The Crossing, 166 Cashel Street, Christchurch Central 8011
- Hours (visible copy): bar from 4pm, kitchen from 5pm, daily, till late
- Hours (SEO schema in index/Bookings/Contact): opens 16:00, closes 22:00 — a safe default since
  real closing varies. Update the `openingHoursSpecification` blocks if this changes.
- Reservations email: ciao@barfranco.nz · phone 021 221 1307
- Events email: events@barfranco.nz · phone 021 221 1307 (the Contact page form goes to ciao@barfranco.nz)
- Instagram: @bar__franco · Facebook: barfranco.chch

## SEO — already set up, keep it intact
Each page has a unique `<title>`, meta description, Open Graph + Twitter card tags, canonical URL,
and JSON-LD structured data (Restaurant / EventVenue / WebSite on the homepage; FAQPage only on pages that show the Q&A, such as Functions). When editing:
- Keep one unique `<title>` and meta description per page.
- If you add a page, add it to `sitemap.xml`.
- Don't remove the JSON-LD `<script type="application/ld+json">` blocks — they power rich results.

## Deploying
Static host, drag-and-drop:
- **Netlify:** drag this folder onto app.netlify.com/drop. `index.html` is served automatically.
- **GitHub Pages:** push to a repo, Settings → Pages → enable. Add a custom domain (barfranco.nz)
  via the DNS records the host provides.
After deploying once, future edits just need a re-upload (or a `git push` if using GitHub Pages).

## Golden rules
1. Edit the HTML/CSS directly — this is the real site, not a mockup.
2. Stay on-brand (the franco.css tokens and chapters, VTC Marsha + Affairs, witty warm voice).
3. Keep photos optimized and small.
4. Don't break the SEO tags or JSON-LD.
5. Keep facts (hours, address, contacts) consistent across all pages.
