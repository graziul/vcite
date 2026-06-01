# VCITE-Powered Participatory Annotation Layer for IDEP/GeoPulse — Integrated Design (v2, post-pre-mortem)

**Status:** Synthesis, revised after the adversarial pre-mortem + orchestrator source-validation (Phase 6).
**Date:** 2026-06-01. **Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — not a University of Chicago project.**
**Inputs:** team deliverables `research/A1..A6` (~2,900 lines, ~90 sources); audit `research/A6-audit.md`;
adversarial pre-mortem `review/{student-attack,teacher-student-summary}.md`; validation `review/validation-report.md`;
decisions `BRIEF.md` §9. **This is a handoff artifact** — production happens in GeoPulse under its worktree +
screenshot + WCAG gates.

> **What changed in v2 (why this matters):** the v1 synthesis was correct about the *engineering* but wrong
> about *which half is real*. The pre-mortem (verdict **upheld** against the framework's own text) showed
> that for **policing data** the pseudonymous **write** layer cannot pass the framework's own gates in Phase 1,
> and that read-only annotation + individual-data-rights is the *plan*, not a "fallback." v2 leads with that.

---

## 0. Executive summary — read this first

Adapt VCITE (passage-level, SHA-256-verifiable citations) into the **data primitive** under IDEP/GeoPulse's
participatory layer, replicating the Hugging Face `annotated-encyclical` reading UX (inline highlight → side
drawer + ToC), re-skinned to GeoPulse. **There are two halves, and they have very different odds of shipping:**

**Half 1 — the READ-ONLY layer = the Phase-1 plan (ships now; strong, spec-safe, mostly assembly):**
- **Pillar A** — GeoPulse-branded annotation shell + drawer + ToC + a toggleable validation **overlay**
  (intensity ∝ depth, *redundantly coded* — never opacity/colour alone).
- **Pillar B (display only)** — a two-axis **validation badge** showing *source-of-validation* × a
  *depth/tier* status that, in Phase 1, reflects **editorial + AI-derived status**, not pseudonymous writes.
- **VCITE data model** for `enrichment.{validation,discussion,revisions}` — additive, hash-inert; and the
  **revision-as-new-object lineage** mechanism (kept dormant until a write path exists).
- This is the realization of GeoPulse's own anticipated VCITE work; GeoPulse already **ships** the React base
  (`VCiteVerificationBadge`, `VCiteEvidence`, `vciteHash.ts`). Engineering risk: low.

**Half 2 — the pseudonymous WRITE layer = a gate-locked extension, *more likely than not NOT to ship on
policing data near-term* (≈65–75% per the pre-mortem):** community **depth accrual** (Pillar B write),
**per-passage pseudonymous forum / comments / revision proposals** (Pillar C). For *policing data* it must
clear gates it probably cannot clear in Phase 1 (§8). **It is not the plan; it is a contingent extension.**
Honest disclosure of this is the precondition for trust (FRAMEWORK §8 item 3), not a hedge.

**Why the asymmetry (each validated against sources in `review/validation-report.md`):**
- **Operator-as-adversary (GTFO-ICE).** The Phase-1-default identity architecture (a) has the *operator hold
  the pseudonym↔key relink map*; a subpoena/breach/bankruptcy bypasses any board consent (FRAMEWORK §2.5's
  own **23andMe** precedent — Ch.11, 28-state-AG objection, ~15M profiles sold). So the digital-rights
  attorney the framework *requires* before third-party participation on policing data (§8 item 4b) cannot
  sign architecture (a). **No pseudonymous write path on policing data until the operator holds no usable map
  (architecture (b)).**
- **The "community shows up" bet is unproven** and its kill-test must run *before* building the write layer
  (FRAMEWORK §6), via a concierge window (§8.3) — not after.
- **Unfunded moderation.** A no-queue, immediately-visible annotate surface over policing data needs *funded*
  human moderation to meet the minimum safety floor; FRAMEWORK Property-2 forbids shipping a domain whose
  floor needs unfunded labor (§8.2).
- **A Sybil hole** in the depth model (15 free pseudonymous keypairs reach "Well-validated") must be fixed
  before any depth-write (§3).

**Phase-1 disposition (KEEP / DROP-from-Phase-1):**

| Component | Phase 1 | Note |
|---|---|---|
| Pillar A shell + overlay (read-only) | **KEEP** | strongest, spec-safe |
| Pillar B tier-label **display** (editorial/AI-derived) | **KEEP** | epistemic content-status; orthogonal axes |
| `enrichment.*` schema + revision-lineage mechanism | **KEEP (dormant)** | additive; nothing drives it until write path |
| Pillar B pseudonymous **depth-write** | **DROP** | Sybil hole (§3) + operator map (§4) + write-on-policing-data not Phase-1-viable |
| Pillar C pseudonymous **forum/comments/proposals** | **DROP** | unfunded-moderation ship-block (§8.2) + stylometry surface (§6) + operator map |
| individual-data-rights surfaces (existing GeoPulse) | **KEEP** | the framework's actual first on-ramp |

**Three design tensions, resolved with options+tradeoffs (§§3,4,6,11); residual risks now stated up front,
not buried.** The remainder of this document specifies *both* halves so GeoPulse can ship Half 1 and hold a
spec-safe, gate-defined design for Half 2 should the gates ever clear.

---

## 1. Reframe & fit — what already exists  *(unchanged; this is the solid ground)*

| Layer | Role | State today |
|---|---|---|
| VCITE object | verifiable passage primitive (`text_exact`+context+`hash`, source, relation, `enrichment`) | shipped; spec 0.1-STABLE; hash FROZEN |
| HF-style reading shell | inline highlight → drawer + ToC | VCITE `renderer.py` emits the pattern; gap: static panel (no drawer/ToC), no GeoPulse skin |
| **GeoPulse React VCITE layer** | production display | **ships**: `VCiteVerificationBadge`/`RelationBadge`/`ConformanceBadge`, `VCiteEvidence.tsx`, `VCiteMetadata.tsx`, `vciteHash.ts` — **production reuse base** |
| APCG governance | pseudonymity, roles, sociocratic consent, source authority, PVEST | design-only; no service built |

**Prototype vs production:** the static prototype (this engagement) extends VCITE's *Python* `renderer.py`
(inspectable, no service). **Production target is GeoPulse *React*** — the handoff must re-map every reuse
decision onto the shipped React components; Pillar B's badge is a **new sibling `VCiteValidationBadge`**
(reading `enrichment.validation`), never a modification of the hash-axis `VCiteVerificationBadge` (D1/D4).

---

## 2. The three pillars

### Pillar A — Annotation shell + toggleable validation overlay (read-only; KEEP)  *(A1)*
GeoPulse-skinned reading column; inline highlight + superscript → **right sliding drawer** (quote, take,
source cards, prev/next, keyboard, ARIA `role="dialog"` with a real focus-trap); **left ToC** + scroll-spy.
Tokens: idep-primary `#1A3A52`, idep-accent `#C4622D`, idep-cream `#F4ECD8`; Fraunces/Lexend/IBM Plex Mono;
trust colours verified-green/community-teal/pending-ochre/official-navy.
- **Overlay (toggle, default OFF):** depth encoded by **underline-weight (primary) + opacity (reinforcement
  only) + optional gutter density-marks**, with the **badge + a numeric/text cue always present.**
- **A11y (verified, load-bearing):** opacity-∝-depth cannot be the *sole* channel — a low-opacity
  meaning-bearing indicator fails WCAG **1.4.11** (≥3:1) at depth-0 by construction, and colour/opacity alone
  fails **1.4.1**. Hence redundant coding. Also 1.4.3, 2.1.1, 2.4.7, `prefers-reduced-motion`.
- **Reader-selection** emits a W3C TextQuoteSelector payload (`text_exact`+context+offsets) to the data layer.

### Pillar B — Two-axis validation badge  *(A2)*
Two **orthogonal** axes (collapsing them would re-import the credentialing hierarchy APCG §4.3 refuses):
- **Source-of-validation (categorical, unordered):** government · peer-reviewed · journalism ·
  community-testimony · organizational · practitioner · **AI-assisted** (always depth-weight 0). Community
  testimony is a **peer** source, never ranked below institutional (APCG §4.3:191; Costanza-Chock 2020).
- **Depth/tier:** tiered labels (Unreviewed/Emerging/Reviewed/Well-validated) + normalized 0–1 (drives the
  overlay) + raw float in expansion. **Phase 1: the tier reflects editorial + AI-derived status only**
  (no pseudonymous depth-write — §0).
- **D3 display rule (KS-9 fix):** depth and APCG `ContentScore` *confidence* are different measures. The
  **depth/human-scrutiny tier governs the badge's scrutiny label.** Never show "Well-validated" on `depth=0`;
  if APCG composite confidence is displayed, it must be a **visually distinct, explicitly machine/AI-derived**
  chip (e.g. "AI source-quality: high"), so `confidence=Verified, depth=0` reads as *"machine-checked, no
  human review yet,"* and `confidence=Draft, depth≥1.5` reads as *"community-reviewed, source freshness
  uncertain."* One rule, not an analogy table.
- **§7.3 anti-automation sequencing (KS/9b fix):** the AI **provenance label** may show in read/learner mode;
  the AI **per-claim verdict/confidence** is **hidden until a reviewer submits their own** in
  reviewer-contribution mode (`403 REVIEWER_ASSESSMENT_REQUIRED`; `VCITE_APCG_INTEGRATION.md` §3 two modes).
- **Reuse:** Python `_validation_badge()` sibling of `_verification_badge()`; React `VCiteValidationBadge`
  sibling of `VCiteVerificationBadge`. **Depth 0 = neutral "Unreviewed," never red.**

### Pillar C — Reader-selected passages + forum + revisions (write layer = DROP from Phase 1)  *(A3)*
Specified for completeness and as the gate-locked extension; **not a Phase-1 deliverable on policing data.**
- A reader selection becomes a VCITE target (`captured_by:"author"`); its hash-derived `id` anchors the
  passage's thread + depth + revisions.
- **KEEP (dormant): the accepted-revision lineage** — an accepted text edit **mints a NEW VCITE object**
  (new hash → new id) linked `supersedes_vcite_id → result_vcite_id`; never mutates the frozen original. This
  mechanism is spec-safe and can ship its *data model* now; only the *write trigger* is gated.
- **DROP (Phase 1): pseudonymous comment/discuss/propose** — see §8 gates. PVEST floor (caps, "not right
  now," no-decay, content warnings, co-review; no leaderboards) governs it *when/if* it ships.

---

## 3. The assurance-weighted validation model — REVISED for the Sybil hole  *(A2; KS-4 fix)*

Depth starts at 0; `depth = Σ weight(human contribution)`; AI = 0 (structural — AI signals live in
`enrichment.verification`, never in `validation.contributions[]`). Ladder: anon 0.01 · pseudonymous 0.10 ·
reputation-bearing ≤1.0 (≈10× geometric, Douceur 2002).

**The hole (validated):** pseudonymous keypairs are **free, client-side, identity-checkless** (APCG §3.2),
and APCG's anti-Sybil token budget covers only the *vouching* path (§3.4), while §4.5 rate-limits *flags*, not
*validations*. So **15 self-minted pseudonyms × 0.10 = 1.5 = "Well-validated"** with no reputation and no cost
— which contradicts the design's own Douceur citation. The v1 claim that 1.5 was "unreachable by non-reputation
input" is **false for the 0.10 tier**.

**Fix (pick one; recommend the first; community-tunable):**
1. **Gate the top tier on diversity, not headcount** — "Well-validated" requires **≥1 reputation-bearing
   review OR Pol.is-style cross-cluster bridging** among contributors (APCG §4.1), so N identical self-minted
   pseudonyms cannot reach it. (Preserves the inclusive 0.10 on-ramp; uses an APCG mechanism already present.)
2. Make pseudonym *issuance* costly (rate-limited issuance / proof-of-work / vouching) — fights inclusion.
3. Raise the threshold beyond self-mintable reach — blunt; weakens legibility.
Until fixed, **no depth-write tier above "Emerging" is trustworthy** — another reason Half 2 is gated.

Overlay intensity `= 1 − exp(−depth/D*)`, `D*=1.0`. (Display calibration unchanged; the *trust* of high tiers
depends on the §3 fix.)

---

## 4. Identity architecture — REVISED: (b)/(c) required for any write path  *(A3; KS-2 fix)*

Hard requirement: a *different* display pseudonym per passage, non-relinkable across passages **by other
users** (see §6 for the honest stylometry caveat). Three architectures (A3, 6-axis tradeoffs):

| Axis | (a) persistent key + server tier-label | (b) HD-derived per-passage keys + ZK reputation | (c) independent per-passage keys |
|---|---|---|---|
| Unlinkable vs other users | Strong | Strong | Maximal |
| **Unlinkable vs operator** | **None (operator holds map)** | **Strong** | Maximal |
| Sybil-resistance | Strong | Strong (issuance is bottleneck) | Weakest |
| Reputation portability | server-side | Strong (ZK) | None |
| Recovery / inclusion | easiest | hardest (in-browser ZK on low-end devices **UNVERIFIED — benchmark first**) | n/a |

**REVISED recommendation (was "ship (a) for Phase 1"):** for **policing data, architecture (a) is rejected
for any write path** — its operator-held relink map is the GTFO-ICE exposure (KS-2; 23andMe). **Any
pseudonymous write path requires (b)** (operator holds no usable map) **or (c)** (genuinely one-off drive-by
input). A board-solely-keyed cryptographic split *is* (b), not a fix to (a). Architecture (a) may remain
**only** for non-write display-name scoping when no write path is deployed. (b)'s in-browser ZK feasibility on
prepaid/low-end devices is **unverified and must be benchmarked** before it is put on any timeline.

**→ Operationalized in [`WRITE-LAYER-OPTIONS.md`](WRITE-LAYER-OPTIONS.md).** The (b)/(c) requirement is
developed into three strategic options for making the write path *viable*: **A** (sequence by domain — a
re-scoped threat model on cold content first), **B** (operator-blind crypto — local-first (b) + ZK reputation;
the **only** architecture that clears G1 for policing data by construction), **C** (partner/federation custody
— threshold/no-map or partner-issued credentials). Validated finding: **(a) is confirmed rejected; B is the
only G1-honest endpoint; a *single*-partner plaintext map does NOT clear G1** (it relocates the 23andMe risk to
a more-fragile org), and a same-jurisdiction coordinated subpoena defeats a naive threshold split. The
(b) in-browser-ZK feasibility blocker gets a cheap pre-build GO/NO-GO spike in that document's roadmap.

---

## 5. Data model & integration  *(A5; strong — minor KS-8/secondary additions)*

All participatory data is additive under `enrichment.*` (flat siblings of existing `verification`/`strain`),
hash-inert, orthogonal to L1/L2/L3. `enrichment.verification` (machine hash-integrity; 41 frozen tests) is
**untouched** (D1).
- **`enrichment.validation`** — `{ source_of_validation[], depth, depth_tier, intensity,
  contributions:[{tier, weight, at, by_passage_pseudonym}], last_validated }`. AI not here (structural AI-at-0).
- **`enrichment.discussion`** / **`enrichment.revisions`** — forum projection / proposed+accepted lineage
  (`supersedes_vcite_id → result_vcite_id`; accepted text edit ⇒ new object, never mutates frozen fields).

**Data-locality: Hybrid (Option 3)** — VCITE `enrichment` = public read-model (de-identified projection);
APCG service = private write-model (keypairs, signatures, pseudonym↔key map, erasable). Only option
satisfying per-passage unlinkability + GDPR erasure + portability + the no-service static prototype. **(Note:
the write-model's relink map is exactly the KS-2 exposure under architecture (a) — §4.)**

**Selection → target → re-anchoring:** browser builds target+hash+id (reuse `vciteHash.ts`/`hash.mjs`);
`verify.find_passage` (exact→normalized→fuzzy@0.85) re-anchors; `hashdb` is the drift signal; on fail →
capture-time `archive_url` → revision proposal; **never auto-rewrite frozen fields.**
- **KS-8 secondary (ambiguity guard):** `find_passage` fuzzy@0.85 returns a single best match with no
  duplicate-occurrence guard → it can mis-relocate a thread anchor onto a repeated boilerplate phrase.
  **Require a duplicate-occurrence ambiguity check before the drift→re-anchor cron moves any thread.**

**Anchoring robustness (A5 F2b; corrected figures):** orphaning study (Aturban, Nelson & Weigle 2015,
arXiv:1512.06195) = **~22% orphaned / 53% at-risk / 12% archive-recoverable** (v1 used wrong figures). The
22% regime is *live-web* → external cited URLs; **first-party GeoPulse content is HIGH-robustness**
(content-addressed, mutates only via governed revisions).

**Reuse map headline:** the crypto, rendering, re-anchoring, and additive-write primitives all exist (read
line-by-line). New code = selection→target handler, APCG-read→enrichment publisher, renderer/React additions,
drift→re-anchor cron. **Production must re-map onto the shipped React components (D4).**

---

## 6. The three tensions — resolution summary (honest residuals)

| Tension | Resolution | Residual |
|---|---|---|
| Per-passage pseudonymity vs reputation/Sybil | assurance-weighted depth (§3) + (b)/(c) for write (§4) | **Stylometry (KS-3, MODERATE, disclosed):** "non-relinkable **by other users**; cross-passage relinkage by a *determined adversary* via stylometry is an accepted, disclosed residual" — APCG §3.1 rates it **Weak**, and the reward gradient most exposes the *prolific* contributor (Narayanan et al. 2012). Not "resolved" — disclosed. |
| "Badges"/"incentivize" vs bright line | badge = content-status not trophy (§7); incentive = scaffolding only | overjustification MODERATE (§7) |
| Spec-safety | enrichment-only, additive, hash-inert; revisions mint new objects (§5, §11) | none (PASS by construction; audit + pre-mortem confirmed) |

---

## 7. Participation: scaffold, don't manipulate (governs the *gated* write layer)  *(A4)*
Beneficiary-tested. **Scaffolding (recommended):** granular one-tap first rung + frictionless
selection→target; WCAG floor; **community-authored rules** (SDT autonomy + Ostrom P3); **informational,
non-contingent** confirmation (d≈+0.33), never contingent rewards. **Forbidden (cited):** points/XP/scores
(Gray 2018; DKR d≈−0.36); countdown/"act-now" pressure (use non-terminal windows); streaks/leaderboards/
confirmshaming (disclosure does *not* neutralize — CHI'23). **Residual R4 (MODERATE):** showing weighted depth
can convert intrinsic motivation into score-chasing; per-passage pseudonymity makes a *personal* score
structurally impossible, which reduces but does not eliminate it. (All of §7 is moot until Half 2 ships.)

---

## 8. Gate conditions for the WRITE layer (all must hold before it ships on policing data)

These replace v1's "launch-gate + fallback" framing: the write layer **does not ship** until **every**
condition holds; until then, **Half 1 (read-only) is the product.**

> **Reframe (later session — operationalized in [`WRITE-LAYER-OPTIONS.md`](WRITE-LAYER-OPTIONS.md) §§9–12).**
> Read 8.1–8.5 below as the gate conditions for a **police-content rung** specifically, not for the
> participatory layer as a whole. **Option A is now a standing POSTURE:** the *validation* layer ships on
> **informational / non-police** content with no kill-test gate (its threat model names no
> officer/incident/community member, so G1/G2's launch-blocking force is absent). **Opening police content is
> a separate, CDSO-controlled, STAGED LADDER** — CDSOs (GeoPulse's shipped governance unit) decide *whether to
> climb at all* (including never), the *pace/sequence*, the *operating rules once open*, and the
> *per-CDSO/federated scope*. **Decision-method is plural by decision TYPE** (a police-content rung's *opening
> decision* escalates to the **DUA-grade veto-protective** method); **method-selection-per-type is itself a
> CDSO choice.** Every rung bakes in three hard gates — **DARK-until-threshold** (board threshold + ≥1
> consenting CDSO), **placebo-null BLOCKING** (referent-backed signal), and the **IRB wall** before any
> real-human report-back. **B (operator-blind) and C (funded partner) are recast as the rung's mechanisms**,
> and the B↔C content-readability conflict lives at this rung. **Honesty cap (`WRITE-LAYER-OPTIONS.md` §9
> FLAG 1):** the ladder + method-pluralism are **NET-NEW, desired-but-UNBUILT** — the shipped CDSO is a single
> prescriptive board+veto and the distributed-democracy procedure is a STUB on an unfrozen basis; neither
> already provides this.

- **8.1 — No operator-held relink map (architecture (b)).** (KS-2.) For policing data, ship no pseudonymous
  write path while the operator can read the pseudonym↔key map. Board consent is *not* a sufficient mitigation
  (a subpoena/bankruptcy bypasses it — 23andMe, web-confirmed). The required digital-rights attorney sign-off
  (FRAMEWORK §8 item 4b) is unobtainable for architecture (a) on this data class.
- **8.2 — Funded human moderation.** (KS-6.) A no-queue, immediately-visible annotate surface (APCG G1) over
  policing data needs funded stewards to meet the minimum safety floor; FRAMEWORK Property-2 forbids shipping
  a domain whose floor requires *unfunded* labor. Make funded moderation a **gate condition**, not a deferred
  "design task." Must also cover dispute-panel brigading (compounds with §3's cheap pseudonyms).
- **8.3 — Concierge (Wizard-of-Oz) empty-room kill-test, pre-build.** (KS-1.) *Before* building any write path
  (T1+), run FRAMEWORK §6's test at the Tier-0 stage (§5:207 "no microservice, no crypto"): publish one real
  first-party passage with the **non-terminal** invitation; responses arrive out-of-band (form/partner org);
  **stewards transcribe by hand**; no deployed write path. Pre-register operational definitions + decision
  rule (FRAMEWORK §6:226). **Null result → ship read-only and stop.** Watch-item: institutional sunk-cost
  pressure to relabel a null as a "recruitment problem."
- **8.4 — The two external sign-offs** (security professional + digital-rights attorney) + community-grounding
  read; ED accountable-not-sole; time-bounded re-review; tripwire on any breach/subpoena (FRAMEWORK §8 item 4).
- **8.5 — Sybil fix (§3) landed**, so depth-write tiers above "Emerging" are trustworthy.

**→ The PATH to satisfying 8.1–8.5 is developed in [`WRITE-LAYER-OPTIONS.md`](WRITE-LAYER-OPTIONS.md)** (three
options A/B/C + an independent adversarial pre-mortem + orchestrator re-validation against primaries). Key
validated result: **no single option clears all of 8.1–8.5 for the *literal* goal — open + pseudonymous +
self-coordinating writes on *policing* data — as a near-term ship.** Each relaxes one conjunct (A drops
*policing* → cold domain; B drops *open* → co-sign-gated visibility; C drops *open + self* → partner-mediated
publication), and **all three disclosed it** (no manufactured agreement, no buried FAIL — verified). The
recommendation is a **sequenced roadmap whose first step is the §8.3 kill-test run on a REAL policing passage**
(A's pre-build discipline + C's partner-as-recruiter — cheap, decisive; null → ship read-only and stop); on a
PASS, **B's ZK-spike (→8.1)** and **C's funded partner (→8.2)** proceed in parallel. The real open design
problem is the **B↔C conflict**: funded human moderation (8.2) requires *reading* content, while
operator-blindness (8.1) requires *not persisting* a readable record — undesigned in every prior deliverable;
candidate reconciliation = transient-readable / never-persisted / SecureDrop-style challenge-before-disclosure
on credential-gated submissions.

---

## 9. Build sequence + prototype scope — RE-SEQUENCED

| Tier | Builds | Gate |
|---|---|---|
| **T0 — static prototype (THIS engagement)** | GeoPulse-skinned `renderer.py` output; enrichment baked-in snapshot; overlay toggle; drawer with mock (illustrative) thread/depth/revisions | none (handoff artifact) |
| **R — read-only production (Half 1, the Phase-1 plan)** | React: extend shipped `VCiteEvidence`/`VCiteVerificationBadge` + new `VCiteValidationBadge` (editorial/AI-derived status); overlay; selection→target (read-side); individual-data-rights | GeoPulse screenshot + WCAG gates |
| **K — concierge kill-test** | §8.3 Wizard-of-Oz window, no write path | pre-registered; **null → stop here** |
| T1–T3 — write path (Half 2) | selection→target write client; APCG-read→enrichment **publisher**; signed contributions + per-passage pseudonym (architecture **(b)**) | **contingent on K-pass AND §8.1–8.5** |
| T4 — drift→re-anchor + staleness cron (+ ambiguity guard §5) | — | **`captured_by` schema fix LANDED (2026-06-01, commit `40cd791`)** — tool-minted objects emit `captured_by:"tool"`, now valid (`schema:35`); no longer a blocker (§10) |
| T5 — reputation scaling modulates within-tier weight | — | — |

**Prototype acceptance:** renders from a snapshot (no service); GeoPulse tokens; drawer keyboard/ARIA +
focus-trap; overlay redundantly coded; `pytest tools/tests/` green (additive sibling helpers; 41 frozen tests
untouched). The prototype's write-layer UI is shown as **illustrative/mock**, clearly labeled not-yet-shipping.

---

## 10. Open questions & owner decisions
1. **Operator threat-boundary (§8.1)** — for policing data the answer is effectively forced: no (a) write
   path. Confirm the (b)-or-nothing posture, and whether (b)'s ZK cost/benchmark is worth pursuing at all vs.
   read-only-permanent. *Owner, ED-accountable.*
2. **Will Half 2 ever be pursued on policing data, or is read-only the permanent posture?** The honest base
   rate is ≈65–75% it does not ship near-term. *Owner strategic call.*
3. **Sybil fix choice (§3)** + depth carry-over on accepted revision + calibration knobs. *Community board.*
4. **`captured_by` schema bug — FIXED (2026-06-01, commit `40cd791`; was BLOCKING for T2/T4, KS-8).**
   `schema/vcite.schema.json:35` enum now reads `["author","tool","model"]`, matching SPEC §4.1 (FROZEN) +
   `models.py` + `vcite.ts:25`. The `captured_by:"tool"` object (the publisher/re-anchor cron's honest
   provenance) now validates. A regression vector (OV1, `vectors.yaml:248`) + a JSON-Schema-conformance test
   suite (`implementations/python/tests/test_schema_conformance.py`) were added; Python (69) + tools (171) +
   JS (75) suites green. **No SemVer bump** (schema-only correction to an already-frozen value). The
   tool-minted path (T2/T4) is no longer blocked. This was a real VCITE defect surfaced by this engagement,
   now resolved.
5. Non-crypto participation UX (APCG G4); legal/Section-230; key-recovery UX; cost/funding (§8.2); i18n;
   bridging-weight formula — name owners before build.

## 11. Conformance & spec-safety  *(PASS by construction; audit + pre-mortem confirmed)*
Participatory data is only under `enrichment.*` (`Enrichment` is `additionalProperties:true`; top-level is
`false`). The hash is computed over `target` segments only (SPEC §5.1) → every `enrichment.*` mutation is
hash-inert. No change to the FROZEN set or hash algorithm. An accepted text revision mints a new object,
preserving the original's integrity. L1/L2/L3 unaffected; a renderer can strip `enrichment`.

## 12. References
Standards/foundational: W3C Web Annotation; WICG Text Fragments; WCAG 2.1 (1.4.1/1.4.3/1.4.11/2.1.1/2.4.7);
Douceur 2002 (Sybil); Deci/Koestner/Ryan 1999 + Lepper 1973; Ostrom 1990; Benkler 2006; Nielsen 2006;
Preece & Shneiderman 2009; Kraut & Resnick 2012; Costanza-Chock 2020; Spencer (PVEST); Gray 2018 / Mathur
2019 / CHI'23 (dark patterns); Aturban, Nelson & Weigle 2015 (orphaning); Narayanan et al. 2012 (stylometry);
Borenstein et al. 2025 (Community Notes); 23andMe Ch.11 + 28-AG objection (2025, web-verified). Project: VCITE
`SPEC.md`/schema/tools; APCG `PARTICIPATORY_GOVERNANCE_DESIGN.md`; `VCITE_APCG_INTEGRATION.md`; GeoPulse
`DESIGN_SYSTEM.md` + shipped React VCITE components; FRAMEWORK.md.

## Appendix — deliverable + review pointers
Deliverables `research/A1-ux-shell.md` · `A2-badges.md` · `A3-identity-forum.md` ·
`A4-participation-research.md` · `A5-integration.md` · `A6-audit.md`. Review `review/student-attack.md` ·
`review/teacher-student-summary.md` · `review/validation-report.md`. Decisions `BRIEF.md` §9 (D1–D4).
