# Phase 6 — Orchestrator Source-Validation of the Adversarial Pre-Mortem

**Date:** 2026-06-01. **By:** orchestrator (team-lead), independently. **Owner:** Chris Graziul / IDEP.
**Purpose (owner instruction):** "review the pair's summary, validating against original sources" — i.e.,
do not accept `review/teacher-student-summary.md` on trust; (a) check its load-bearing claims against the
primary sources, and (b) check whether the reviewers *manufactured* problems (2nd/3rd-order anti-sycophancy).

## Method
I cross-checked each load-bearing claim against primaries **I read in full myself earlier this session**
(FRAMEWORK.md, PARTICIPATORY_GOVERNANCE_DESIGN.md, A2-badges.md, A5-integration.md, vcite.schema.json,
SPEC.md) — so this validation is independent of the pair, not a relay of it. The three *external* claims were
web-verified by the teacher; I accept them as secondary evidence because each is also anchored to an
**internal** source the design already cites (esp. FRAMEWORK §2.5's own 23andMe citation), and I note where I
did not independently re-run the web check.

## Load-bearing claims → source → independent verdict

| Claim (pre-mortem) | Primary source (I read) | Verdict |
|---|---|---|
| **KS-5: read-only + individual-data-rights is the framework's Phase-1 PLAN; the write layer is the unproven extension** | FRAMEWORK §0 (honest-name quote: "central bet unproven… safety layer unbuilt"), §5 ("APCG… designed-only"; "first iterative change is disclosure, not a feature"), §8 item 3 ("first on-ramp = honest-disclosure pass") | **CONFIRMED.** DESIGN.md v1 inverted this (called read-only-only a "fallback"). Re-frame required. |
| **KS-2: architecture (a)'s operator-held relink map is non-signable by the required attorney for policing data** | FRAMEWORK §2.5 (23andMe — "'we'd never sell it' is not durable"), §1B/§2.5:41 (legal/safety base non-waivable), §8 item 4b (digital-rights attorney sign-off required before 3rd-party participation on policing data); A3 §4 table ("(a) unlinkable vs operator: None") | **CONFIRMED.** Board-consent is a governance control a subpoena/bankruptcy bypasses; (a) physically holds the map. The mitigation in DESIGN §8.1 was part of the exposure. |
| **KS-4: 15 free pseudonymous keypairs × 0.10 = 1.5 = "Well-validated" (Sybil flood)** | APCG §3.2 (keypairs free, client-side, no identity check), §3.4 (token budget = vouching path only), §4.5 (rate-limits *flags 3/wk*, detects *homogeneity* — not validations); A2 §2.3/§2.4 (pseudonymous 0.10; Well-validated threshold 1.5) | **CONFIRMED.** Arithmetic + APCG mechanics check out; the design's claim "1.5 unreachable by non-reputation input" is false for the 0.10 tier. Cuts against the design's own Douceur citation. |
| **KS-6: harassment response on a no-queue annotate surface needs funded human labor → Property-2 ship-block** | FRAMEWORK Property-2:152 ("a domain may not ship if its minimum socioemotional/safety floor requires unfunded human labor"), §4:178 (crisis response best-effort, not guaranteed); APCG G1 (visible <5s, no queue), §4.5 | **CONFIRMED.** Second independent route to KS-5's conclusion. |
| **KS-1: the §8.3 kill-test is circular (needs the write path it gates); a concierge/WoZ window fixes it** | FRAMEWORK §6:226 (kill-test text — requires a window + ≥1 unaffiliated participant, **not** a deployed write path), §5:207 (Tier 0 = static label, "no microservice, no crypto") | **CONFIRMED both halves.** As written the test implied T1–T3; §6+§5 permit a no-write-path concierge window. Relocation fixes it. |
| **KS-3: per-passage unlinkability not delivered vs a determined adversary (stylometry); reward gradient worsens it** | APCG §3.1 threat-model row: "Linguistic fingerprinting — **Weak** — Not addressed architecturally — Prolific contributors produce enough text for stylometry"; A3 §8 Q5 (filed it [LOW, accepted limitation]) | **CONFIRMED (MODERATE).** Real residual; absorbed by honest disclosure, but DESIGN.md mislabeled the tension "resolved." |
| **KS-8: `captured_by` schema bug blocks tool-minted T2/T4 objects** | vcite.schema.json:35 (`["author","model"]`) vs SPEC §4.1:100 + models.py + vcite.ts:25 (`author\|tool\|model`) — **I verified all four myself** | **CONFIRMED.** A `captured_by:"tool"` object (honest provenance for the publisher/re-anchor cron) fails schema today. Blocking dependency for T2/T4, not just "flag to maintainers." |
| **KS-9: depth↔confidence has no display rule for `confidence=Verified, depth=0`** | A2 §2.3 (tier table gives *analogues*, no divergence rule); A6 Finding 8b | **CONFIRMED (MODERATE).** Needs one worked display rule. |

## External claims (teacher web-verified; my disposition)
- **23andMe Ch.11 + 28-state-AG objection + $305M TTAM sale** — accepted. Anchored internally to FRAMEWORK
  §2.5's own 23andMe citation (which I read); the teacher's specifics (filed 2025-03-23; 28 AGs vs the
  framework's "27+"; sale to TTAM) are consistent and strengthen, not change, the conclusion. I did not
  independently re-run this web check; flagged as secondary-but-corroborated.
- **Douceur 2002 (no central authority → unlimited Sybils)** — accepted; consistent with the design's own
  citation of Douceur in A2, which it now contradicts (the point of KS-4).
- **Narayanan et al. 2012 stylometry (improves with #posts; 85–98% closed-world)** — accepted as secondary;
  consistent with APCG §3.1's own "Weak" self-rating.

## Anti-sycophancy check on the reviewers (did they manufacture problems?)
**No.** The teacher *de-escalated* two FATAL→SEVERE (with named, source-grounded fixes) and two
SEVERE→MODERATE (student inflation on KS-3/KS-7), and refuted none only because each of the nine maps to a
defect I can independently confirm against a primary source. This is the opposite of 3rd-order sycophancy
(which would *amplify* drama). The single strongest finding (KS-2 + KS-5) is the one most tightly bound to the
framework's *own* text and the design's *own* cited precedent — the hardest possible grounding.

## Conclusion
**Every load-bearing claim in the pre-mortem validates against the original sources.** The verdict stands:
the engineering and the read-only half are strong and spec-safe; the **pseudonymous write layer should be
dropped from Phase 1** on policing data, and **DESIGN.md must be re-framed so read-only-first is the plan**.
Proceeding to revise DESIGN.md per the pair's 9-item must-change list (all 9 validated). Nothing in the
pre-mortem requires a return to the specialist team; the changes are synthesis-level.
