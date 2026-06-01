# Engagement Brief — VCITE → IDEP/GeoPulse Participatory Annotation Layer

**Read this first.** It is the shared contract for every agent on team `vcite-geopulse-participation`.
Author/owner: Chris Graziul / IDEP. **VCITE is IDEP property — never attribute to University of Chicago.**

> Plan of record: `~/.claude/plans/bubbly-exploring-rain.md`. This brief restates the parts agents need.

---

## 0. The pivot (why this exists)

VCITE (passage-level, SHA-256-verifiable citations) may or may not succeed as a public *standard*. This
engagement adapts it into the **data primitive** under IDEP/GeoPulse's **participatory self-organization
feature layer**. The reference UX is the Hugging Face Space `society-ethics/annotated-encyclical` — a
read-only curated annotation reader. We replicate that UX in **GeoPulse branding** and **extend it into a
participatory system** with three pillars (below), governed by GeoPulse's already-designed **APCG** model.

**Deliverable = a validated design/architecture/research package + a static prototype. This is a handoff to
GeoPulse**; the production build happens later in GeoPulse under its worktree + screenshot + WCAG gates.
Do **not** write React or production app code. The static prototype is HTML/CSS/JS via VCITE's renderer.

---

## 1. The three pillars (target design)

- **Pillar A — Annotation shell + toggleable validation layer (GeoPulse-branded).** HF shell pattern
  (inline highlight + superscript → side drawer; left ToC + scroll-spy), re-skinned to GeoPulse tokens.
  **Validation is a toggle-on/off overlay**: a passage's visual **intensity/opacity ∝ its weighted
  validation depth** (faint = depth 0; solid = high). Accessibility: never opacity/colour alone — always
  pair with the badge + a text/pattern cue (WCAG 2.1 AA, esp. 1.4.1 use-of-colour, 1.4.3 contrast).
- **Pillar B — Assurance-weighted validation badge.** Two axes:
  - *Source-of-validation* (who/what validated): AI-assisted · community testimony · peer-reviewed ·
    government · journalism · organizational · practitioner (from APCG §4.3 Source Authority Framework).
  - *Depth-of-validation*: an **assurance-weighted sum starting at 0**. See the weight ladder in §3.
- **Pillar C — Reader-selected passages + per-passage participatory layer.** Readers **select any logical
  passage** to comment/validate; a selection becomes a **VCITE target** (`text_exact` + `text_before/after`
  + `hash` + offsets). That unit anchors a **pseudonymous forum** (comment/discuss, propose revision,
  **accepted-revision history** dropdown) and **selection → suggest-source / comment**. Governance follows
  APCG sociocratic consent + source authority + the PVEST socioemotional floor.

---

## 2. The three tensions (resolve, do not paper over)

1. **Per-passage pseudonymity vs. reputation/Sybil-resistance — RESOLVED by graduated assurance-weighted
   validation (owner steer; see §3).** Per-passage pseudonymity is a **hard requirement**. Identity-
   assurance tier sets a validation's *weight*, so low-assurance input is included but can't dominate, and
   per-passage display identities never relink across passages.
2. **"Badges" + "incentivize micro-contributions" vs. the framework's bright line.** Badges are **epistemic
   status on the content**, never contributor trophies. "Incentivize" = *scaffold capacity, lower friction,
   make value legible* — filtered through the **beneficiary test** ("who benefits if the user complies?":
   user → scaffolding OK; platform metrics → manipulation, FORBIDDEN). Forbidden: streaks, leaderboards,
   variable-ratio rewards, guilt, friction-padded exit. This line is non-negotiable.
3. **Spec safety.** All participatory data lives under VCITE `enrichment.*` (additive, optional;
   `Enrichment` is `additionalProperties: true`). **No hash change, no field removal/rename.** Honors the
   FROZEN BLOCKING rules in `CLAUDE.md`.

---

## 3. The assurance-weighted validation model (canonical — all agents use this)

- Every passage starts at **depth = 0**. `depth(passage) = Σ weight(contribution)` over **human**
  validations only.
- **Weight ladder (initial defaults; calibration is a design question for A2/A3):**
  | Contributor type | Weight | Note |
  |---|---|---|
  | AI / model | **0** | AI never carries governance weight ("humans decide, models do legwork", APCG §1, §6). |
  | Anonymous human | **≈0.01** | Inclusive on-ramp; Sybil-cheap, so near-zero weight. |
  | Pseudonymous, no reputation | **≈0.1** | Per-passage pseudonym, no accrued reputation. |
  | Reputation-bearing | **up to 1.0** | Flat 1.0 until the reputation system lands; reputation-scaled after. |
- The badge (Pillar B) shows the depth score **+ a breakdown by tier**; the layer overlay (Pillar A) maps
  visual intensity to (normalized) depth.
- **Forward-compatibility:** when GeoPulse's reputation scoring lands, it modulates the within-tier weight
  of "reputation-bearing" contributions; nothing else in the model changes.

---

## 4. Primary sources (read the ones relevant to your slice; cite them)

| Source | Path / URL |
|---|---|
| Reference UX (HF Space) | `https://huggingface.co/spaces/society-ethics/annotated-encyclical` (raw files at `/raw/main/template.html`, `/raw/main/build.py`, `/raw/main/README.md`, `/raw/main/CONTRIBUTING.md`) |
| **APCG governance design** | `/home/cgraziul/GeoPulse/docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md` |
| **Community-governance framework** (bright line, PVEST, invariant) | `/home/cgraziul/GeoPulse/.claude/research/community-governance-framework/FRAMEWORK.md` (+ `research/05-socioemotional.md`, `research/04-pluralism-cultural.md`, `research/03-self-organization.md`) |
| GeoPulse design system / tokens | `/home/cgraziul/GeoPulse/` — find `DESIGN_SYSTEM.md` / Tailwind config; tokens: idep-primary `#1A3A52`, idep-accent `#C4622D`, idep-cream `#F4ECD8`; Fraunces (headings) / Lexend (body) / IBM Plex Mono; trust colors verified=green, community=teal, pending=ochre, official=navy |
| VCITE spec + schema | `/home/cgraziul/vcite/SPEC.md`, `/home/cgraziul/vcite/schema/vcite.schema.json` (Source/Target/Relation/Enrichment `$defs`; L1/L2/L3) |
| **VCITE renderer (reuse, don't rebuild)** | `/home/cgraziul/vcite/tools/renderer.py` — `render_enhanced_html`, `build_evidence_panel`, `_verification_badge`, `_strain_badge`, `_verification_enrichment`; templates `tools/templates/{panel.html,vcite.css,vcite.js}` (CSS classes `.vcite-mark`, `.vcite-badge`, `.vcite-panel.open`, `.vcite-verify--{ok,info,warn,drift,fail,muted}`) |
| VCITE selection→target tooling | `/home/cgraziul/vcite/tools/enhance.py`, `tools/fragment_url.py`, `tools/hashdb.py`, `tools/verify.py`, `tools/enrich.py` |
| ResearchOr standards | `/home/cgraziul/ResearchOr/.claude/agents/RESEARCH_AGENT_STANDARDS.md`; `.claude/standards/COUNCIL_ANTI_SYCOPHANCY_PROTOCOL.md`, `ANTI_SYCOPHANCY_2ND_ORDER.md` |

---

## 5. Standards in force for every agent (ResearchOr-compliant)

- **Persistence (BLOCKING).** Write your output file header + first finding **within your first 5 tool
  calls**; **append** each finding immediately; do **not** accumulate in context. Your return message is a
  **≤500-token summary** referencing your output file path.
- **Citations + verification.** Every factual/empirical claim carries `(Author, Year)` + a source-tier
  note. Prefer Tier 4–5 (systematic reviews, foundational, peer-reviewed). **Meet the source floors in §7.**
  For any load-bearing claim, confirm the cited source *actually supports the claim* — read the relevant
  passage, do not pattern-match a title (the reference UX's whole ethos is *verify every link resolves and
  the metadata is correct*). Unverified-but-cited ≠ verified.
- **Negative claims (§13 triangulation).** For any "X does not exist / is missing" claim: enumerate where
  you looked, show the null results, and give a positive-case probe ("if X existed it would look like Y in
  Z; checked, not there").
- **Anti-sycophancy.** 1st-order: do not tell the owner what he wants to hear — surface real problems with
  his asks. 2nd-order: do not manufacture problems to look rigorous; **"Nothing to report" is valid**; cap
  **unverified** severities at **MODERATE**. Write a one-paragraph **independent pre-assessment** at the top
  of your file *before* reading peers' deliverables.
- **Framework floor.** Run every incentive/engagement/forum mechanism through the **beneficiary test**;
  label each `scaffolding` or `forbidden`. Respect PVEST (caps, "not right now" zero-penalty, no-decay-on-
  absence, no leaderboards). WCAG 2.1 AA on all UI.
- **No deficit framing.** Avoid "lack/fail/unable/deficit" framing for communities; strengths-based language.
- **Converge on options + tradeoffs.** Where a real choice exists, give **≥2 options with explicit
  tradeoffs**, each cited — not a single asserted answer.

---

## 6. Deliverable map

| File | Owner | Contents |
|---|---|---|
| `research/A1-ux-shell.md` | A1 | HF→GeoPulse shell, drawer+ToC, validation-layer overlay, reader-selection UX, a11y; renderer.py reuse/extension plan |
| `research/A2-badges.md` | A2 | Assurance-weighted badge (source axis × weighted depth), tier breakdown, layer-intensity mapping, `enrichment.verification` shape |
| `research/A3-identity-forum.md` | A3 | Graduated identity-assurance model, per-passage display (no relink), forum + revision-history UX + governance |
| `research/A4-participation-research.md` | A4 | Deep research on interaction satisfaction + micro-contribution scaffolding; every mechanism beneficiary-tested |
| `research/A5-integration.md` | A5 | VCITE↔APCG/GeoPulse spine: selection→VCITE target, enrichment schema for depth/discussion/revisions, build sequence, reuse map |
| `research/A6-audit.md` | A6 | Anti-sycophancy (1st/2nd) + floor/PVEST/design-justice/WCAG/spec-safety audit of A1–A5; **verify a sample of each deliverable's load-bearing citations** (does the source support the claim?); evaluate the design from the framework's own build-gate lenses (**5 audience ASAs**: community-member, student-learner, researcher-practitioner, advocate-organizer, user-with-disability + a **data-ethics/safety steward**) |
| `DESIGN.md` | orchestrator | Integrated design w/ options+tradeoffs per tension |
| `review/teacher-student-summary.md` | T/S pair | **Adversarial pre-mortem** of DESIGN.md (student tries to *kill* it: how does it fail / get rejected by GeoPulse / breach the floor / fail the §6 empty-room kill-test?); teacher defends/refines + web-verifies named systems; severity-rated, evidence-backed findings + a kill/keep verdict |
| `review/validation-report.md` | orchestrator | Claims validated against primary sources |
| `HANDOFF.md` | orchestrator | Handoff to GeoPulse |

---

## 7. Research sufficiency bar (read before you start — this is the convergence floor)

- **A4 (participation/incentive — the riskiest pillar): ≥15 trusted sources**, with ≥2 Tier-5 foundational,
  ≥6 Tier-4+, ≥3 from the last ~3 years, and **four mandatory lenses** (cite within each):
  1. *Empirical HCI/CSCW on participation* — e.g. Nielsen 90-9-1 (2006); Preece & Shneiderman reader-to-leader (2009); Kraut & Resnick, *Building Successful Online Communities* (2012).
  2. *Motivation psychology* — Deci & Ryan Self-Determination Theory; intrinsic vs extrinsic; the overjustification effect (extrinsic rewards can crowd out intrinsic motivation — directly relevant to "incentives").
  3. *Commons / peer production* — Ostrom (1990); Benkler (2006); sociocracy / consent.
  4. *Design-justice & dark-patterns critique of engagement* — Costanza-Chock (2020); dark-patterns literature (e.g. Gray et al. 2018; Mathur et al. 2019). Use this lens to **stress your own recommendations**.
  Every proposed mechanism gets a `scaffolding | forbidden` tag via the beneficiary test, with the reason.
- **A1 / A2 / A3 / A5 (design): ≥6 trusted sources each**, grounding UX/identity/architecture claims
  (cite specific WCAG SC numbers; W3C Web Annotation Data Model; the prior art in §8; APCG/FRAMEWORK §§).
- **All agents:** "Nothing to report" beats a manufactured claim. If you cannot meet the floor for a
  sub-area, say so explicitly via §13 negative-claim triangulation — do **not** pad. The orchestrator runs
  a **convergence gate** after A6: if any tension lacks ≥2 cited options-with-tradeoffs, or a deliverable is
  under-sourced, a targeted **second-round** pass runs before synthesis. Converge, don't stop early.

## 8. Prior art to build on (don't reinvent; cite what you borrow; name each one's failure mode)

- **Passage-level annotation / discussion:** Hypothesis (`hypothes.is`, W3C-Annotation-based) · Genius /
  News Genius · Perusall · NowComment · Pundit · Google Docs / MS Word comments · PubPeer (post-publication
  peer critique) · Stack Overflow (reputation + flag/close) · Wikipedia talk pages + immutable edit history.
- **Deliberation / consent / pluralism:** Pol.is + vTaiwan · Loomio · CommunityRule / PolicyKit / Modular
  Politics (already cited in FRAMEWORK §1A).
- **Trust / provenance / bridging signals:** scite.ai smart citations (already a VCITE enrichment) ·
  Content Credentials / C2PA (provenance UX) · **Community Notes / Birdwatch** bridging-based ranking —
  highly relevant to Pillars B/C; study its bridging algorithm *and* its documented failure modes (slow
  coverage, gameability) before borrowing.
- Discipline: for every borrowed pattern, name what it does well **and** how it fails — mirroring
  FRAMEWORK.md §2.5's variation-validation (respected systems + downstream consequence + floor verdict).

---

## 9. Orchestrator decisions (live — authoritative; override literal BRIEF wording where noted)

**D1 — schema key (resolves the A2↔A5 collision). 2026-06-01.** The participatory assurance model does
**not** go under `enrichment.verification` (this overrides §1/§4's literal wording). `enrichment.verification`
is **RESERVED** for VCITE's existing *machine hash-integrity* axis (read by `renderer.py`
`_verification_enrichment` / `_verification_badge`, covered by 41 frozen tests) — leave it untouched.
- `enrichment.verification` = *machine* check — "is the quoted passage byte-exact to the source?"
  (integrity: verified / drift / fail). **UNCHANGED.**
- `enrichment.validation` = **NEW** *participatory* axis — source-of-validation + assurance-weighted depth.
  Shape (A5 finalizes): `{ source_of_validation, depth, depth_tier, intensity,
  contributions:[{tier, weight, at, by_passage_pseudonym}], last_validated }`.
- `enrichment.discussion` (forum threads) and `enrichment.revisions` (revision history) = **NEW** keys.
- Mnemonic = the standard V&V split: **verification = "built right" (byte-exact); validation = "right
  thing" (community-assured).** A5 owns canonical field shapes; A2/A3 align to A5. All keys are additive
  under `Enrichment` (`additionalProperties:true`) — no hash/frozen-field change (tension #3 honored).

**D2 — canonical enrichment schema (FLAT; reconciles A2/A3/A5 to the existing code pattern). 2026-06-01.**
A5 (integration owner, code-verified) confirmed D1 and showed the existing enrichment pattern is **flat
siblings** (`verification`, `strain`, `scite`) merged by `enrich._merge_enrichment`. So the participatory keys
are flat siblings too — **not** nested under a `participation` namespace (A3's instinct is folded in here):
- `enrichment.verification` (existing, machine hash-integrity) + `enrichment.strain` (existing) — **UNTOUCHED**.
- `enrichment.validation` (NEW) = `{ source_of_validation[], depth, depth_normalized, depth_tier{...},
  contributions:[{tier, weight, at, by_passage_pseudonym}], last_validated }`. **AI signals are NOT here** —
  they stay weight-0 in `verification`, so *AI-at-0 is structural* (no field for an AI vote to land in `contributions[]`).
- `enrichment.discussion` (NEW) = `{ thread_id, status, comment_count, open_proposals, comments[] }`.
- `enrichment.revisions` (NEW) = `{ proposed[], accepted[] }` with `supersedes_vcite_id → result_vcite_id`
  hash-chained lineage. An accepted **text** edit mints a NEW VCITE object (new hash); it NEVER mutates the
  FROZEN `target.text_exact`/`hash` (A3 + A5 agree, both code-grounded).
- Per-passage display pseudonyms appear ONLY as labels inside validation/discussion entries
  (`by_passage_pseudonym`); the private pseudonym↔key map lives in the **APCG service write-model**, never in
  VCITE enrichment (A5 hybrid read/write split + A3 architecture (a)). Supersedes D1's flat-name wording.

**D3 — depth ≠ confidence (two scores, kept distinct; synthesis aligns the vocab). 2026-06-01.** Our
assurance-weighted **depth** (Σ human weights, AI=0; A2) is NOT APCG's composite **confidence/ContentScore**
(5 signals incl. AI source-quality + age-decay → Draft/Under-Review/Verified). Keep both: the BADGE shows
human-validation depth+tier; APCG status stays the overall content-trust label. **Synthesis MUST align the
two tier vocabularies** (A2's Unreviewed/Emerging/Reviewed/Well-validated vs APCG Draft/Under-Review/Verified)
into one coherent user-facing story; A6 audits this.

**Synthesis reading list (discovered mid-flight):** GeoPulse `docs/design/VCITE_APCG_INTEGRATION.md` already
wires VCITE at case-study granularity; our reader-selection layer is its anticipated Phase-3. Position as
**complementary, not a rebuild** — validate against it in Phase 6.

**D4 — GeoPulse already SHIPS a VCITE React layer; honor anti-automation-bias sequencing. 2026-06-01
(orchestrator, verified by reading the code).** A5's "complementary, not rebuild" is confirmed and understated:
- **EXISTING / shipped (production reuse base for Pillars A/B):** `client/src/components/curriculum/VCiteBadge.tsx`
  (`VCiteVerificationBadge` = hash pending/verified/failed → maps to `enrichment.verification`;
  `VCiteRelationBadge`; `VCiteConformanceBadge`), `VCiteEvidence.tsx`, `VCiteMetadata.tsx`,
  `utils/vciteHash.ts` (+tests; browser hashing), `types/vcite.ts`. **The existing naming already encodes
  D1's split** (VCiteVerificationBadge = hash). Pillar B is a NEW sibling `VCiteValidationBadge` reading
  `enrichment.validation`.
- **DESIGN-ONLY (green-field):** the APCG identity/governance microservice (A3 triangulated correctly).
- **Prototype vs production:** the static prototype uses `vcite/tools/renderer.py` (Python; inspectable
  artifact); the HANDOFF production target is **GeoPulse React** (extend the components above). Both/and. The
  team (esp. A1) framed the shell on the Python renderer — synthesis must add the React reuse mapping.
- **HARD CONSTRAINT (APCG spec §7.3 / design §6.1) — anti-automation-bias sequencing:** the AI per-claim
  verdict/confidence MUST be hidden until a reviewer submits their own (`403 REVIEWER_ASSESSMENT_REQUIRED`).
  The forum (A3) + validation flow (A2) MUST honor this.
- **Handoff framing:** this engagement specifies GeoPulse's OWN anticipated VCITE "Phase 3"
  (`VCITE_APCG_INTEGRATION.md` §4.3: reader-contributed `{captured_by:author}` VCITE + learner-facing claim
  display) PLUS the participatory governance layer. Realization, not rebuild.
