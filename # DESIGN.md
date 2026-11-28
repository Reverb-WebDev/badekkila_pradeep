# DESIGN.md v2: Badekkila Pradeep, "The Voice Shelf"

## 1. Concept
The site is a **browsable catalogue**, not a brochure. Visitors dig through shelves of voices, roles, shows and classes the way a musician digs through gear. Each item is a **listing** with a play button, spec rows and a badge. Energy is warm, quick and a little cheeky, like a musician talking to another musician.

Priorities: (1) hear him within 5 seconds, (2) find the right voice by filter, (3) book in one click.
All v1 hard constraints still apply: plain HTML/CSS/vanilla JS, zero third-party requests, works without JS, no invented facts.

## 2. Information architecture
```
/                     Home (shelves)
/voices/              Voice catalogue + filters
/voices/<slug>/       One listing per voice demo (own URL, own schema)
/stage-screen/        Acting and film/TV listings
/on-air/              Hosting, anchoring, RJ, podcasts
/skill-up/            Workshops as class listings
/studio/              REVERB inc.
/journal/             Press, interviews, stories
/gallery/             Photos
/about/
/book/                Contact / booking (email + WhatsApp)
/404.html
```
Old URL → new URL map goes in `REDIRECTS.md` (301s). Same file structure rules as v1 (folder + index.html, one CSS, one small JS).

## 3. Content model (how everything is represented)
Every item is a **Listing**. One data shape, many shelves.

| Field | Notes |
|---|---|
| `title` | Short, human ("Metro Announcement, Kannada") |
| `type` | voice / role / show / class / press |
| `badge` | New · Most played · Demo · Broadcast-ready · Character · Classic |
| `specs` | 3 to 5 rows from: Language · Tone · Use · Length · Year · Client/Show |
| `blurb` | One line, max 120 chars |
| `media` | audio file, image, or external link |
| `credit` | "Heard in: …" only if supplied |

**Fabrication rule:** specs, clients, years, badges ("Most played") and stats must come from the owner. "Most played" is only shown if the owner confirms it or a real counter exists (no fake counters). Anything missing renders as `[PLACEHOLDER: …]` and goes into `TODO.md`.

**Optional dev-time generator:** content may live in `/content/*.json`, with one stdlib-only Python script (`tools/build.py`) writing static HTML pages. The generated HTML is committed. No runtime dependency, no framework. If the owner prefers zero scripts, hand-write the cards.

## 4. Listing card (the core component)
```
┌──────────────────────────┐
│ [cover / waveform art]   │  ← owner image, or inline SVG waveform fallback
│ ▶ play         [BADGE]   │
├──────────────────────────┤
│ Title                    │
│ Kannada · Warm · Ad      │  ← spec chips (max 3 on card)
│ One-line blurb           │
│ 0:42            Heard in…│
└──────────────────────────┘
```
- Square-ish corners (2px), 1px hairline border, no shadows. Hover: border turns ink, a chartreuse badge slides in, cover scales 1.02 (CSS only).
- Play button toggles a native `<audio>` (hidden, JS-controlled). With JS off, the card links to the listing page, which has a visible `<audio controls>`.
- One clip plays at a time. A slim **sticky mini-player** at the bottom shows the current clip: title, play/pause, a scrub bar, close (about 40 lines of JS, accessible, `aria-live` title).

## 5. Listing page (`/voices/<slug>/`)
Left: large cover and player. Right (stacked): title, badge, **spec table** (`<dl>`), blurb, "Book this voice" button (mailto with subject prefilled with the title), "More like this" shelf (3 to 6 cards, same language or use). Plain-text transcript below the fold. JSON-LD `AudioObject` + `BreadcrumbList`.

## 6. Home page (shelves)
1. **Top bar:** wordmark, nav (Voices, Stage & Screen, On Air, Skill-Up, Studio, Journal), "Book" button. Sticky, 56px.
2. **Hero strip:** giant name, Kannada name, one line of positioning, and a **Find a voice** bar: chips for Language, Use and Tone (progressive enhancement; without JS the chips are links to pre-filtered pages).
3. **Shelf: Most played** (horizontal scroll-snap row of 6 to 8 cards, CSS only, arrow buttons optional).
4. **Shelf: Just added** (same pattern).
5. **Shelf: By use** (Ads, Documentary, Announcements, Characters, Show promos) as large text tiles, not icons.
6. **Strip: Heard on** (text only: show and brand names, owner-supplied).
7. **Skill-Up classes** (2 to 3 class cards with "Enrol" link).
8. **From the Journal** (3 press/story cards).
9. **Studio teaser** (REVERB inc.: "Going global by going local").
10. **Footer:** big email link, WhatsApp, socials, the sitemap links.
Section headers use the pattern `Most played  →  see all` (title left, link right).

## 7. Visual language (v3, replaces v2 §7)

### Feel
Airy, soft and premium. Warm light page, big calm typography, rounded shapes, one colour glow behind a black-and-white portrait. Nothing busy. The catalogue and shelves from v2 stay, but everything is restyled to be soft and rounded instead of hairline and square.

### Colour tokens (pick ONE theme at build time; do not ship a switcher)
```css
/* THEME A: Olive (recommended) */
:root{
  --paper:#F6F4EE; --paper-2:#ECE9DD; --ink:#16170F; --ink-soft:#5E6052;
  --line:#DAD7C8; --accent:#5F6D2F; --accent-deep:#434D20;
  --tint:#E6EAD2;                      /* pill / badge background */
  --glow:rgba(139,154,84,.38);         /* portrait glow */
}
/* THEME B: Royal blue */
:root{
  --paper:#F4F5F9; --paper-2:#E8EAF2; --ink:#0F1220; --ink-soft:#535872;
  --line:#D6D9E6; --accent:#2B4DC4; --accent-deep:#1C3394;
  --tint:#E3E8FB; --glow:rgba(60,90,220,.30);
}
:root{
  --radius-s:12px; --radius-m:20px; --radius-pill:999px;
  --shadow-soft:0 10px 30px -12px rgba(0,0,0,.25);   /* buttons only */
  --maxw:1200px; --gutter:clamp(16px,4vw,48px);
}
```
Check contrast for `--accent` on `--paper` (target ≥ 4.5:1 for text) and `--ink` on `--tint`. Add a faint paper grain only if it is a tiny inline SVG noise (≤ 1 KB). Otherwise skip it.

### Typography (system stacks, no imports)
- Headline and UI: `system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Kannada",sans-serif`, weight 500, tight tracking (`-0.02em`), line-height 1.05 for the hero.
- **Accent line:** the last line of the hero headline uses an **italic serif** in `--accent`: `"Iowan Old Style","Palatino Linotype",Georgia,serif; font-style:italic`.
- **Kannada rule:** Kannada has no italic. For any Kannada accent text, use regular weight (not synthesised italic) in `--accent`, `line-height ≥ 1.8`, no letter-spacing, and `lang="kn"`.
- Body: 16 to 18px, `--ink-soft`, max 52ch in the hero.

### Components
- **Floating pill nav:** centred, `max-width: 640px`, `border-radius: var(--radius-pill)`, background `color-mix(in srgb, var(--paper-2) 80%, transparent)` with `backdrop-filter: blur(10px)`, 8px from the top, sticky. Left: circular monogram "P" in ink. Centre: Voices · Work · Skill-Up · Journal. Active item has an ink text and a paper pill behind it. Right: small "Book" button. Under 640px it becomes monogram + a menu button inside the same pill, opening a rounded full-width sheet (works via a `<button aria-expanded>`; `<noscript>` shows the links).
- **Availability badge:** small pill, `--tint` background, a tiny 4-point star SVG in `--accent`, text like "Available for new projects". **The text is a plain, owner-edited line. It is not a live status.** If the owner doesn't want it, remove it.
- **Buttons:** pill-shaped, 48px high. Primary: ink fill, paper text, a small ↗ SVG arrow, `--shadow-soft`. Secondary: transparent, 1px `--line`
## 8. Voice of the copy
Short, warm, direct, a touch of humour. Never corporate ("solutions", "leverage"). Never inflated claims.
Style samples (**format only, not facts**):
- Section titles: "Most played", "Fresh off the mic", "Pick a voice".
- Buttons: "Hear it", "Book this voice", "See all".
- Empty states: "Nothing here yet. Check back soon."
All factual statements (years, shows, brands, numbers) come from the owner.

## 9. SEO additions to v1
- Each listing page targets one clear intent ("Kannada metro announcement voice").
- `Person` JSON-LD on Home and About; `AudioObject` per voice page; `CollectionPage` on shelves.
- Filter results are real pages (`/voices/?language=kannada` is **not** indexable, so provide static pages like `/voices/kannada/` and `/voices/documentary/` instead, listed in the sitemap).
- Alt text and transcripts on every listing.

## 10. Build order
1. Tokens, base CSS, header/footer, listing card component (show me this first with placeholder data).
2. Home shelves + mini-player.
3. Voices catalogue + one listing page template.
4. Remaining pages, SEO files, redirects, `TODO.md`.