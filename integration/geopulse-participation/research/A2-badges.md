# A2 — Assurance-Weighted Validation Badge (Pillar B)

**Agent:** A2-badge · **Team:** vcite-geopulse-participation · **Task:** #2
**Charge:** Specify the two-axis validation badge — *source-of-validation* (APCG §4.3) × *depth-of-validation* (assurance-weighted sum from 0). Tier breakdown, layer-intensity mapping, `enrichment.verification` shape, anti-gamification justification.
**Output contract (BRIEF §6):** this file. Return = ≤500-token summary.

> Source-tier convention used below: **T5** foundational/standards-body normative · **T4** peer-reviewed / systematic / official guideline · **T3** reputable practitioner/industry doc · **T2** vendor/secondary · **T1** anecdote. Per BRIEF §5, unverified claims capped at MODERATE; every load-bearing claim is read at the source, not title-matched.

---

## INDEPENDENT PRE-ASSESSMENT (written before reading peer deliverables A1/A3/A4/A5)

The two-axis framing in the BRIEF is sound and maps cleanly onto two *orthogonal* questions a reader actually has: **"who says so?"** (source authority) and **"how much scrutiny has this had?"** (depth). Keeping them orthogonal is the single most important design decision, because collapsing them — e.g. letting a "peer-reviewed" source label inflate the depth number — would re-import exactly the credentialing hierarchy APCG §4.3 was built to refuse (community testimony is a *primary* source, not a discounted one). So: **source axis is categorical and never feeds the depth arithmetic; depth axis is a sum of human identity-assurance weights and is source-agnostic.**

Three concerns I expect to be real before I do the work:

1. **The raw weighted-sum depth number is not directly legible to a reader and is trivially gameable in appearance.** "Depth 1.3" means nothing to a community member, and a passage with depth 4.0 built from 40 anonymous contributions (40 × 0.01 ≈ 0.4 actually — so *not* easily gamed numerically, good) vs. depth 1.0 from one reputation-bearing reviewer tells very different stories that a single scalar hides. I expect to recommend **tiered labels for the reader-facing surface, with the raw arithmetic available on expansion** — never the bare float as the primary signal. This is also the WCAG-cleanest option.

2. **The "badge" word is a live hazard (BRIEF tension #2).** A two-axis "badge" that accumulates a rising number is one design slip away from a contributor trophy. The mandatory guard — and I am confident this is correct — is that **the badge attaches to the passage (epistemic content-status), the depth number is a property of the text, and no contribution count, depth, or tier is ever surfaced on a per-person/per-pseudonym profile or ranked.** The overjustification literature (Deci/Ryan; Lepper) says an extrinsic score-to-chase crowds out the intrinsic motive; the beneficiary test says any display whose payoff accrues to a *person's* standing rather than the *content's* status is forbidden. I will write this as a hard invariant, not a recommendation.

3. **Reusing the existing `_verification_badge` is right, but its current semantics are about SHA-256 source-hash verification (`status: verified|source-drift|...`), which is a DIFFERENT axis from human-assurance depth.** I must not overload one status field to mean both "the hash still matches the source" and "humans have validated this." These are genuinely independent facts (a passage can be hash-verified against a live source AND have depth 0; or depth 3.0 AND source-drift). I expect to recommend the assurance badge as a **sibling** component to the existing verification badge, sharing the `.vcite-verify--*` visual vocabulary but living under a distinct enrichment key/sub-shape so neither clobbers the other. A5 owns the schema spine; I will propose names and flag the coordination point explicitly.

One thing I will *not* manufacture: I do not currently see a reason the ladder values (0 / .01 / .1 / 1.0) are wrong as *order-of-magnitude* defaults — they encode a defensible "each assurance tier is ~10× the Sybil-resistance of the one below" claim. My calibration work will pressure-test that order-of-magnitude spacing and the normalization curve, not relitigate the basic shape, unless evidence forces it.

---

## Finding 1 — SOURCE-of-validation axis (categorical; never feeds the depth arithmetic)

**The source axis answers "who/what validated this passage?"** It is a *label set*, drawn 1:1 from APCG's Source Authority Framework (PARTICIPATORY_GOVERNANCE_DESIGN.md §4.3, verified by reading the table at lines 182–191). Critically, APCG §4.3 establishes that **community testimony is a primary source, not a discounted one** ("Community testimony is not a lesser source requiring institutional corroboration... validated through community confirmation", §4.3 line 191). The source axis must therefore present these as **peers, not a hierarchy** — no ordering, no implied ranking, no "gold/silver/bronze."

### 1.1 The seven source labels (APCG §4.3 + AI-assisted as a distinct depth-0 label)

| Source label | APCG §4.3 basis | GeoPulse trust colour (BRIEF §4 / APCG §5.1) | Icon (semantic, paired with text — never colour-alone) | Depth weight contribution |
|---|---|---|---|---|
| **Government / official record** | Institutional mandate (FOIA, public records) | **official = navy** `#1A3A52` (idep-primary) | building/landmark glyph `&#x1F3DB;` | carries human-assurance weight of whoever *validated* it |
| **Peer-reviewed research** | Methodological scrutiny (DOI) | **verified = green** | book/journal glyph | — |
| **Investigative journalism** | Editorial accountability | **verified = green** | newspaper glyph | — |
| **Community testimony** | Direct lived experience (2+ Contributor confirmation) | **community = teal** | people/voice glyph `&#x1F5E3;` | — |
| **Organizational report** | Organizational transparency (declared interests logged) | **community = teal** | clipboard glyph | — |
| **Practitioner knowledge** | Professional experience (self-declared + vouching) | **community = teal** | toolbelt/hard-hat glyph | — |
| **AI-assisted** | *Not in §4.3 — VCITE/APCG §6 "humans decide, models do legwork"* | **muted / pending = ochre** (advisory, not trust-bearing) | spark/robot glyph `&#x2728;` | **always 0** (APCG §6.1, §6.2: AI "must never assign final source authority") |

**Colour mapping rationale (BRIEF §4 trust colours):** APCG §5.1 defines the three *confidence tiers* (Draft / Under Review / Verified) using verified=green, community=teal, pending=ochre, official=navy. I map the **source label** to a colour by its *authority basis family*: institutional-record → navy; externally-scrutinised published sources → green; community-knowledge classes → teal; AI → muted/ochre because it is explicitly advisory (APCG §6.1 "AI generates questions... not verdicts"). This keeps the existing `.vcite-verify--{info,ok,muted}` palette meaningful while re-skinning to GeoPulse tokens.

**AI-assisted is a SOURCE label, not a depth contribution.** This is the cleanest place to encode the "humans decide, models do legwork" invariant (APCG §1, §6; BRIEF §3). An AI claim-extraction or source-check *can* be the thing that surfaced a passage, so it deserves a visible label for provenance honesty (cf. Content Credentials / C2PA provenance UX, prior art §8) — but it contributes **weight 0** to depth. Showing the AI label with depth 0 is *more* honest than hiding AI involvement.

### 1.2 Why source and depth must stay orthogonal (the central design commitment)

If a "peer-reviewed" *source* label could inflate the *depth* number, we would re-import the credentialing hierarchy APCG §4.3 was built to refuse — community testimony would structurally score lower than an institutional source regardless of how many residents validated it. **Depth measures human scrutiny applied to the passage; source measures where the passage's claim originates.** A community-testimony passage validated by three reputation-bearing residents (depth ≈ 3.0) is *more* validated than a peer-reviewed-sourced passage nobody has reviewed (depth 0), and the badge must be able to say exactly that. (Costanza-Chock 2020, *Design Justice*, Tier-5 foundational — design that "centers the margins" must not encode the dominant epistemic hierarchy as a scoring default.)

> **Negative-claim probe (BRIEF §13):** Does APCG §4.3 anywhere rank these source types by weight? Checked lines 182–191: it lists *Authority Basis* and *Validation Method* per type but assigns **no numeric weight or ordering**; the only normative statement is the *anti*-ranking one (line 191). If a ranking existed it would appear as a weight/score column in that table; there is none. Confirmed: the source axis is categorical, not ordinal.

---

## Finding 2 — DEPTH-of-validation axis (assurance-weighted sum; the arithmetic, calibration, and normalization)

**The depth axis answers "how much human scrutiny has this passage had, weighted by Sybil-resistance?"** Per BRIEF §3, every passage starts at **depth = 0** and `depth(passage) = Σ weight(contribution)` over **human** validations only. AI contributes 0 (Finding 1).

### 2.1 The weight ladder (calibration + justification)

| Contributor tier | Weight `w` | Justification (read at source) |
|---|---|---|
| AI / model | **0** | APCG §6.1/§6.2: AI "must never assign final source authority"; "humans decide, models do legwork" (APCG §1). Non-negotiable. |
| Anonymous human | **0.01** | APCG §3.4 non-crypto path / fully anon: no keypair, Sybil-cheap. Inclusive on-ramp (APCG G1 "visibility before validation") but near-zero so it cannot dominate. |
| Pseudonymous, no reputation | **0.10** | APCG §3.2: per-passage ECDSA-P256 pseudonym, costs a keypair but **no accrued reputation**. 10× an anon because a keypair is a (small) Sybil cost. |
| Reputation-bearing | **up to 1.00** | APCG §3.3/§4.2: persistent keypair with observed-quality history (Reviewer/Steward roles, §4.2). Flat 1.0 until GeoPulse reputation scoring lands, then reputation-scaled *within* this tier (BRIEF §3 forward-compat). |

**Calibration claim — the ladder is a ~10× Sybil-cost geometric ladder, and that is the right *shape*.** Each rung is ~10× the one below (0.01 → 0.10 → 1.0). This encodes "the marginal cost of forging one more identity at this tier is ~10× the tier below." The literature on Sybil attacks (Douceur 2002, *The Sybil Attack*, T5 foundational — without a trusted identity authority, a single entity can forge unlimited pseudonymous identities, so weight **must** scale with identity cost, not headcount) supports cost-proportional weighting over one-person-one-vote. A geometric (not linear) ladder is what makes the system **flood-resistant**: see the worked example below.

> **Why 10× and not 3× or 100×?** This is a genuine design choice (BRIEF §5 "≥2 options w/ tradeoffs"). **Option A (10×, recommended default):** clean order-of-magnitude story, easy to explain ("anon counts a hundredth, pseudonym a tenth, trusted one"), and gives the right flood-resistance (Finding 2.2). **Option B (steeper, e.g. anon 0.001):** even harder to flood with anons, but risks making the inclusive on-ramp feel performative (APCG G1/G4 inclusion goal — if anon weight is *too* close to zero, why invite it?). **Tradeoff:** 10× balances "anon input is real but bounded" against "anon input is tokenistic." I recommend 10× and flag the exact anon weight as a **calibration knob the community board should be able to set** (APCG §10.1 lists analogous calibration as community-input questions), never hard-coded forever.

### 2.2 Worked example (BRIEF mandate)

> **Passage P** has been validated by: **1 reputation-bearing reviewer** + **3 pseudonymous-no-rep** + **5 anonymous** + **1 AI source-check.**
>
> `depth(P) = 1×1.0 + 3×0.10 + 5×0.01 + 1×0` = **1.0 + 0.30 + 0.05 + 0 = 1.35**

The BRIEF's example "depth 1.3 = 1×rep(1.0) + 3×pseudo(0.1)" gives **1.30**; adding the 5 anon (0.05) and the AI (0.0) yields **1.35**. The arithmetic is associative and additive — order-independent, matching APCG G6 concurrent scoring.

**Flood-resistance demonstration:** to reach the same depth (1.0) that **one** reputation-bearing reviewer produces, an attacker needs **10 pseudonymous** identities (10 × 0.10) or **100 anonymous** ones (100 × 0.01). Combined with APCG's behavioral-diversity monitoring (§4.5 "sudden homogeneity triggers Steward review") and Pol.is bridging (§4.1), a flood of low-assurance validations is both *weight-bounded* and *detectable*. This is the §2-tension-1 resolution made arithmetic: low-assurance input is **included but cannot dominate**.

### 2.3 Depth-display options (≥2 with tradeoffs — the core deliverable decision)

The raw float (1.35) is **not** a good primary reader-facing signal (Fogg's Prominence-Interpretation Theory, *Fogg 2003*; Metzger & Flanagin 2013, T4 — a prominent number is *interpreted*, and an uncalibrated float invites mis-interpretation as a 0–5 star rating). Three options:

| Option | What the reader sees | Pros | Cons / risk |
|---|---|---|---|
| **(a) Raw weighted sum** (`depth 1.35`) | the bare float | maximal fidelity; nothing hidden | illegible to a community member; reads like an ungrounded "score"; **no natural ceiling** so it cannot map to a normalized overlay opacity without a max; **highest gamification optics** (a rising personal-looking number) |
| **(b) Normalized 0–1** (`73%` or a 0–1 bar) | continuous fraction of a saturation target | maps **directly** to Pillar-A overlay intensity; bounded; familiar progress semantics | requires choosing a saturation constant `D*` (below); a single % still flattens the tier mix; % can feel like a "completeness" promise |
| **(c) Tiered labels** (`Unreviewed / Emerging / Reviewed / Well-validated`) — **RECOMMENDED primary surface** | a small set of named states, colour+icon+text | most legible; lowest gamification optics (a *status*, not a climbing number); WCAG-cleanest (discrete, nameable, pattern-able); mirrors APCG §5.1's own 3-tier Draft/Under-Review/Verified vocabulary | coarser; needs threshold calibration; must not imply the top tier is "finished" (APCG WIP framing) |

**Recommendation: (c) tiered labels as the primary badge surface, (b) normalized 0–1 as the *internal* quantity that drives Pillar-A overlay opacity AND the expanded-badge bar, (a) raw sum shown only in the expanded breakdown for full transparency.** This composes all three: legible by default, honest on expansion, and the normalized value is the single number Pillar A consumes. It also aligns the badge's vocabulary with APCG §5.1 so the participatory layer and the confidence display speak the same language.

### 2.4 Normalization to Pillar-A overlay intensity

Pillar A needs a **0–1 intensity** (faint=0 → solid=high). I map depth → intensity with a **saturating curve**, not linear, so that (i) the first real human validation is *visible* (a step up from depth 0), and (ii) no passage ever hits full-solid from sheer volume of low-assurance input.

Recommended: `intensity = 1 − exp(−depth / D*)` with **saturation constant `D* = 1.0`** (one reputation-bearing validation ≈ 63% intensity; ~2.3 reputation-equivalents ≈ 90%). Tradeoffs vs. alternatives:

- **Saturating exponential (recommended):** depth 0 → 0; 0.10 (one pseudonym) → ~10%; 0.35 → ~30%; 1.0 → ~63%; 3.0 → ~95%. Diminishing returns means an anon flood asymptotes, never saturates. `D*` is the one tunable knob.
- **Linear-with-cap** `min(depth / D_max, 1)` (e.g. `D_max=3`): simpler to explain, but a hard cap creates a cliff and treats the 1st and 10th validation equally until the cap.
- **Log** `min(log(1+depth)/log(1+D_max), 1)`: similar shape to exponential; harder to explain. No advantage over the exponential here.

**Tier thresholds (Option (c)) expressed on the same scale** (calibration defaults, community-tunable):

| Tier label | Depth range | Intensity (≈) | Trust colour | APCG §5.1 analogue |
|---|---|---|---|---|
| **Unreviewed** | `depth = 0` | ~0% (faint) | muted | Draft |
| **Emerging** | `0 < depth < 0.5` | up to ~40% | pending = ochre | (early) Under Review |
| **Reviewed** | `0.5 ≤ depth < 1.5` | ~40–78% | community = teal | Under Review |
| **Well-validated** | `depth ≥ 1.5` | ~78%+ | verified = green | Verified |

These thresholds deliberately require **at least one reputation-bearing validation OR a substantial multi-pseudonym consensus** to reach "Well-validated" (1.5 = e.g. 1×1.0 + 5×0.10), so the top state can't be reached by anon flooding alone (the §2-tension-1 / Sybil concern). The labels never say "complete/final" — APCG's WIP framing (G9: "GeoPulse is a work-in-progress until community verification is complete") means even "Well-validated" is *current best community standing*, not a terminal stamp.

---

## Finding 3 — Visual specification (compact + expanded; reuse `_verification_badge` machinery)

**Reuse, don't rebuild (BRIEF §4).** The existing meta-row badge `_verification_badge()` (renderer.py L398) already implements the exact pattern we want: a `status` key → `_VERIFY_LABELS` map → `(css-modifier, glyph, label)` → `<span class="vcite-verify vcite-verify--{modifier}">`, plus a `title=` tooltip and an expandable `_enrichment_detail_block()` (L507). The assurance badge is a **sibling** that copies this machinery with an assurance-specific label map and a distinct enrichment key — it does **not** overload the source-hash `status` field (pre-assessment concern #3; these are independent facts). This precedent is also exactly how C2PA's Content Credentials UX works: a compact "CR" pin as the L1 presence+status signal, expanding to a full manifest summary on hover/click (*C2PA UX Recommendations 2.2*, T4 standards-body — four-tier progressive disclosure). We mirror that: compact tier badge → expanded per-tier breakdown.

### 3.1 Compact form (meta-row, one line)

Two adjacent spans in the panel/marker meta row:

```
[ source-label badge ]   [ assurance tier badge · depth ]
  🗣 Community testimony     ✔ Well-validated · 1.35
```

- **Source badge:** `<span class="vcite-verify vcite-verify--{trustcolour} vcite-source--{family}">{icon} {Source label}</span>` — `family ∈ {official, peer, journalism, community, org, practitioner, ai}`; trust colour per Finding 1.1.
- **Assurance badge:** `<span class="vcite-verify vcite-verify--{tiermod} vcite-assure--{tier}">{glyph} {Tier label}<span class="vcite-verify-date">· {depth}</span></span>` — reusing the existing `.vcite-verify-date` mono-styling for the depth float so it reads as a *data value*, not a score. `tier ∈ {unreviewed, emerging, reviewed, well-validated}`.

**Proposed assurance label map (parallel to `_VERIFY_LABELS`, NOT a replacement):**

| tier | css-modifier (reuses existing palette, re-skinned to GeoPulse) | glyph | label |
|---|---|---|---|
| `unreviewed` | `muted` | `&#x2026;` (…) | Unreviewed |
| `emerging` | `warn` → re-skin to **pending/ochre** | `&#x25CC;` (dotted circle) | Emerging |
| `reviewed` | `info` → re-skin to **community/teal** | `&#x25D0;` (half-filled) | Reviewed |
| `well-validated` | `ok` → re-skin to **verified/green** | `&#x2713;` (check) | Well-validated |

**WCAG conformance (BRIEF §1, §5 — never colour alone):** every state pairs **colour + icon + text label**, satisfying SC **1.4.1 Use of Color** (*W3C WCAG 2.1*, T5 — colour is never the sole means of conveying information; here the tier word + distinct glyph carry it). Badge background/foreground pairs must hit SC **1.4.3 Contrast (Minimum)** ≥4.5:1 for the label text and the badge container/border must hit SC **1.4.11 Non-text Contrast** ≥3:1 against the panel background (*W3C WCAG 2.1*, T5). The four glyphs are shape-distinct (dotted-circle vs half-circle vs check vs ellipsis), so the tiers remain distinguishable in greyscale and for colour-vision-deficient readers — and the same glyph set can drive a **pattern cue** on the Pillar-A overlay (BRIEF §1 "pair with a text/pattern cue"), so intensity is never the only signal there either.

### 3.2 Expanded form (per-tier breakdown — the transparency surface)

Rendered in the side-drawer / `_enrichment_detail_block` as a `<dl>` plus a small stacked bar. Shows the arithmetic so the depth number is auditable (answers the "what is this number?" question Fogg's Prominence-Interpretation Theory says readers will ask, *Fogg 2003*):

```
Validation depth: 1.35  (tier: Well-validated)        ▓▓▓▓▓▓▓░  (intensity ≈ 74%)
  Reputation-bearing   1 × 1.00  = 1.00   ████████
  Pseudonymous         3 × 0.10  = 0.30   ██▌
  Anonymous            5 × 0.01  = 0.05   ▍
  AI-assisted          1 × 0.00  = 0.00   (advisory only — carries no weight)
  Source of validation: Community testimony  ·  last verified 2026-05-30
```

- The stacked bar visualises **tier composition**, making the §2-tension-1 resolution legible: a reader sees at a glance whether depth came from one trusted reviewer or a swarm of anons.
- Each contribution row may carry an *optional* `by_pseudonym` (per-passage display id only) — but the breakdown is **by tier**, not a roster of people, and never links across passages (A3 owns the no-relink guarantee). Default attribution is the **role/tier label**, matching APCG §5.5 ("Attribution uses role labels... Individual pseudonym attribution is opt-in").
- A short plain-language gloss accompanies the number: *"Depth weights validations by how hard the contributor's identity is to forge, so a few accountable reviews count for more than many anonymous ones — and no one's identity is linked across passages."* (plain-language supports SC 3.1.5 and APCG's Accessibility dimension §5.2.)

### 3.3 The four depth states, visually (BRIEF mandate: depth 0 / low / mid / high)

| State | Depth | Compact badge | Overlay (Pillar A) | Reader takeaway |
|---|---|---|---|---|
| **Depth 0** | `0.0` | `… Unreviewed` (muted) | faint / near-transparent + dotted hatch | "Starting content; no community scrutiny yet" (APCG Draft) |
| **Low** | `~0.05–0.3` | `◌ Emerging · 0.30` (ochre) | light fill | "A few low-assurance signals; early" |
| **Mid** | `~0.5–1.4` | `◐ Reviewed · 0.85` (teal) | medium fill | "Under active community review" |
| **High** | `≥1.5` | `✔ Well-validated · 2.10` (green) | solid fill + check pattern | "Strong current community standing (not final)" |

Depth 0 is **honest, not punitive** — it shows muted/"Unreviewed", never red/error styling. Red (`--drift/--fail`) stays reserved for the *source-hash* verification axis (hash mismatch / source drift), which is a genuine problem state; "nobody has validated yet" is not a problem, it is the WIP default (APCG §1, G9). This separation is why the two badges must not share a status field.

---

## Finding 4 — `enrichment.verification` schema shape (additive, spec-safe; A5 coordination point)

**Spec-safety (BRIEF §3 tension-3, CLAUDE.md BLOCKING).** All participatory data lives under VCITE `enrichment.*`. Confirmed by reading `schema/vcite.schema.json`: the `Enrichment` `$def` is `"additionalProperties": true` (verified — it lists `scite_*`, `openalex_id`, etc. then allows extension). Adding new keys is **additive and 0.x-legal**: no hash change, no field removal/rename, no `captured_by` change. The hash covers Source/Target fields, **not** enrichment, so depth data can mutate freely as validations accrue without ever invalidating a citation's hash.

### 4.1 NAMING COLLISION — must resolve with A5 (do not silently overload)

The renderer **already uses `enrichment.verification`** for the *source-hash* axis: `_verification_enrichment()` (renderer.py L384) reads `enrichment["verification"]` expecting `{status, checked_at, match_type, source_hash_valid, source_checked_url, warnings, ...}` mapped through `_VERIFY_LABELS`. **The BRIEF §charge proposes putting assurance/depth data under `enrichment.verification` too — these are different axes and must not clobber each other.**

**Recommended resolution (coordinate field names with A5 — BRIEF §charge item 4):** put the assurance model under a **distinct sibling key** rather than inside the hash-verification object:

```jsonc
"enrichment": {
  // EXISTING — source-hash verification axis (renderer _verification_badge). UNCHANGED.
  "verification": { "status": "verified", "checked_at": "...", "source_hash_valid": true, ... },

  // NEW — human-assurance validation axis (Pillar B). ADDITIVE.
  "validation": {
    "source_of_validation": "community_testimony",   // enum, Finding 1.1 (7 values incl. ai_assisted)
    "depth": 1.35,                                     // raw weighted sum (Finding 2.2)
    "depth_tier": "well-validated",                    // derived label (Finding 2.3c) — cached for renderers
    "intensity": 0.74,                                 // normalized 0–1 for Pillar-A overlay (Finding 2.4)
    "contributions": [
      { "tier": "reputation-bearing", "weight": 1.0,  "at": "2026-05-12T...Z", "by_passage_pseudonym": "SteadyLantern" },
      { "tier": "pseudonymous",       "weight": 0.10, "at": "2026-05-20T...Z", "by_passage_pseudonym": "QuietBridge" },
      { "tier": "anonymous",          "weight": 0.01, "at": "2026-05-22T...Z" },
      { "tier": "ai-assisted",        "weight": 0.0,  "at": "2026-05-10T...Z", "by": "model" }
    ],
    "last_verified": "2026-05-30T...Z"
  }
}
```

**Two naming options for A5 to choose (≥2 w/ tradeoffs):**
- **Option A — separate key `enrichment.validation` (RECOMMENDED):** zero risk of clobbering the existing source-hash `verification` object; clean axis separation; the renderer adds a parallel `_validation_badge()`/`_assurance_enrichment()`. Tradeoff: the BRIEF text says "`enrichment.verification` shape," so this is a deliberate deviation A5 must sign off — but it is the spec-*safe* reading of the BRIEF's intent.
- **Option B — nest under `enrichment.verification.assurance`:** keeps everything under one `verification` key as the BRIEF's literal wording suggests. Tradeoff: requires the existing `_verification_enrichment()` to ignore the new sub-key (it already does — it only reads known fields), but risks future code treating `verification` as one thing; muddier axis story. Safe but less clean.

Either way the **fields the BRIEF enumerated are all present**: `source_of_validation`, `depth`, `contributions:[{tier, weight, at, by_pseudonym?, by_passage_pseudonym}]`, `last_verified`. I add `depth_tier` + `intensity` as **derived caches** so renderers (and Pillar A) don't recompute the curve — they are recomputable from `contributions`, so they're advisory, not source-of-truth.

### 4.2 Field semantics + per-passage-pseudonymity guard (coordinate w/ A3)

- `by_passage_pseudonym` is the **per-passage display identity** (A3's no-relink requirement) — the same human appears under *different* display ids on different passages, so this field is **scoped to the passage** and MUST NOT be a stable cross-passage key. `by_pseudonym` (optional, the BRIEF's name) is the opt-in attribution (APCG §5.5). I recommend A5 standardise on **`by_passage_pseudonym`** as the displayed field and treat any global identifier as A3's internal concern, never serialized into enrichment.
- `tier` (not raw weight) is the source of truth; `weight` is the resolved value at validation time (so a later reputation-system change re-resolves cleanly — BRIEF §3 forward-compat: reputation modulates the within-tier weight of `reputation-bearing`, nothing else).
- `depth = Σ contributions[].weight`. A validator (Python ref impl + JS) SHOULD assert this equality; the test-suite gains a vector (coordinate w/ A5 / interop gate, CLAUDE.md rule 2).

### 4.3 Pillar-A handoff contract (one number)

Pillar A consumes exactly **`enrichment.validation.intensity`** (0–1) for overlay opacity and **`depth_tier`** for the pattern/text cue. That is the entire coupling surface between Pillar B and Pillar A — deliberately minimal, so A1's overlay and this badge can be built/tested independently.

---

## Finding 5 — ANTI-GAMIFICATION (mandatory; beneficiary test + overjustification + guards)

This is the load-bearing safety section (BRIEF tension #2, §5 framework floor). The claim to defend: **this badge is epistemic content-status, NOT a contributor trophy/score-to-chase.**

### 5.1 The beneficiary test, applied (BRIEF §5 / FRAMEWORK bright line)

> *"Who benefits if the user complies?"* — user → scaffolding (OK); platform/other-metric → manipulation (FORBIDDEN).

| Design element | Who benefits from a higher number? | Verdict |
|---|---|---|
| Depth/tier shown **on the passage** (content-status) | the **reader** (knows how scrutinised the claim is) and the **content's epistemic honesty** | **scaffolding** ✓ |
| Depth/tier shown **on a person's profile** as accumulated points | the **person's standing** → a score to chase | **forbidden** ✗ — never built |
| Leaderboard / ranking of contributors by depth contributed | competition / platform engagement metric | **forbidden** ✗ |
| "You raised this passage to Well-validated!" celebratory toast | dopamine loop tied to the *act*, not the reader's understanding | **forbidden** ✗ |
| A reader seeing tier improve as a passage matures | reader's calibrated trust in evolving content | **scaffolding** ✓ |

The dividing line is **locus of benefit**: depth attached to *text* informs a reader; the identical number attached to a *person* becomes a trophy. The badge spec therefore makes depth a **property of the passage only**.

### 5.2 The overjustification risk, addressed explicitly (BRIEF §charge item 5)

The risk: if validating becomes a way to *score points*, the extrinsic score crowds out the intrinsic motive (contributing because the content matters to your community). This is the **overjustification / undermining effect** — empirically robust: Deci, Koestner & Ryan (1999) meta-analysis of **128 controlled experiments** found tangible, expected, performance-contingent rewards **significantly undermine intrinsic motivation** for already-valued tasks (Tier-5 foundational, *Psychological Bulletin*); origin Lepper, Greene & Nisbett (1973), the children-drawing study (T5).

**The operative distinction — and our escape hatch — is informational vs. controlling (Deci/Ryan 1999, read at source):** a signal experienced as *informational* (positive competence feedback) can *support* intrinsic motivation; one experienced as *controlling* (a reward that drives behaviour) undermines it.

- **Depth-as-content-status is informational, not controlling.** It tells the *reader* about the *claim*; it is not a payout to the validator. It carries no streak, no unlock, no variable-ratio schedule. The validator's reward (if any) is the intrinsic one APCG already centers: "verification is itself the strategy" (APCG §2.4 Phase 1 — participation *is* the mission, not a means to a badge).
- **Therefore the badge does not trip the undermining effect** *as long as* it never becomes a personal, contingent, chase-able reward. Every forbidden item in 5.1 is forbidden precisely because it would convert the informational signal into a controlling one. This is the mechanism behind BRIEF tension #2's bright line, not just an assertion of it.

### 5.3 Recommended guards (hard invariants for the GeoPulse build)

1. **Depth attaches to the passage, never to a person.** No profile aggregates "total depth contributed." No per-pseudonym contribution count is queryable or displayed. (Enforces 5.1.)
2. **No ranking, no leaderboard, no comparison.** Passages are never sorted by depth in a way that frames "winning"; contributors are never ranked. (BRIEF §5 forbidden list; PVEST §8 "no leaderboards".)
3. **No celebratory/variable-ratio feedback for the act of validating.** A passage's tier may change quietly; the system does not fire dopamine-loop rewards at the validator. (Avoids the controlling-reward trap, 5.2.)
4. **Per-passage pseudonymity makes a personal score structurally impossible.** Because display ids don't relink across passages (A3), there is no stable subject to accumulate a score onto. The privacy requirement and the anti-trophy requirement *reinforce* each other — pseudonymity is itself an anti-gamification guard.
5. **Depth 0 is shown as neutral "Unreviewed," never as failure/red.** No shame framing (PVEST §8; BRIEF §5 "no deficit framing"). The absence of validation is the honest WIP default (APCG G9), not a penalty.
6. **"Not right now" / non-participation carries zero penalty** and never decays a passage's standing as retaliation (PVEST §8 no-decay-on-absence). Age-based staleness (APCG §5.3) is a *content* signal, not a *person* signal.
7. **AI never carries weight and is labelled as advisory** (Finding 1 / APCG §6) — prevents laundering automated volume into apparent depth.

### 5.4 Borrowed-pattern failure modes (BRIEF §8 discipline: name what each does well AND how it fails)

| Borrowed pattern | Does well | Documented failure mode (cited) | Our mitigation |
|---|---|---|---|
| **Community Notes / Birdwatch bridging** (X) | cross-perspective agreement resists echo-chamber validation; open algorithm | **Coverage/speed:** only **13.55%** of posts with notes ever got a "helpful" note; **87.7%** stuck in "Needs More Ratings"; median ~**15h** (mean 26h) to visibility, by which time a post reached ~80% of its audience; in the 2024 US election **74% of accurate notes were never shown** (*Borenstein et al. / "From Birdwatch to Community Notes," 2025*, arXiv 2510.09585, T4). **Gameability:** one bot authored **33,186 notes**, inflating a domain to 4th-most-cited (same source); and Community Notes is "vulnerable to rater bias and manipulation" (arXiv 2511.02615, T3 preprint). | We do **not** gate visibility on cross-perspective consensus — APCG §3.7/G1 keeps all contributions **visible immediately**; depth is *additive metadata*, so a passage is never *hidden* awaiting a bridging quorum. Bridging informs the *community-engagement* sub-signal (APCG §5.1) but never blocks display. Bot-flooding is bounded by the weight ladder (Finding 2.2) + behavioral-diversity monitoring (APCG §4.5). |
| **Stack Overflow reputation** | durable quality signal; self-policing | reputation becomes a **status game**; rewards volume; newcomer chill | Reputation modulates only *within-tier* weight of reputation-bearing contributions (BRIEF §3), is **never displayed as a personal score on content**, and never gates participation (APCG: no permanent bans, Contributor tier always open). |
| **Content Credentials / C2PA** (provenance pin) | compact presence+status indicator → progressive disclosure; honest provenance incl. AI | provenance ≠ truth (a signed claim can still be false); UX can imply "verified = true" (*World Privacy Forum 2024 review*, T3) | We label the **axis precisely** ("validation depth," "source of validation") and never conflate it with truth; the source-hash axis stays separate; "Well-validated" explicitly = *current community standing*, not *true/final*. |
| **Wikipedia edit-history / talk** | transparent, immutable provenance of changes | "reliable source" gatekeeping privileges institutional knowledge (APCG §4.3 critique) | Source axis treats community testimony as a **peer** source (Finding 1.2), not a discounted one. |

---

## Options + Tradeoffs (consolidated — the decisions DESIGN.md must make)

| # | Decision | Options | Recommendation |
|---|---|---|---|
| O1 | **Depth display surface** | (a) raw float / (b) normalized 0–1 / (c) tiered labels | **(c) primary** + (b) internal-for-overlay + (a) in expanded breakdown (Finding 2.3). Lowest gamification optics, WCAG-cleanest, aligns w/ APCG §5.1 vocabulary. |
| O2 | **Weight-ladder spacing** | 10× geometric (0.01/0.1/1.0) vs steeper (e.g. 0.001 anon) | **10×** default; expose anon weight as community-tunable knob (Finding 2.1). |
| O3 | **Depth→intensity curve** | saturating exp `1−e^(−d/D*)` vs linear-cap vs log | **saturating exp, D*=1.0** — first validation visible, anon flood asymptotes (Finding 2.4). |
| O4 | **Schema key** | `enrichment.validation` (new sibling) vs `enrichment.verification.assurance` (nested) | **separate sibling `enrichment.validation`** — avoids clobbering existing source-hash `verification` object (Finding 4.1). A5 signs off. |
| O5 | **Source axis ordering** | ranked vs unordered peer set | **unordered peer set** — APCG §4.3 forbids ranking community testimony below institutional (Finding 1.2). |

## Open questions (for DESIGN.md / A5 / A6 / community board)

1. **Tier thresholds (0.5 / 1.5) and `D*`=1.0 are calibration defaults, not validated against real participation data.** They *should* be community-board-tunable (mirrors APCG §10.1 open Q1/Q7). Severity: **MODERATE** (unverified-by-data; reasonable by construction).
2. **Schema-key deviation from the BRIEF's literal "`enrichment.verification` shape."** I recommend `enrichment.validation` for spec-safety; needs A5 + owner sign-off (Finding 4.1).
3. **Does showing the depth *float* at all (even in expanded view) reintroduce score-optics?** Pre-mortem candidate for the T/S review — arguable that even an expandable number invites chasing. Defensible (it's on the passage, not a person) but worth the adversarial test.
4. **Reputation-bearing flat-1.0-until-reputation-lands** means today every Reviewer counts equally — fine for launch, but the "Well-validated" threshold (1.5) is then reachable by ~2 Reviewers + a few pseudonyms; is that the intended bar? (Coordinate w/ A3 identity tiers.)
5. **AAVE/vernacular + AI labelling interaction:** APCG §6.3 suppresses AI framing-analysis on testimony; ensure the "AI-assisted" *source label* is never auto-applied to community testimony in a way that implies the testimony was machine-mediated. (A6 audit lens.)

## Sources (read at source; tier-noted)

1. **W3C, *WCAG 2.1*, SC 1.4.1 Use of Color** — colour never the sole means of conveying info. T5 (standards-body normative). https://w3c.github.io/wcag/understanding/use-of-color.html
2. **W3C, *WCAG 2.1*, SC 1.4.3 Contrast (Minimum)** — ≥4.5:1 text contrast. T5. https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
3. **W3C, *WCAG 2.1*, SC 1.4.11 Non-text Contrast** — ≥3:1 for UI components/graphical objects (badge container, icons, states). T5. https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html
4. **Fogg, B.J. (2003), *Prominence-Interpretation Theory* (Stanford Web Credibility Project)** — users judge credibility by noticing prominent elements then interpreting them; a bare number gets interpreted. T4. https://credibility.stanford.edu/pdf/PITheory.pdf
5. **Metzger, M. & Flanagin, A. (2013), "Credibility and trust of information in online environments," *J. of Pragmatics*** — heuristic/cognitive-heuristic credibility evaluation; visual trust signals. T4. https://flanagin.faculty.comm.ucsb.edu/CV/Metzger&Flanagin,2013(JoP).pdf
6. **Deci, E., Koestner, R. & Ryan, R. (1999), meta-analysis (128 experiments), *Psychological Bulletin*** — tangible/expected/contingent rewards undermine intrinsic motivation; informational-vs-controlling distinction. T5 foundational. https://journals.sagepub.com/doi/10.3102/00346543071001001 (reconsidered: 2001 *Rev. Educ. Res.*)
7. **Lepper, M., Greene, D. & Nisbett, R. (1973), overjustification (children-drawing study)** — expected extrinsic reward reduced intrinsic motivation. T5 foundational (via Wikipedia overview, cross-checked). https://en.wikipedia.org/wiki/Overjustification_effect
8. **"From Birdwatch to Community Notes: four years of community-based content moderation" (2025), arXiv:2510.09585** — coverage 13.55% helpful / 87.7% stuck; ~15h median (26h mean) to visibility; 74% of accurate 2024-election notes never shown; bot authored 33,186 notes. T4 (peer-style empirical). https://arxiv.org/html/2510.09585v1
9. **"Community Notes are Vulnerable to Rater Bias and Manipulation" (2025), arXiv:2511.02615** — bridging gameability/rater-bias failure mode. T3 (preprint; corroborates #8). https://arxiv.org/pdf/2511.02615
10. **Douceur, J. (2002), "The Sybil Attack," IPTPS** — without a trusted identity authority, one entity can forge unlimited pseudonymous identities → weight must scale with identity cost, not headcount (justifies the ladder). T5 foundational. https://www.microsoft.com/en-us/research/publication/the-sybil-attack/
11. **C2PA, *User Experience Guidance for Implementers* (Content Credentials, 2.2)** — compact presence+status indicator (the "CR" pin) → four-tier progressive disclosure; honest provenance incl. AI. T4 (standards-body). https://spec.c2pa.org/specifications/specifications/2.2/ux/UX_Recommendations.html
12. **World Privacy Forum (2024), "Privacy, Identity and Trust in C2PA"** — provenance ≠ truth; UX can over-imply "verified = true." T3. https://worldprivacyforum.org/posts/privacy-identity-and-trust-in-c2pa/
13. **Costanza-Chock, S. (2020), *Design Justice*, MIT Press** — center the margins; do not encode the dominant epistemic hierarchy as a scoring default. T5 foundational. (Per BRIEF §4/§7.)
14. **APCG — PARTICIPATORY_GOVERNANCE_DESIGN.md §4.3 / §5.1 / §6** (primary source) — Source Authority Framework; trust tiers; AI-in-the-loop. Internal primary.

> **Source-floor check (BRIEF §7, A2 = design agent ≥6 trusted):** 14 sources; includes 3 WCAG colour/contrast SCs (#1–3), 2 credibility/trust-signal works (#4–5), Community Notes bridging **with** failure modes (#8–9), the overjustification pair (#6–7), Sybil foundation (#10), provenance-UX precedent + its critique (#11–12), and the design-justice foundation (#13). Floor exceeded; all load-bearing claims read at source, not title-matched.
