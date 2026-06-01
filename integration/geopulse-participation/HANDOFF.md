# HANDOFF → GeoPulse: VCITE-Powered Participatory Annotation Layer

**From:** vcite session, 2026-06-01. **Owner:** Chris Graziul / IDEP. **VCITE is IDEP property.**
**Read order:** this file → `DESIGN.md` (v2) → `review/teacher-student-summary.md` → `research/A1..A6`.

> **NEXT SESSION START HERE → [§ "Next session — continue here: CDSO-governed staged opening + per-decision-type method pluralism"](#next-session--continue-here-cdso-governed-staged-opening--per-decision-type-method-pluralism) (end of file).** Owner decision this session: Option A ships the validation layer on **informational / non-police** content; opening to police content is a **separate, CDSO-controlled, staged ladder** (CDSOs decide whether/pace/rules/federated scope); decision-method is **plural by decision TYPE** (DUA vs opening-content vs operating-rules). The decision-type×method matrix + the ladder are **NET-NEW, desired-but-UNBUILT** design — **now AUTHORED as design this session** (still unbuilt) into `WRITE-LAYER-OPTIONS.md` §§9–12 + `DESIGN.md` §8 (see the ✅ EXECUTED banner below).

## What this is (lead framing)
This specifies **GeoPulse's own anticipated VCITE "Phase 3"** (`docs/design/VCITE_APCG_INTEGRATION.md` §4.3:
reader-contributed `{captured_by:author}` VCITE + learner-facing claim display), extended with a participatory
governance layer. It is **complementary to existing GeoPulse work, not a rebuild** — it builds on the *shipped*
React VCITE components and the *designed* APCG model.

## The one thing to internalize
The package has two halves with very different odds of shipping:
- **READ-ONLY half = the Phase-1 plan (ship it):** GeoPulse-skinned annotation shell + drawer + ToC +
  toggleable validation overlay (Pillar A); a two-axis validation **badge** showing source × an
  editorial/AI-derived depth-tier (Pillar B, display); and the additive, hash-inert `enrichment.*` data model
  + revision-lineage mechanism (kept dormant). Strong, spec-safe, mostly assembly.
- **Pseudonymous WRITE half = a gate-locked extension, ≈65–75% likely NOT to ship on policing data near-term:**
  community depth-accrual, the per-passage forum, revision proposals. It must clear gates it probably cannot
  clear in Phase 1 (operator-relink-map, funded moderation, a passing pre-build kill-test). **Do not build it
  first.** Honest disclosure of its status is the precondition for trust, per the framework.

This re-frame is the result of an adversarial pre-mortem whose verdict was validated against the framework's
own text (`review/validation-report.md`). The v1 framing ("mostly assembly; build all three pillars") was
wrong about which half is real.

**Reframe (2026-06-01, this session): the write half is LOAD-BEARING — read-only-only guts the goal.** The task
became *how to make the write half viable*, not whether to drop it. See **[`WRITE-LAYER-OPTIONS.md`](WRITE-LAYER-OPTIONS.md)**:
three options (**A** sequence-by-domain / **B** operator-blind crypto / **C** partner-federation), an
independent adversarial pre-mortem (`review/write-layer-premortem.md`), and a **sequenced roadmap**. Honest
validated result: the *literal* goal (open + pseudonymous + self-coordinating + policing + near-term) is **not**
a near-term ship by any single option — each relaxes one conjunct (A drops *policing*, B drops *open*, C drops
*open+self*) and all disclosed it — **but it is viable as a SEQUENCE whose first step is cheap and decisive:
run the §8.3 kill-test on a REAL policing passage** (A-discipline + C-partner-as-recruiter). On a PASS, B's
ZK-spike (G1) and C's funded partner (G2) proceed in parallel; **B is the only architecture whose end-state is
the literal goal.** "Do not build it first" still holds; **"run the kill-test first"** is the new actionable.
Deepest open problem = the **B↔C conflict** (funded moderation must *read* content; operator-blindness must
*not persist* a readable record) — undesigned; candidate = transient-readable / challenge-before-disclosure.

## What GeoPulse should do next (in order)
1. **Ship the read-only layer (React).** Reuse map — production target is your *shipped* components, not the
   Python renderer (which is the prototype only):
   | Need | Reuse (shipped) | New |
   |---|---|---|
   | Hash / selector | `client/src/utils/vciteHash.ts`, `types/vcite.ts` | selection→target read-side handler |
   | Evidence drawer | `VCiteEvidence.tsx`, `VCiteMetadata.tsx` | sliding-drawer + ToC + scroll-spy + GeoPulse skin |
   | Hash-integrity badge | `VCiteVerificationBadge` (pending/verified/failed) | **leave untouched** |
   | Validation badge (Pillar B) | — | **NEW sibling `VCiteValidationBadge`** reading `enrichment.validation` (never modify the hash-axis badge) |
   | Overlay | — | toggle; intensity ∝ depth, **redundantly coded** (underline-weight + badge + text; never opacity/colour alone — WCAG 1.4.1/1.4.11) |
2. **VCITE `captured_by` schema bug — FIXED (2026-06-01, this session; no GeoPulse action needed).**
   `schema/vcite.schema.json:35` enum now reads `["author","tool","model"]`, matching SPEC §4.1 (FROZEN) +
   `models.py` + `vcite.ts:25`. A regression vector (OV1, `captured_by:"tool"`, `test-suite/vectors.yaml:248`)
   + a JSON-Schema-conformance test suite (`implementations/python/tests/test_schema_conformance.py`) were
   added; Python impl (69) + tools (171) + JS (75) suites green. **No SemVer bump** (the schema was the lone
   outlier vs an already-frozen value). The tool-minted revision path (T2/T4) is no longer blocked on this.
3. **If/when the write layer is pursued (it is load-bearing — see the Reframe above):** the path is the
   **sequenced roadmap in [`WRITE-LAYER-OPTIONS.md`](WRITE-LAYER-OPTIONS.md) §6.** First step (cheap, decisive):
   run the **§8.3 concierge empty-room kill-test on a REAL policing passage** — pre-registered 4 ops-defs, no
   deployed write path; **null → ship read-only and stop** (the framework's own directed outcome, not failure).
   On a PASS, satisfy §8.1–8.5 via **B** (operator-blind (b) — the only G1-honest architecture) + **C** (funded
   partner — G2), reconciling the **B↔C content-readability conflict** before any open policing write.

## Owner decisions outstanding (`DESIGN.md` §10)
- Operator-in-threat-boundary for policing data → effectively forces (b)-or-read-only-permanent. Confirm.
- ~~Whether to pursue the write half at all~~ → **DECIDED (2026-06-01): the write half is load-bearing; pursue
  it.** The remaining decision is **which conjunct to relax while prerequisites mature** (A cold-domain / B
  co-sign-gated / C mediated) and **when to run the Phase-0 policing kill-test** (`WRITE-LAYER-OPTIONS.md` §6).
- §3 Sybil-fix choice; depth carry-over on revision; calibration knobs (community board).
- **Community partnership (owner-led):** approach **Invisible Institute + a South Side partner *jointly*** about
  a *potential* community partnership. Keep this **exploratory** — the Phase-0 role is a light kill-test
  recruiter/host, NOT a committed funded-moderation MOU (that heavy role is Phase-1+ and must not precede a
  kill-test PASS — cart-before-horse). Approaching **two** orgs jointly is well-aligned: it seeds the
  ≥2-independent-org structure C needs for G7 route-around + a non-colluding-threshold G1 posture. See
  `WRITE-LAYER-OPTIONS.md` §6 ("On partners — avoiding cart-before-horse").

## Deliverable index (all under `integration/geopulse-participation/`)
- **`WRITE-LAYER-OPTIONS.md` — the write-layer viability synthesis (3 options + recommendation; START HERE for the write half).**
- `DESIGN.md` (v2) — the integrated design (§4 identity, §8 gate conditions now point to WRITE-LAYER-OPTIONS.md). `BRIEF.md` §9 — decisions D1–D4.
- `research/A1..A6` — UX shell / badge / identity+forum / participation research / integration spine / audit.
- `research/OPT-A-domain-sequencing.md`, `OPT-B-operator-blind-crypto.md`, `OPT-C-partner-federation.md` — the three options, fully developed (mechanism, gate-by-gate, tiered sources, verification logs).
- `review/student-attack.md`, `review/teacher-student-summary.md`, `review/validation-report.md` — the first pre-mortem trail (read-only-first decision).
- `review/write-layer-premortem.md` — the **independent adversarial pre-mortem of A/B/C** (teacher-student; the source of the load-bearing-test, composability, and B↔C-conflict findings).
- `review/_orientation-{vcite,geopulse}-side.md` — cited orientation briefings (gate definitions + decided state; the corrected-gates yardstick lives here).
- `review/_orientation-distributed-democracy-cdso.md` — **DD lane** (this round): SPECIFIED-vs-STUB audit of the distributed-democracy decision procedure + CDSO model; confirms method-pluralism-by-decision-type and the staged-opening ladder are NET-NEW/unbuilt; programme-flagged limits (advantage-amplification, placebo-null, DARK-until-threshold, IRB wall).
- `review/_tradeoff-and-method-literature.md` — **LIT lane** (this round): tiered grounding for the quadrilemma (analogy-not-proof) + Zooko/petnames identity escape + decision-method pluralism (Ostrom/Arrow/Fishkin/PolicyKit); verify-before-publication flags (Roberts, Wikipedia-vandalism, blockchain-trilemma).
- `prototype/index.html` — runnable, self-contained read-only worked example (open in a browser).

## Status & spec-safety
All participatory data is additive under VCITE `enrichment.*` (hash-inert; no FROZEN change; revisions mint
new objects). **This session's VCITE source change (Task 1): the `captured_by` JSON-Schema enum fix +
object-vector OV1 + the schema-conformance test suite** (schema-only correction to match an already-frozen
spec value — **no SemVer bump**). Suites green: Python impl **69**, `tools/tests/` **171**, JavaScript **75**.
No GeoPulse app code was changed; the production build is GeoPulse's, under its worktree + screenshot + WCAG
gates.

---

## Next session — continue here: CDSO-governed staged opening + per-decision-type method pluralism

> **✅ EXECUTED (2026-06-01, later session).** The decision-set in §§1–8 below was authored into the deliverables:
> - **`WRITE-LAYER-OPTIONS.md` §§9–12** — A-as-posture + the CDSO-controlled staged-opening ladder (with the three per-rung gates: DARK-until-threshold · placebo-null BLOCKING · IRB wall; police-rung escalation to DUA-grade veto-protective method); the **decision-type × method-family matrix** (authored design, generalizing the shipped threshold-matrix); Zooko/petnames identity lead; programme limits; consolidated honesty caps. §§1–8 reframed in place (B/C → rung mechanisms; quadrilemma → rung-tradeoff frame).
> - **`DESIGN.md` §8** — reframe callout (8.1–8.5 = the police-content rung's conditions); **§9/§10 `captured_by` corrected to FIXED** (commit `40cd791`).
> - **Sources verified** (`review/_source-verification-2026-06-01.md`): **Roberts → T2/HIGH**; **Wikipedia graduated-trust → T3/MODERATE-HIGH**; **Buterin trilemma → T3/MODERATE-HIGH** (prior "folk-framing/no-primary" overturned). The three honesty FLAGS are carried verbatim-faithful and **not softened**.
> - **Spec-safety preserved**: no spec/schema/impl/tools changes this session (enrichment-only; hash FROZEN; revisions mint new objects); the corrected **G1–G7** yardstick (§1) is untouched.
>
> **What remains = OWNER DECISIONS only** (see "Owner decisions outstanding" above): operator-in-threat-boundary confirm; the **exploratory** Invisible Institute + South Side **joint** partner approach (Phase-0 recruiter, NOT a funded MOU); §3 Sybil-fix choice; depth carry-over on revision; calibration knobs; **branch → PR** (decided: keep iterating, open PR at session end). The §§1–8 synthesis below remains the authoritative record it was authored from.

*Synthesized 2026-06-01 from two research lanes: `review/_orientation-distributed-democracy-cdso.md` (DD) and `review/_tradeoff-and-method-literature.md` (LIT). Owner-set decision this session. Honesty caps below are load-bearing — do not soften them.*

### 1. Frame (owner decision this session)
**Option A is now a POSTURE, not a domain bet.** The participatory **validation** layer ships on **informational / non-police content**. **Opening to police content is a SEPARATE, CDSO-controlled, STAGED LADDER** — CDSOs decide *whether to climb at all*, the *pace/sequence*, the *operating-rules once open*, and the *per-CDSO/federated scope*. The distributed-democracy programme is the **governance procedure to ADOPT** for those decisions. **NEW refinement: decision-method is PLURAL by decision TYPE** — DUAs (Data Use Agreements), opening-content, and operating-rules may each use a *different* collective-choice method, and **method-selection-per-type is itself a CDSO choice** (a meta-pluralism). This reframes the write half from "which conjunct to relax" into "A-as-default-posture + a CDSO-governed escalation ladder whose rungs select methods by stakes."

### 2. NET-NEW status — what you are AUTHORING, not wiring up
**Carry these three honesty flags verbatim into WRITE-LAYER-OPTIONS.md / DESIGN.md §8. Do NOT present any of the below as existing or citable.**

- **(FLAG 1) Method-pluralism-by-decision-type + the staged-opening ladder are NET-NEW design — desired-but-UNBUILT.** DD lane confirms:
  - The programme's **decision procedure is a literal STUB** on an **unfrozen** basis: the deliberative-democracy discipline card is titled "(STUB)" and completion is BLOCKED on bib import + a collaborator (`discipline_card_deliberative_democracy.md:1`; `00_CHARTER.md:127,148,161,186`); `basis_frozen` **STAYS FALSE** (`SYNTHESIS_gateL.md:25`).
  - The **shipped CDSO is a single PRESCRIPTIVE design** — a CLT-style tripartite board + community veto, *one* `templates: ['Governance Design']`, no method selector (`StartCdso.tsx:109-111,114,574-576`). It varies **threshold/veto** by decision type (`03-CDSO-Model.md:52-58`), NOT method *family*.
  - GeoPulse already varies mechanism **by SCALE, not by decision-type** (`FRACTAL_COMMONS_MODEL.md:17`). Generalizing scale→type is in-grain but unwritten.
  - **Therefore: the decision-type × method-family matrix is a SCAFFOLD to AUTHOR.** Never cite the shipped CDSO or the programme as already providing it (DD lane §3b).

- **(FLAG 2) The "quadrilemma" is OUR construction by analogy — NO formal 4-way impossibility proof exists.** Frame strictly as: *"argued by analogy to established trilemmas — Zooko's triangle; Masnick's impossibility theorem (modeled on Arrow) / Gillespie on moderation-at-scale; Fishkin's deliberative trilemma — and to the CSS privacy↔visibility result; no 4-way theorem is claimed"* (LIT §72).

- **(FLAG 3) The decision-property→method mapping is OUR synthesis, stated by no single source.** Defensible from Ostrom (graduated/nested, principles 3/5/8) + Arrow (no universal aggregation rule) + Fishkin (deliberation↔participation tradeoff) + PolicyKit (multi-method substrate), but **not itself a citable finding** (LIT §71). Present as grounded design synthesis.

### 3. Decision-type × method-family matrix — SCAFFOLD **to author** (NOT existing/citable)
Rows = decision type; method = candidate family; driver = the decision PROPERTY selecting it. Authored as a generalization of the shipped *threshold*-matrix (`03-CDSO-Model.md:52-58`) using the *method vocabulary* in the STUB bib wishlist (`discipline_card…:18-24`). **Method-selection-per-type is itself a CDSO choice.**

| Decision type | Candidate method family | Driving property |
|---|---|---|
| **DUA** (external party uses community data) | **Veto-protective**: high-consensus + community-segment VETO / sociocratic consent (≈ shipped "consent negotiations" cell, `03-CDSO-Model.md:57`) | High stakes + **low reversibility** (shared data can't be unshared); affected community must bind |
| **Opening content for validation** (the ladder rung; esp. police→) | **Deliberative + delegated**: forum sets rung conditions, delegated execution; per-rung gate | Reversible-ish/pilotable for *informational* content; **police-content rungs inherit DUA-grade irreversibility → escalate to veto-protective** |
| **Operating rules once open** (moderation, dispute, signal-class) | **Majoritarian board vote / liquid delegation** to a working group; revisable on cadence | Reversible + iterative → fast, low-ceremony, revisit quarterly |
| **Federation / scope** (join a federation; interop) | **Consent + explicit REVOCABLE opt-in** (already specified: `CDSO_FORMATION_TOOLKIT.md:728-729`) | Sovereignty-sensitive; **exit must remain** → voluntary, never majority-imposed |
| **Calibration** (discipline/strain/score thresholds) | **Sortition panel or expert-delegated + community RATIFICATION** | Technical + low day-to-day salience → delegate to capable subset, ratify for legitimacy |

### 4. Identity lead — Zooko's triangle + CDSO-LOCAL petnames
Map the identity corner onto Zooko's triangle (Wilcox-O'Hearn 2001): **operator-blind** ≈ *decentralized*; **usable pseudonyms** ≈ *human-meaningful*; **Sybil-resistant** ≈ *secure* — you cannot maximize all three near-term (LIT §38-42). The **escape is petnames (Stiegler/Miller): drop GLOBAL human-meaningful names, keep CDSO-LOCAL trusted pseudonyms** — per-community identity scoping rather than platform-global identity. This is the literature-grounded resolution of the operator-blind / Sybil / usability tension and dovetails with the per-CDSO ladder (identity scoped to the same unit that governs opening). Cap: Zooko is a conjecture, partly defeasible — strong heuristic, not proven impossibility.

### 5. Quadrilemma as the rung-tradeoff frame (analogy, NOT proof)
Use the quadrilemma to reason about *what each rung gives up*: for sensitive (policing) content you can get any THREE of **{operator-blind, open, funded-moderated, policing-content-visible}**, not all four near-term. **This is OUR analogy (FLAG 2)** to: **Zooko's triangle** (identity), **Masnick's impossibility theorem** (moderation-at-scale, itself modeled on **Arrow**) + **Gillespie** *Custodians* ch.4, **Fishkin's deliberative trilemma** (equality/participation/deliberation), and the **CSS / "Bugs in our Pockets"** privacy↔visibility leg. Each ladder rung is a point in this space; police-content rungs are where the operator-blind ↔ visibility leg bites hardest (this is the undesigned **B↔C content-readability conflict** from the prior pre-mortem, now located on the ladder).

### 6. Limits the design MUST respect (DD lane — programme's OWN flagged risks)
1. **Advantage-amplification / Matthew effect** (strongest, most decision-relevant): a uniform participation layer **widens the absolute participation gap** because it lowers the activation threshold uniformly on unequal baselines (`DEVPSYCH.md:99`; B-10 `00_CHARTER.md:46`; SR-2 `SYNTHESIS.md:240-242`). For police content, the validators who show up may be the already-resourced — the wrong skew for contested data.
2. **Frame-restriction — a participation layer cannot self-validate** (`SYNTHESIS.md:237`, SR-1; triangulated w/ Gate-L SOC FAIL §1d): opening it is not evidence it was right to open. "Democracy works" is a coordinate-restriction artifact unless anti-democratic coordinates are full coordinates.
3. **Manufactured-signal placebo-null = a BLOCKING gate + live HALT** (`SYNTHESIS.md:184,349`; B-9 `00_CHARTER.md:45`): random/bot micro-acts must NOT yield coordination structure above chance; signal must be **referent-backed, not metric-backed** (no points/streaks as meaning). Guards against astroturfed validation pressure.
4. **Riggability / outcome-conditioned sampling** = the #1 methods risk (`00_CHARTER.md:116`; `ECON.md:23,37`): kill-switch-as-halt is "near-theatrical"; survivorship sampling manufactures agent-locus.
5. **DARK-until-threshold governance lock** (the **ladder precedent**): keep the product menu DARK until the board crosses a stated threshold (≥ functional majority of seats) AND ≥1 real CDSO operates and consents to report back (`SYNTHESIS.md:163`, BR-6; D-D `00_CHARTER.md:59`). **No opening — informational OR police — is legitimate before this.** This is the template for every rung gate.
6. **IRB wall before ANY real-human report-back** (`00_CHARTER.md:126`, Phase-4 gate): method-pluralism is being designed on a substrate that is itself pre-freeze; no real-human participation/report-back precedes IRB.

### 7. Cited literature (tiered anchors — verify-before-publication flags noted)
- **[T2] "Bugs in our Pockets"** (Abelson et al., *J. Cybersecurity* 2024; arXiv 2110.07450) — operator-blind ↔ policing-visibility leg; peer-reviewed; VERIFIED.
- **[T2] PolicyKit** (Zhang/Hugh/Bernstein, UIST 2020; arXiv 2008.04236) — one substrate, many decision methods (jury/caucus/reputation); Ostrom-inspired; VERIFIED. (Attribute true module-swap to **Modular Politics** 2021 — listing-only, cap detail at MODERATE.)
- **[T2] Arrow**, *Social Choice & Individual Values* (1951/63) — no universal aggregation rule → method must vary; VERIFIED (SEP).
- **[T2] Ostrom**, *Governing the Commons* (1990), principles 3/5/8 — collective-choice + graduated + nested layers; VERIFIED (summary).
- **[T2] Fishkin** deliberative trilemma — equality/participation/deliberation tradeoff; VERIFIED via secondary (cap MODERATE-HIGH).
- **[T2] Gillespie**, *Custodians of the Internet* (2018) ch.4 — moderation-at-scale is always a tradeoff; VERIFIED.
- **[T3] Zooko's Triangle** (Wilcox-O'Hearn 2001) + **petnames** (Stiegler/Miller) — identity trilemma + the local-name escape; VERIFIED (conjecture; cap impossibility at MODERATE).
- **[T3] Masnick's Impossibility Theorem** (Techdirt 2019) — names "impossibility at scale," modeled on Arrow; VERIFIED; essay not peer-reviewed → cap at MODERATE as a formal claim.
- **[T3] News Genius harassment** (Dawson 2016; Bailey/Plagiarism Today 2016) — web-annotation (GeoPulse's exact modality) abuse without consent/report-path; VERIFIED; n=1 cautionary anchor.
- **VERIFY-BEFORE-PUBLICATION (cap MODERATE):** **Roberts** *Behind the Screen* (2019, funded-moderation human cost — NOT fetched); **Wikipedia anonymity-vs-vandalism** (graduated-trust mitigation — NOT fetched); **blockchain trilemma** (Buterin-attributed — no authoritative primary located; **folk-framing only**).

### 8. Surgical NEXT-SESSION POINTER (precise to-dos)
1. **Integrate this decision-set into `WRITE-LAYER-OPTIONS.md` (+ `DESIGN.md` §8)** — reframe the recommendation around **A-as-posture** (ships on non-police content) **+ the CDSO-controlled ladder** (whether/pace/rules/federated) **+ method-pluralism by decision-type**. The prior A/B/C "relax one conjunct" framing becomes: A is the default posture; B (operator-blind) + C (funded partner) are *rung mechanisms* the ladder may invoke, with the **B↔C content-readability conflict** now living at the police-content rung (§5 above).
2. **AUTHOR the decision-type × method-family matrix (§3) as real design** — not a found artifact. Generalize the shipped threshold-matrix (`03-CDSO-Model.md:52-58`) to method *families*; make method-selection-per-type an explicit CDSO choice. Keep FLAG 1/3 caps in the prose.
3. **Design the ladder with three hard gates baked into every rung**: **DARK-until-threshold** (BR-6 board threshold + ≥1 consenting CDSO), **placebo-null BLOCKING gate** (referent-backed signal), and the **IRB wall** before any real-human report-back. Police-content rungs escalate to the DUA-grade veto-protective method.
4. **Verify the flagged sources** before publication: Roberts, Wikipedia-vandalism, blockchain-trilemma (currently capped MODERATE / folk-framing).
5. **Preserve VCITE spec-safety**: all participatory data stays **additive under `enrichment.*`** (hash-inert; no FROZEN change; revisions mint new objects). Preserve the **corrected G1–G7** gate yardstick (lives in `WRITE-LAYER-OPTIONS.md` / `review/_orientation-{vcite,geopulse}-side.md`).
6. **Draw on the two scratch files**: `review/_orientation-distributed-democracy-cdso.md` (DD — stub/prescriptive/unbuilt audit + programme limits + the §3b matrix scaffold) and `review/_tradeoff-and-method-literature.md` (LIT — tiered sources + Zooko/petnames framing + the quadrilemma honesty framing).
