# HANDOFF → GeoPulse: VCITE-Powered Participatory Annotation Layer

**From:** vcite session, 2026-06-01. **Owner:** Chris Graziul / IDEP. **VCITE is IDEP property.**
**Read order:** this file → `DESIGN.md` (v2) → `review/teacher-student-summary.md` → `research/A1..A6`.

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
- `prototype/index.html` — runnable, self-contained read-only worked example (open in a browser).

## Status & spec-safety
All participatory data is additive under VCITE `enrichment.*` (hash-inert; no FROZEN change; revisions mint
new objects). **This session's VCITE source change (Task 1): the `captured_by` JSON-Schema enum fix +
object-vector OV1 + the schema-conformance test suite** (schema-only correction to match an already-frozen
spec value — **no SemVer bump**). Suites green: Python impl **69**, `tools/tests/` **171**, JavaScript **75**.
No GeoPulse app code was changed; the production build is GeoPulse's, under its worktree + screenshot + WCAG
gates.
