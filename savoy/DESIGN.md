# Bar Franco · Savoy site · design language

**Theme statement:** mischievous, confident, Milanese poster.

**The idea in one sentence:** the site is a sequence of posters in the Campari and Munari tradition: one colour field, one hard-cropped photograph, one word set to an edge, and the English line beneath it like a dish and its description.

**Dials:** Creativity bold · Density airy · Variance playful · Motion balanced.

## Fixed by the owner
- Palette: Deep Red `#6C0600`, Almond `#FAD7C3`, Bright Red `#AF0F00`; Spritz `#F00000` for focus rings only. Nothing else, no gradients, no shadows, radius 0.
- Type: VTC Marsha Bold (display, always capitals, never below 24px as a heading) and Affairs Regular / Italic (body, never capitals). Words stay at heading size: no oversized words or numbers.
- The phone dock is the store on phones; the masthead's Book hides where a dock is present.
- The index menu (page names with the room behind) and the curtain page turn with the dog.
- One film grade and grain on every photograph.
- SEO heads, JSON-LD and the Ads tracking script, verbatim per page.

## The poster (`.po`)
- Each screen is one poster: `min-height:100svh`, a two-column grid on desktop (text column and photograph), snapping into place as you scroll.
- One colour field per poster: `.red` (Bright Red field, Almond ink), `.almond` (Almond field, Deep Red ink), `.deep` (Deep Red field, Almond ink). Two colours only (the owner's call, December 2026: the colour rotation read as busy), and both from the Semibold Studio palette (BarFranco_VisualIdentity.pdf p.12): the Almond ground `#FAD7C3` and the Deep Red ink `#6C0600`. There is no cream or paper anywhere on Savoy (`--cream`, `--ivory` and `--white` all resolve to Almond). Every poster is Almond with Deep Red ink, Cena alone is Deep Red (the night), the filled button and the dock are Deep Red, and Bright Red is not used on Home. Posters on the same ground are separated by a hairline, the edge of the sheet. The Deep Red script hangs out of the title's photograph onto the field.
- **Each poster is composed as an artwork, never the same module twice.** Four compositions, one grammar: `.title` (the photograph across the whole width, cut as a film still; the script hangs down out of it onto the field, the one place type meets a photograph), `.po-card` (a photograph printed small inside a double rule, the field around it), `.po-still` (the photograph takes most of the frame, the word keeps a narrow column), `.po-strip` (a narrow vertical cut of the photograph, the word takes the field). `.flip` puts the photograph on the left.
- **The colophon.** Every poster ends on the dog and his glass (`illustrations/dog-glass.svg`, `.colo`) and the one line a printed poster carries at its foot: Bar Franco · 166 Cashel Street · from 4pm. It opens and closes the page (the title and the closing poster); the middle posters stay bare.
- Home's hero is the table from above with the Negroni, the spritz and the Bar Franco menu (`aperitivo-table-menus.jpg`): no other brand's glass opens the page.
- One photograph per poster, cut hard at the frame (`object-fit:cover`), never captioned, never with text on it. `.flip` puts the photograph on the left.
- The word (`h2.word`) is Marsha at `clamp(36px,4.6vw,64px)`, set to the top-left of the text column; its English line (`small`) is Affairs italic beneath. One short paragraph and one underlined ask (`.ask`) sit at the foot of the column.
- A vertical number in the margin (`.num`: `01 · Manifesto`) counts the posters; it hides on phones.
- A poster without a photograph is a typographic grid (`.rules`): facts in ruled cells, label in small tracked Marsha, value in Affairs.
- The last poster carries the two asks (`.asks`): the primary filled in Almond on Bright Red, the proof line beneath, then the footer.
- The masthead lies on the poster beneath it and takes its field and ink (`--mb`, `--mi`, set by `savoy.js`).

## Motion
- Title sequence: each poster's photograph is slid across the field once, a clip-path wipe from the field's edge (0.8 s), like a card across a tray, when the poster is an eighth on screen; the title's photograph drops in from above. The words never move. Off under reduced motion.
- The lift and the curtain are unchanged.

## Phones
- Posters are natural height, photograph first (4:3), then the word, the line, the paragraph and the ask, all reading left. The title poster's photograph is at least 56svh tall.
- No scroll snap on phones. The dock carries Book a table · Plan an event.

## Voice
Warm, direct, witty. "Come say ciao," not "Contact us." Italian word, English line. Lines that stay: Not a bar. A world. · Come as you are. Leave slower than you arrived. · Ti aspettiamo.
