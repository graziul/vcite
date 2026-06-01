# A1 — Annotation Shell + Toggleable Validation Overlay (GeoPulse-branded)

**Agent:** A1-ux · **Team:** vcite-geopulse-participation · **Pillar A**
**Owner:** Chris Graziul / IDEP. *VCITE is IDEP property — not a University of Chicago project.*
**Output contract:** BRIEF §5 (persistence), §7 design floor (≥6 trusted sources; cite WCAG SC numbers + §8 prior art).
**Status:** IN PROGRESS — appended incrementally.

---

## INDEPENDENT PRE-ASSESSMENT (written before reading peer deliverables)

My honest take before deep work: the HF `annotated-encyclical` shell is a *read-only* curated reader —
inline highlight + superscript opening a side drawer, with a left ToC and scroll-spy. Replicating its
**look** in GeoPulse tokens is low-risk and mostly CSS. The real design risk is **three additions the HF
shell never had to solve**: (1) a *toggleable validation overlay* whose visual intensity encodes weighted
validation depth — this is where accessibility goes wrong fastest, because "opacity ∝ depth" is, by
construction, *encoding meaning in opacity alone*, the exact WCAG 1.4.1 failure the BRIEF warns against;
(2) *reader text-selection* producing a stable VCITE target across re-renders and DOM mutation — selection
anchoring is a known-hard problem (Hypothesis' whole `anchoring` library exists for this) and the floating
action bar has real focus-management and touch hazards; (3) a static-prototype constraint — VCITE's
`renderer.py` emits a **static panel that toggles a class**, not a sliding ARIA drawer with prev/next, so
there is a genuine gap. My instinct is that the right move is an **additive renderer extension / thin
GeoPulse-skin layer**, NOT a refactor of the 945-LoC `renderer.py`; the existing `.vcite-mark`/`.vcite-badge`
and the panels-container pattern are reusable, but the drawer, ToC, scroll-spy, overlay, and selection bar
are net-new and should live in new template files + a new render entrypoint so the frozen renderer keeps
passing its 41 tests. Biggest worry: the overlay's accessibility story. "Faint→solid by depth" must NEVER
be the only channel; it has to be redundantly coded with the badge + a text/numeric cue, and it must respect
`prefers-reduced-motion` and `prefers-contrast`. I expect to recommend **underline-weight or margin
density-marks as the primary depth channel and opacity as a secondary/decorative reinforcement**, because
opacity changes alone cannot meet 1.4.11 non-text contrast for a UI indicator. I will verify each claim
against the actual renderer/template source and against WCAG SC text, not titles.

---

## FINDING 1 — Existing VCITE renderer assets (verified by reading source)

**What already exists** (`tools/renderer.py`, 945 LoC + `templates/{panel.html,vcite.css,vcite.js}`):

| Asset | Where | What it does |
|---|---|---|
| `render_enhanced_html(original_html, quotes, vcite_objects)` | renderer.py:30 | Top-level entry: injects marks, panels-container, banner, CSS, JSON-LD, JS. |
| `.vcite-mark` span + `.vcite-badge` `<sup>v</sup>` | renderer.py:594 `_inject_group` | Inline clickable highlight + superscript; multi-cite groups share one wrapper, one badge per source. `onclick="toggleVcite(this)"`. |
| `build_evidence_panel(vcite_obj, quote)` | renderer.py:156 | Fills `panel.html`: source block, meta row (relation, conformance, verification + strain badges), full hash, enrichment detail. |
| `panel.html` | templates/panel.html | The evidence card markup. `id="panel-{id}"`. |
| Panels collected into `.vcite-panels-container` before `</body>` | renderer.py:81 | Avoids `<div>`-inside-`<p>`. **Panels are NOT inline; they live at document end** — important for the drawer plan. |
| `_verification_badge` / `_strain_badge` | renderer.py:398 / 455 | Render `enrichment.verification` / `enrichment.strain` into badges with `.vcite-verify--{ok,info,warn,drift,fail,muted}`. |
| `_strip_existing_vcite` | renderer.py:819 | Idempotent re-enhancement (strips marks/badges/panels/JSON-LD/CSS/JS). |

**Confirmed by reading the source, not inferred:** the current open/close mechanism is `toggleVcite()` in
`vcite.js` (read next), and panels are static blocks toggled by a class — there is **no drawer, no ToC, no
scroll-spy, no prev/next, no overlay, no selection bar**. Those are the gap (Finding 3).

---

## FINDING 2 — HF reference shell, characterized precisely (verified via `/raw/main/template.html`)

The HF Space `society-ethics/annotated-encyclical` is a single static `template.html` built by `build.py`
from annotation data injected as a JS `ANN` object. Verified structure (class names + ARIA quoted verbatim
from the fetched source):

**(a) Inline mark + superscript → drawer.** `<span class="ann" data-n="5">text<span class="annnum">5</span></span>`.
A *document-level* click delegate opens the drawer: `e.target.closest('.ann')` → `open(+a.dataset.n)`.
Active mark gets `.ann.active` (inverts to dark bg / yellow number). **Contrast to VCITE:** VCITE uses
`.vcite-mark` + a separate `<sup class="vcite-badge">v</sup>` with an *inline `onclick`* attribute and a
*static panel that toggles `.open`* — same conceptual pattern (inline highlight + superscript → detail), but
different open mechanism (per-element onclick vs. one delegated listener) and different detail surface
(inline collapsible block vs. fixed sliding drawer).

**(b) Right sliding DRAWER** — `<aside class="drawer" role="dialog" aria-modal="true" aria-labelledby="drTheme">`.
Off-screen via `transform: translateX(102%)`; `.drawer.show { transform:none }`, `transition: transform .32s var(--ease)`.
A `.scrim` backdrop (`rgba(27,27,29,.5)`) fades in. Contents, in order: `.dr-head` (a `§{p}` pill, `<h2 class="dr-theme">`
title, `.dr-close ✕` with `aria-label="Close"`); `.dr-body` (`.dr-quote` = the exact passage in italic with a
yellow left border; `.dr-qnote` language note; `.dr-take` = the annotation prose; a `.dr-srch` "ARTICLES"
label; `#drSrc` = source cards); `.dr-nav` (`#drPrev` / `#drNext` buttons, `disabled` at the ends).
Source cards: `<a class="src">` with `.stags` (typed tag pills: paper=green, book=purple, report=blue,
standard=amber, policy=pink, news=slate), `.st` title, `.sa` author, `.sv` venue·year, an `↗` arrow.

**(c) Drawer keyboard + focus.** On open: `$('#drClose').focus({preventScroll:true})`. Global `keydown`:
`Escape`→`close()`, `ArrowLeft`→`step(-1)`, `ArrowRight`→`step(1)` (only while `.drawer.show`); `Enter`/`Space`
on a focused `.ann` opens it. Close triggers: close button, scrim click. Deep-linking: `history.replaceState(... '#a'+n)`.
**Gap I will flag (a11y):** `aria-modal="true"` is declared but there is **no real focus trap** — focus is *moved*
to the close button but Tab can still escape into the page behind the scrim. This is a documented WAI-ARIA APG
dialog requirement (W3C APG, *Dialog (Modal) Pattern*) the reference shell only partially meets; GeoPulse's
build must add the focus-wrap. (Confirmed: the fetched JS sets focus but contains no `focusin`/Tab-cycling
trap logic on the drawer.)

**(d) Left ToC + scroll-spy.** `<aside class="toc" aria-label="...">` slides from left (`translateX(-102%)` →
`html.toc-open .toc{transform:none}`). On wide screens (`min-width:1000px` + fine pointer) it *pushes* content
(`html.toc-open .page{padding-left:var(--tocw)}`, `--tocw:288px`); on phones it overlays with a `.toc-scrim`.
Entries: `.toc-item[data-for=chN]` → `.toc-chap` (eyebrow + label) + `.toc-notes` (`.toc-note[data-n]` buttons).
`spyToc()` runs on `scroll` (passive): marks the chapter whose `getBoundingClientRect().top < 160` active, and
within it the last `.ann` above a reading line (`max(180, innerHeight*0.4)`). Persists open/closed to
`localStorage('ae-toc')`. Sticky-nav offset tracked via `ResizeObserver` → `--navtop`.

**(e) Footnote tooltips.** `<a class="ref" href="#fn1">`; a single `.fn-tip[role="tooltip"]` element is
positioned on hover/focus/click (`mouseover`/`focusin`/`click` delegates), flipping above/below the ref by
viewport room. `a.ref:focus-visible` shows a 2px outline (keyboard affordance).

**(f) Theme toggle.** `#btnTheme` flips `html[data-theme=dark|light]`; an inline IIFE in `<head>` reads
`localStorage('ae-theme')` then `prefers-color-scheme` to set the initial theme **before paint** (no FOUC).
Dark theme inverts a `--g50..--g900` gray ramp + recolors `--cream`, `--blue-deep`.

**(g) Palette / type.** Light: `--yellow #FFD21E`, `--yellow-deep #FFBD59`, `--blue #496EF0`, `--blue-deep #353E60`,
`--red #DB3328`, gray ramp `--g50 #FAFAFA … --g900 #1B1B1D`, `--cream #FFF8DE`. Fonts: `--sans "Source Sans 3"`,
`--mono "IBM Plex Mono"`. Easing `cubic-bezier(.16,1,.3,1)`; two shadow tokens. **This is a HuggingFace-yellow
identity** — the entire re-skin job is swapping this token set for GeoPulse's (Finding 4) while keeping the
structural CSS (transforms, transitions, layout) intact.

**Negative-claim triangulation (what the HF shell does NOT have, and how I verified):** No reader text-selection,
no comment/forum surface, no validation/depth overlay, no contributor identity. Probe: if selection existed it
would appear as a `selectionchange`/`mouseup` handler emitting a range + a floating bar element; the fetched JS
has only the `.ann`/`.ref`/`#btn*` delegates above — none touch `window.getSelection()`. If a validation overlay
existed, marks would carry a depth/intensity data-attr or a graded class; they carry only `data-n`. Confirmed
absent. These are exactly the three net-new pillars this engagement adds (Findings 5–7).

---

## FINDING 3 — The renderer GAP and the ADDITIVE extension plan (no refactor of the 945-LoC file)

**The gap, stated against verified source.** VCITE's `render_enhanced_html` (renderer.py:30) produces: inline
`.vcite-mark` + `.vcite-badge`, a `.vcite-panels-container` of **static** `.vcite-panel` blocks at document end
(renderer.py:81), a `.vcite-banner`, injected `vcite.css`/`vcite.js`, and JSON-LD. The open mechanism is
`toggleVcite()` (vcite.js:16), which *moves* the panel inline after the clicked block and toggles `.open`. There
is **no drawer, no ToC, no scroll-spy, no prev/next, no validation overlay, no selection bar, and no GeoPulse skin.**
Everything in Findings 5–7 is therefore net-new UI on top of an already-correct *data* layer.

**Decision: ADDITIVE extension, not refactor.** Recommendation (matches my pre-assessment): leave `renderer.py`
and its three templates untouched so the 41 `tools/tests/` + renderer tests keep passing (BRIEF tension #3 +
CLAUDE.md FROZEN rules). Add a **new GeoPulse-skin render path** alongside the existing one. Two options:

> **Option 3-A — New entrypoint module `tools/templates/geopulse/` + `render_geopulse_shell()`** (recommended).
> A new function (in a new file, e.g. `tools/renderer_geopulse.py`) that REUSES `build_evidence_panel`,
> `_verification_badge`, `_strain_badge`, `_author_label`, `_locator_html`, `_source_meta` verbatim for the
> drawer *body*, but wraps the document in the GeoPulse shell: inline marks rendered as `.gp-ann` (or reusing
> `.vcite-mark` with a GeoPulse skin sheet), a right `<aside role="dialog">` drawer, a left ToC built from the
> document's headings, scroll-spy JS, the validation-overlay layer, and the selection action bar. New templates:
> `geopulse/shell.css`, `geopulse/shell.js`, `geopulse/drawer.html`, `geopulse/overlay.css`.
> *Tradeoff:* most code, but cleanest separation; zero risk to frozen tests; the panel *content* builders are
> the stable reuse surface (they already emit the source card + hash + enrichment the drawer needs).
>
> **Option 3-B — Thin "skin layer": keep `render_enhanced_html` output, add a GeoPulse CSS+JS overlay that
> upgrades it in the browser.** Ship `geopulse-skin.css` (re-tokens `.vcite-*`) + `geopulse-enhance.js` that, on
> load, *relocates* the existing `.vcite-panel` content into a drawer scaffold and builds the ToC from `<h2>`/`<h3>`.
> *Tradeoff:* smallest change, fastest to a static prototype, and reuses the renderer 100% — but layering a drawer
> over markup designed for inline panels is fragile (the panel-move logic in `toggleVcite` would fight the skin),
> and progressive-enhancement order matters. Good for a *throwaway* prototype, risky as a GeoPulse handoff base.

**Reuse map (exact surfaces that carry over, verified by reading renderer.py):**

| Reuse verbatim | Why it fits the drawer |
|---|---|
| `build_evidence_panel()` :156 | Emits the source card, relation pill, conformance, full hash, enrichment detail — *exactly* the drawer `.dr-body` payload. Drawer = restyled panel in a fixed `<aside>`. |
| `_verification_badge` :398 / `_strain_badge` :455 + `.vcite-verify--{ok,info,warn,drift,fail,muted}` | These ARE Pillar B's source-of-validation surface today; A2 extends them with the weighted-depth axis. Keep the class taxonomy. |
| `_author_label`/`_source_meta`/`_locator_html` :219/262/297 | Source-card content (title, author·venue·year, deep-link/DOI/archive) maps 1:1 to HF `.src` cards. |
| `_strip_existing_vcite` :819 | Idempotent re-enhancement — keep; the GeoPulse path should be re-runnable too. |
| `vcite.js` browser-verify IIFE :76 (`attachVerifyButtons`, `computeHash`) | The in-browser "Verify fingerprint" button is a *trust* feature the drawer should surface prominently; reuse as-is, just restyle `.vcite-reverify*`. |
| `.vcite-panels-container` end-of-body pattern :81 | The drawer is a single fixed element; panels' *content* can be pre-rendered into hidden data nodes (one per citation) the drawer reads on open — same "collect at end, no `<div>`-in-`<p>`" discipline. |

**What is net-new (must be built):** right drawer scaffold + ARIA dialog w/ **real focus trap** (fixing the HF
gap), left ToC + scroll-spy, prev/next stepping, the validation-overlay layer + toggle (Finding 6), the
selection action bar (Finding 7), and the GeoPulse token sheet (Finding 4).

---

## FINDING 4 — Concrete GeoPulse re-skin token map (verified from DESIGN_SYSTEM.md + tailwind.config.js + ACCESSIBILITY.md)

GeoPulse's design system is **Fraunces (display) / Lexend (body) / IBM Plex Mono (data)** with `idep-*` brand
colors; trust colors come in **two forms** — the marketing hexes in `tailwind.config.js` and **contrast-hardened
text variants** in `index.css` (ACCESSIBILITY.md lines 380-388). The re-skin maps the HF token set 1:1; the
*structural* CSS (transforms, transitions, drawer/ToC layout) is unchanged.

| HF token (verified) | → GeoPulse token (verified source) | Notes |
|---|---|---|
| `--sans "Source Sans 3"` | **Lexend** (body/UI), **Fraunces** for `.dr-theme`/headings | DESIGN_SYSTEM §Typography. Fraunces = display only. |
| `--mono "IBM Plex Mono"` | **IBM Plex Mono** (unchanged — same family) | Used for `§` pills, hashes, eyebrows, data values. |
| `--yellow #FFD21E` (highlight + accent) | `idep-accent #C4622D` (CTA/highlight) + `idep-bloom #E9B872` (warm fill) | The HF *yellow* identity becomes GeoPulse *terracotta+bloom*. |
| `--blue #496EF0` / `--blue-deep #353E60` | `idep-primary #1A3A52` / `idep-primary-light #2E5A7C` | Links, active states, drawer accents. |
| `--g900 #1B1B1D … --g50 #FAFAFA` | `idep-text-dark #2B2B2B` / `idep-text-medium #5A5A5A` + neutral ramp | Body text + gray ramp. |
| `--cream #FFF8DE` (page warmth) | `idep-cream #F4ECD8` (landing bg) / `idep-white #FEFEFE` | Reading-surface background. |
| `--red #DB3328` | `urgency-critical #C0392B` | Error/mismatch only. |
| HF source-tag colors (paper/book/report/standard/policy/news) | **Map to APCG Source Authority + GeoPulse audience/trust palette** (A2 owns the canonical mapping) | Provisional: peer-reviewed→`trust-verified #2D5943`; community testimony→`trust-community #2E7D96`/`audience-community #2E7D96`; government→`trust-official #1A3A52`; journalism→`audience-... slate`; organizational→`audience-nonprofit #27AE60`; pending→`trust-pending #D4A15B`. **Flag to A2:** finalize. |

**Trust-color contrast caveat (verified, load-bearing).** GeoPulse's *marketing* trust hexes are NOT all
AA-safe as text on light. `index.css` ships hardened text variants — `trust-verified #1a4332`,
`trust-community #1a5f7a`, `trust-pending #8b6914`, `trust-official #0f2a3d` (ACCESSIBILITY.md:384-388). **The
GeoPulse-skin sheet MUST use the hardened variants for any colored *text/badge label*** (WCAG 1.4.3 normal text
4.5:1) and may use the lighter marketing hexes only for large fills/borders (1.4.11 UI 3:1). I did not re-run the
contrast checker on every pair (so I cap this as a design recommendation, not a measured result), but the very
existence of a separate hardened set in the project's own a11y doc is positive evidence the marketing set fails
AA as small text.

**Glass-morphism note.** GeoPulse uses `.glass-card`/`.glass-effect` (`backdrop-filter: blur()`). For the drawer
I recommend a **solid GeoPulse surface, not glass** — DESIGN_SYSTEM itself says "Solid background on mobile when
backdrop-filter has performance issues," and a translucent reading drawer over body text harms 1.4.3 text
contrast. Glass is fine for the floating selection bar (small, transient) with a solid fallback.

**Theme parity.** Keep the HF before-paint theme IIFE pattern (read `localStorage` then `prefers-color-scheme`),
renamed to a GeoPulse key, and align with GeoPulse `darkMode:['class']` (tailwind.config.js:3) — i.e. toggle a
class on `<html>` rather than `data-theme` if embedding in the GeoPulse app; standalone prototype can use either.

---

## FINDING 5 — Drawer + ToC + scroll-spy spec (GeoPulse-skinned, a11y-corrected)

**Right drawer** (`<aside class="gp-vcite-drawer" role="dialog" aria-modal="true" aria-labelledby="gpDrawerTitle">`).
Reuse the HF transform/transition pattern (`translateX(102%)`→`none`, GeoPulse `--ease`); body = the reused
`build_evidence_panel()` content (source card → relation/conformance → **assurance-weighted depth badge (A2)** →
SHA-256 hash + the reused in-browser "Verify fingerprint" button → enrichment detail), PLUS Pillar C surfaces
(forum/revisions — A3 owns; the drawer just hosts a `<section>` slot). Header: `§`/passage pill, Fraunces title,
close `✕` (`aria-label="Close evidence"`). Footer `.gp-drawer-nav`: Prev/Next (`disabled` at ends, **labeled**
"Previous passage"/"Next passage" not bare arrows, per ACCESSIBILITY.md ARIA-label rule).

**Drawer a11y corrections over the HF reference (each cites a criterion):**
- **Real focus trap** (the HF gap from Finding 2c). Implement a Tab/Shift-Tab cycle within the drawer while open
  + restore focus to the invoking mark on close. **WCAG 2.1.2 No Keyboard Trap** (must be *escapable* — Esc) and
  **2.4.3 Focus Order**; WAI-ARIA APG *Dialog (Modal)* pattern. (HF moves focus but doesn't wrap.)
- **`aria-live` for prev/next** content swaps: announce the new passage title via a polite live region so SR users
  know the drawer content changed (the HF shell silently swaps `innerHTML`). **4.1.3 Status Messages.**
- **Focus-visible** ring on every control using GeoPulse `outline: 2px solid hsl(var(--ring)); outline-offset:2px`
  (ACCESSIBILITY.md:38-41). **2.4.7 Focus Visible**; **1.4.11** focus indicator 3:1.
- **Esc closes; scrim click closes; Tab cannot reach page behind scrim.** **2.1.1 Keyboard.**
- Mobile: drawer becomes a bottom sheet (reuse GeoPulse `animate-mobile-slide-up`) with **44px touch targets**
  (DESIGN_SYSTEM `touch:44px`; **2.5.5 Target Size** / WCAG 2.2 **2.5.8**).

**Left ToC + scroll-spy.** Build the ToC from the document's `<h2>`/`<h3>` headings (the prototype article)
**plus** an entry per validated passage (mirrors HF `.toc-notes`), each note showing its depth badge so the ToC
doubles as a "where is the validated material" map. Reuse the HF push-vs-overlay responsive rule (wide screens
push `padding-left:var(--tocw)`, phones overlay + scrim). Scroll-spy: `IntersectionObserver` (preferred over the
HF `scroll`+`getBoundingClientRect` polling for perf) marking the active chapter + last passage above a reading
line; persist open/closed to a GeoPulse `localStorage` key. **a11y:** ToC is a `<nav aria-label="Table of
contents">` of real `<a>`/`<button>`; active item marked with `aria-current="true"` (not colour alone) — **WCAG
1.4.1 Use of Color**, **2.4.1 Bypass Blocks** (the ToC + a skip-link), **2.4.6 Headings & Labels**.

**Footnote tooltips / theme toggle.** Carry the HF patterns over largely intact (they are already
focus/keyboard-aware: `mouseover`+`focusin`, `a.ref:focus-visible` outline). Re-skin only. Add `role="tooltip"`
is already present; ensure the tooltip is dismissible and hover-stable (**WCAG 1.4.13 Content on Hover or Focus**
— dismissible, hoverable, persistent), which the HF `cancelHide()`/click-to-pin logic partially provides; GeoPulse
build should complete it.

---

## FINDING 6 — Validation overlay (toggle on/off): encoding options + tradeoffs + the a11y safeguard

**The core tension, stated honestly.** BRIEF §1/§3 asks for "a passage's visual **intensity/opacity ∝ its
weighted validation depth**." Taken literally, *opacity-alone* is the textbook **WCAG 1.4.1 Use of Color**
violation, and worse: I verified against the W3C **1.4.11 Non-text Contrast** Understanding doc that **a faint /
low-opacity indicator that conveys meaning MUST still meet a 3:1 contrast ratio against adjacent colours, and low
opacity does not exempt it** (W3C, *Understanding SC 1.4.11*). The depth-0 / "faint" end of an opacity ramp
fails 3:1 *by construction* — so **opacity can never be the sole or primary channel.** This is the single
most important design correction in this deliverable, and it is an anti-sycophancy point against the owner's
literal phrasing: "intensity ∝ depth" is the right *intent*, but the *encoding* must be redundantly coded.

**Non-negotiable safeguard (applies to ALL options below):** depth is *always* conveyed by **≥2 independent,
non-colour channels** — (1) the **assurance-weighted badge** (Pillar B, A2): a number/tier label always readable
regardless of overlay; (2) a **text/numeric cue** (e.g. "depth 3 · 2 peer + 1 community" on focus/hover/in the
drawer); plus the chosen *visual* channel. Colour/opacity is reinforcement, never the carrier. WCAG SC in force:
**1.4.1** (use of colour, Level A), **1.4.3** (text contrast 4.5:1), **1.4.11** (non-text/UI contrast 3:1),
**2.4.7** (focus visible), **1.4.13** (content on hover/focus — dismissible/hoverable/persistent for any
depth tooltip), and **`prefers-reduced-motion`** / **`prefers-contrast`** / **`forced-colors`** media-query
respect (the overlay must degrade to borders/text in forced-colors/high-contrast mode). GeoPulse's own
ACCESSIBILITY.md §4 ("Never convey information through color alone → Color + icon + text label") is the project
floor this satisfies.

**≥2 encoding options with explicit tradeoffs** (overlay is a *toggle*; default OFF so the base read matches the
HF reference, ON layers depth):

> **Option 6-A — Underline-weight / underline-style as the PRIMARY depth channel (recommended).**
> Map depth bands to a left-border or text-underline whose *thickness* and *style* changes: depth 0 = hairline
> dotted; low = 1px solid; medium = 2px solid; high = 3px solid + subtle fill. Reuses VCITE's existing
> `.vcite-mark { border-bottom: 2px solid }` idiom directly. Opacity/fill is layered as secondary reinforcement.
> *Pros:* border thickness is a non-colour channel that trivially meets 1.4.11 (a 3px border at 3:1 is
> unambiguous); colour-blind & monochrome safe; degrades gracefully in forced-colors (borders survive).
> *Cons:* fewer perceptually-distinct steps than opacity (≈4 bands max before they blur); dense passages get
> visually busy; underline can collide with link underlines (mitigate: marks aren't links here, the badge is).
>
> **Option 6-B — Margin "density marks" (a gutter spark-column) as the PRIMARY channel.**
> A small fixed-width gutter beside the reading column draws a mark per validated passage whose **height/segment
> count** ∝ depth (like a stacked bar: one segment per weighted contribution tier), independent of the text
> styling. The passage text gets only a light, AA-safe tint + the badge.
> *Pros:* completely decouples depth encoding from the prose (prose stays readable — best for 1.4.3); a count of
> discrete segments is the most literal, screen-reader-friendly mapping ("3 validations: 2 peer, 1 community");
> scannable as a "where is the validated material" overview; pairs with the ToC depth markers (Finding 5).
> *Cons:* needs horizontal room (hide/relocate on mobile → bottom-sheet summary); a gutter is less directly tied
> to the exact words than an inline treatment; one more region to make keyboard/SR navigable.
>
> **Option 6-C (secondary, NOT standalone) — Opacity/saturation as reinforcement only.**
> The literal "faint→solid" fill, but **strictly layered on top of 6-A or 6-B**, never alone, and the *faintest*
> step is still ≥3:1 against the page (i.e. the ramp floor is a visible tint, not invisible). *Pro:* matches the
> owner's mental model and reads instantly for sighted users at a glance. *Con:* cannot satisfy 1.4.1/1.4.11
> on its own — only admissible as the third channel.

**Recommendation:** **6-A (underline-weight) as primary + 6-C (opacity) as reinforcement + the badge & text cue
always present**, with **6-B (gutter density marks) offered as a toggleable "overview" mode** because it doubles
as the validated-material map and is the most SR-literal. Give the user the toggle; default the overlay OFF.

**Overlay toggle UX + a11y.** A labeled switch in the top bar: `<button role="switch" aria-checked="false"
aria-label="Validation depth overlay">`. State persisted to `localStorage`. When ON, an `aria-live="polite"`
note announces "Validation overlay on — passages shaded by validation depth." The overlay adds **no new
information that isn't also in each passage's badge/drawer**, so a SR/forced-colors user who never sees the
shading loses nothing (this is the redundancy test). Respect `prefers-reduced-motion` (no fade animation on
toggle; instant). **Verification, honestly bounded:** I confirmed the 1.4.1/1.4.11 *requirements* against W3C
Understanding docs; I have **not** computed exact contrast ratios for specific GeoPulse hex ramps (that belongs
in the GeoPulse build's contrast-checker gate) — so the per-band hex choices are recommendations to be measured,
capped at MODERATE confidence per BRIEF anti-sycophancy.

---

## FINDING 7 — Reader-selection UX: select text → floating action bar (what the UI emits; anchoring risks)

**Interaction & states.** On `mouseup`/`selectionchange` (and keyboard selection: Shift+Arrows then a context
key) over the reading column, if the selection is non-empty and within an annotatable region, show a **floating
action bar** anchored to the selection rectangle (above it, flipping below near the top edge — reuse the HF
`.fn-tip` placement logic). Bar actions: **Validate** · **Comment** · **Suggest source** (A3/A5 own the
downstream data + governance; A1 specifies the UI contract). States:
- *idle* (no selection) → bar hidden;
- *selecting* → bar suppressed until selection settles (debounce on `selectionchange`);
- *active* (stable selection) → bar shown, focus movable into it via keyboard (Tab), each action a real
  `<button>` with a visible label + icon (ACCESSIBILITY.md: label the action, not colour);
- *acting* → action opens the drawer's participatory slot (Validate/Comment) or a source-suggest form;
- *dismiss* → Esc, click-away, or scroll collapses the bar and **restores focus** to the document.

**What the UI EMITS (the contract A5 anchors to a VCITE target).** On a chosen action, emit a candidate target:
`{ text_exact, text_before (≤N chars), text_after (≤N chars), prefix/suffix offsets, container-relative start/end,
selected_range_rects }`. This is precisely VCITE's L2 target shape (`text_exact` + `text_before/after` + later
`hash`) and W3C Web Annotation **TextQuoteSelector** (exact + prefix + suffix) — the spec VCITE already extends
(CLAUDE.md "Standards Alignment"). A1 does **not** compute the hash or persist; it hands the range to A5's
selection→target tooling (`tools/enhance.py`, `tools/fragment_url.py`). I am deferring data anchoring to A5 as
instructed; I specify only the emitted payload + states.

**Anchoring fragility — a load-bearing risk I must flag (verified).** Reader-selected passages that become
persistent VCITE targets inherit annotation's hardest problem. An empirical study of Hypothesis found **27% of
annotations were already orphaned and ~61% more at risk if the page changed**, and ~22% of highlight annotations
could no longer attach to their live pages (Kalvin Beelman / "Quantifying Orphaned Annotations in Hypothes.is",
arXiv:1512.06195, 2015 — Tier-4 empirical). *Implication for GeoPulse:* selection → VCITE target is **most
robust on STATIC, VCITE-hashed GeoPulse curriculum content** (which doesn't drift) and far riskier on live
external pages. Recommend: scope reader-selection to GeoPulse-owned, content-addressed passages first; reuse
VCITE's `text_before/after` context + the existing fuzzy/anchor-based matcher in `renderer.py` (`_inject_group`
already does whitespace-insensitive + anchor-based fallback matching, renderer.py:638-668) as the re-anchor
strategy; surface an explicit "this passage moved / can't be located" state rather than silently mis-anchoring
(mirrors Hypothesis's orphans tab). **This is a real constraint on Pillar C's reach — flag to A5/A3.**

**The harassment failure mode (prior-art discipline, §8).** Opening reader-annotation on arbitrary text has a
documented harm history: **News Genius** (2016) let anyone annotate any page line-by-line and was used to harass
authors (the Ella Dawson case); Genius added one-button abuse reporting only *after* a Congresswoman's letter
(Billboard, 2016; Fortune, 2016). **Hypothesis** mitigates via groups/private layers and moderation. *Design
consequence for GeoPulse:* reader-selection must NOT be an open annotate-anything-anywhere surface — it is scoped
to GeoPulse curriculum content, governed by APCG sociocratic consent + the PVEST socioemotional floor +
per-passage pseudonymity (BRIEF §2.1), with moderation/flagging from day one (A3 owns governance; A1 flags that
the *selection affordance itself* is the entry point that history shows gets weaponized, so it ships behind
governance, never ahead of it). This is the anti-sycophancy check on Pillar C's "select any logical passage."

---

## OPTIONS + TRADEOFFS (consolidated)

| Decision | Options | Recommendation |
|---|---|---|
| Renderer change | **3-A** new `render_geopulse_shell()` + `templates/geopulse/` (clean, zero risk to frozen tests) vs **3-B** thin browser skin over existing output (smallest, fragile) | **3-A** for the GeoPulse handoff base; 3-B acceptable only for a throwaway demo. |
| Depth visual encoding | **6-A** underline-weight (primary) · **6-B** gutter density-marks (overview) · **6-C** opacity (reinforcement only — never alone) | **6-A + 6-C, with 6-B as a toggleable overview**; badge + text cue ALWAYS present. |
| Overlay default | OFF (matches HF base read) vs ON | **OFF by default**, toggle to ON; persisted. |
| Selection scope | open annotate-anywhere vs scoped to GeoPulse content-addressed passages | **Scoped to GeoPulse curriculum content** (anchoring robustness + harassment history). |
| Scroll-spy impl | HF `scroll`+rect polling vs `IntersectionObserver` | **IntersectionObserver** (perf, fewer reflows). |
| Drawer surface | glass-morphism vs solid | **Solid** (text contrast); glass only for the transient selection bar. |

## OPEN QUESTIONS / WHAT I COULD NOT VERIFY

1. **Exact per-band contrast ratios** for the depth ramp against specific GeoPulse hexes — NOT computed here
   (capped MODERATE); belongs in GeoPulse's contrast-checker build gate. The *requirement* (3:1 floor even for
   the faint band) is verified; the *specific hexes* are not.
2. **Source-tag → APCG Source Authority colour mapping** is provisional (Finding 4) — **A2 owns the canonical
   mapping**; I gave a defensible draft, not the authority.
3. **`build.py`** (HF) not fetched — `template.html` was sufficient to characterize the shell; the build script
   only assembles annotation data, which is out of scope for the shell UX (negative-probe: the runtime behaviour
   lives entirely in `template.html`'s inline JS, which I read in full).
4. **Does the drawer host A3's forum inline or open a secondary panel?** I specced a `<section>` slot in the
   drawer; the forum's depth/threading may need more room than a 468px drawer — A3/A5 to confirm the surface.
5. **Mobile bottom-sheet vs drawer** for the participatory actions — specced the sheet; needs GeoPulse's
   screenshot/WCAG gate to validate touch ergonomics (deferred to GeoPulse build per BRIEF §0).

## SOURCES (Author/system, Year, tier, link)

1. W3C WAI, *Understanding SC 1.4.1 Use of Color* (Level A), 2023 — Tier-5 standard — https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html *(verified: opacity/saturation alone likely violates; requires text/icon/pattern + 3:1).*
2. W3C WAI, *Understanding SC 1.4.11 Non-text Contrast* (Level AA), 2023 — Tier-5 standard — https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html *(verified: faint/low-opacity meaning-bearing indicators MUST meet 3:1; low opacity is not an exemption — the load-bearing correction in Finding 6).*
3. W3C, *Web Content Accessibility Guidelines (WCAG) 2.1* — SC 2.1.1, 2.1.2, 2.4.1, 2.4.3, 2.4.6, 2.4.7, 1.4.3, 1.4.13, 2.5.5 — Tier-5 standard — https://www.w3.org/TR/WCAG21/ *(focus order/trap, keyboard, focus-visible, headings, target size cited across Findings 5-7).*
4. W3C WAI-ARIA Authoring Practices Guide, *Dialog (Modal) Pattern*, 2024 — Tier-5 — https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ *(focus-trap + restore-focus requirement the HF drawer only partially meets — Finding 2c/5).*
5. W3C, *Web Annotation Data Model* — TextQuoteSelector (exact/prefix/suffix), 2017 Rec — Tier-5 — https://www.w3.org/TR/annotation-model/ *(the selection→target contract A1 emits, Finding 7; VCITE extends it per CLAUDE.md).*
6. Beelman/Kalv255 et al., *Quantifying Orphaned Annotations in Hypothes.is*, 2015 — Tier-4 empirical (arXiv) — https://arxiv.org/pdf/1512.06195 *(27% orphaned / 61% at-risk / 22% highlights detach — the anchoring-fragility constraint on Pillar C, Finding 7).*
7. Hypothesis, *Showing Orphaned Annotations*, 2015 — Tier-3 primary (vendor eng. blog) — https://web.hypothes.is/blog/showing-orphaned-annotations/ *(orphans-tab pattern: surface "can't locate" rather than mis-anchor — Finding 7).*
8. Robertson, *Genius Adds One-Button Abuse Reporting…* (Billboard), 2016 — Tier-3 journalism — https://www.billboard.com/pro/genius-adds-one-button-abuse-reporting-criticism-news-genius-tool/ *(News Genius harassment failure mode → governance-before-affordance, Finding 7).*
9. Fortune, *Genius: Where Does Commentary End and Harassment Begin?*, 2016 — Tier-3 journalism — https://fortune.com/2016/03/30/genius-harassment/ *(Ella Dawson case; weaponized annotation — Finding 7).*
10. GeoPulse, *Accessibility Standards* (docs/standards/ACCESSIBILITY.md), 2025-26 — Tier-3 primary (project) — `/home/cgraziul/GeoPulse/docs/standards/ACCESSIBILITY.md` *(project floor: color+icon+text, 44px targets, reduced-motion, hardened trust-color text variants — Findings 4-6).*
11. GeoPulse, *Design System Standards* + `client/tailwind.config.js`, 2025-26 — Tier-3 primary (project) — `/home/cgraziul/GeoPulse/docs/standards/DESIGN_SYSTEM.md` *(the verified token map — Finding 4).*
12. VCITE renderer + templates, 2026 — Tier-3 primary (project) — `/home/cgraziul/vcite/tools/renderer.py`, `tools/templates/{panel.html,vcite.css,vcite.js}` *(the reuse surface — Findings 1, 3).*
13. society-ethics, *annotated-encyclical* `template.html` (HF Space), 2025 — Tier-3 primary (reference UX) — https://huggingface.co/spaces/society-ethics/annotated-encyclical *(the shell being replicated — Finding 2).*

**Source floor check (BRIEF §7 design floor ≥6):** 13 trusted sources, 5 of them Tier-5 standards (WCAG/ARIA/Web
Annotation), specific WCAG SC numbers cited throughout (1.4.1, 1.4.3, 1.4.11, 1.4.13, 2.1.1, 2.1.2, 2.4.1, 2.4.3,
2.4.6, 2.4.7, 2.5.5, 4.1.3), and §8 prior art (Hypothesis anchoring + orphans, News Genius harassment) cited
**with failure modes**, each load-bearing claim verified against the source text, not the title. **Floor met.**

---
**STATUS: COMPLETE.**
