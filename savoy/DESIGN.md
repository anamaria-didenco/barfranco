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
- One colour field per poster: `.red` (Bright Red field, Almond ink), `.almond` (Almond field, Deep Red ink), `.deep` (Deep Red field, Almond ink). Never two of the same colour adjacent; the page opens on Bright Red.
- One photograph per poster, cut hard at the frame (`object-fit:cover`), never captioned, never with text on it. `.flip` puts the photograph on the left.
- The word (`h2.word`) is Marsha at `clamp(36px,4.6vw,64px)`, set to the top-left of the text column; its English line (`small`) is Affairs italic beneath. One short paragraph and one underlined ask (`.ask`) sit at the foot of the column.
- A vertical number in the margin (`.num`: `01 · Manifesto`) counts the posters; it hides on phones.
- A poster without a photograph is a typographic grid (`.rules`): facts in ruled cells, label in small tracked Marsha, value in Affairs.
- The last poster carries the two asks (`.asks`): the primary filled in Almond on Bright Red, the proof line beneath, then the footer.
- The masthead lies on the poster beneath it and takes its field and ink (`--mb`, `--mi`, set by `savoy.js`).

## Motion
- Title sequence: each poster's word, script and foot slide in once from the side the photograph is not on (0.6s), when the poster is a sixth on screen. Off under reduced motion.
- The lift and the curtain are unchanged.

## Phones
- Posters are natural height, photograph first (4:3), then the word, the line, the paragraph and the ask, all reading left. The title poster's photograph is at least 56svh tall.
- No scroll snap on phones. The dock carries Book a table · Plan an event.

## Voice
Warm, direct, witty. "Come say ciao," not "Contact us." Italian word, English line. Lines that stay: Not a bar. A world. · Come as you are. Leave slower than you arrived. · Ti aspettiamo.
