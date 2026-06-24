# Independent Re-Validation — 2026-06-24 (second audit)

**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Scope:** an independent, second audit of the already-committed identity-attention-registry corpus
(`dff667f`, branch `docs/identity-attention-registry-corpus`). **NOT a re-execution** — the corpus was authored
2026-06-02 and finalized/self-audited 2026-06-05; project memory records **DO NOT RE-EXECUTE**. This pass exists
because the queued research prompt fired a third time and the meta-instruction was "verify before/after." It is
also a 2nd-order anti-sycophancy check: the prior validation note (§10) was a *self*-audit, so its load-bearing
claims were re-checked by two agents that did not author the corpus.

## Why this pass was warranted

Project memory (`~/.claude/projects/-home-cgraziul-vcite/memory/vcite-identity-attention-registry.md`) carried
one explicit open caveat: *"R0's upstream gate citations (WLO/A3/DESIGN file:line) were not re-verified at
ultimate source."* This pass closes that caveat and independently re-checks the external facts current to
June 2026.

## Method

Two read-only verification agents, neither an author of the corpus:
- **V1 — citation re-verification at ultimate source.** Read `R0-gates-and-priors.md` in full; opened every
  cited primary (`WLO`, `A3`, `DESIGN`, `SPEC`, `schema`, GeoPulse `FRAMEWORK`) at the cited location;
  classified each citation VERIFIED / VERIFIED-DRIFTED / MISMATCH / UNFINDABLE.
  Evidence: `scratchpad/V1-r0-citation-verify.md`.
- **V2 — fresh web re-verification** of the load-bearing external systems (23andMe, AT-Proto/Bluesky, Nostr,
  ORCID, Verizon UIDH, W3C DID/VC + BBS+ ZK), current to June 2026, Tier-4+ anchors preferred.
  Evidence: `scratchpad/V2-external-claims-verify.md`.

## Result: corpus SOUND. Two surgical corrections; core verdicts intact.

**V1 — R0 citations (the open caveat, now CLOSED):** 66 VERIFIED, 7 VERIFIED-DRIFTED (line numbers drifted
1–5 lines since authoring; claims present and accurate — no action), **1 MISMATCH**:
- `R0` R3 block cited **`DESIGN:224`** for the IRB-wall text, but DESIGN.md:224 is a §6 table header. The
  quoted text is canonical at **`WLO:224`** (already cited in the same block) and `ORIENT:89`. A
  copy/paste/abbreviation error, not a substantive gate failure — the IRB-wall gate was already doubly-sourced.
  **FIXED 2026-06-24:** false pointer removed from `R0-gates-and-priors.md`.

**V2 — external facts (fresh web check):** 23andMe (Ch.11 Mar 2025; 28-AG = 27 states + DC objection Jun 9 2025;
$305M TTAM/Wojcicki sale of >15M profiles, **closed Jul 14 2025** with court-ordered consumer protections —
the threat-model argument is *vindicated by completed events*); Nostr relay economics (~95% can't self-fund,
arXiv 2402.05709); ORCID rode the **NIH mandate** (NOT-OD-19-109) on a nonprofit membership model; Verizon UIDH
($1.35M FCC consent decree, Mar 7 2016); W3C DID-Core Rec (Jul 2022) + VC 2.0 Rec (May 2025) + BBS+ ZK
**unproven on low-end ≤2GB Android** — **all VERIFIED.** One correction:
- Bluesky/AT-Proto centralization is **~99.4% (99.39%, Jan 2026; ACM CoNEXT 2024, T4)**, not the **"99.99%"**
  the synthesis stated in §4B and the §10 self-validation note. The qualitative claim (near-total
  recentralization to the infra-payer; FEDERATED buys censorship-resistance, not funding-independence) is
  unaffected. **FIXED 2026-06-24** in `REGISTRY-OPTIONS.md` §4B + §10.

## Bearing on the verdict

None of the corrections touch a load-bearing conclusion. The G1 collision (central registrar = arch (a) at
network scale; fails G1 for sensitive data; 23andMe is the live precedent), the gate-clearing reframe
(self-sovereign record + federated-*shape* discovery with IDEP **not** the index-payer + a separate low-reach
beneficiary-tested attention directory), the "conditional research agenda, not a build order" framing, and the
cheapest-decisive first step (the **FREE no-identity format-carrier probe**, ~20–35% the identity layer is even
on the critical path) all stand. That a second independent audit found two minor errors the first *self*-audit
missed is itself the finding that the convergence is **convergent validity, not manufactured agreement** — the
corpus survived a genuine adversarial re-check.

## Status

- Open caveat (R0 citations not re-verified at source): **CLOSED.**
- Corrections applied to working tree (uncommitted): `R0-gates-and-priors.md`, `REGISTRY-OPTIONS.md` (×2).
- **Recommendation: DO NOT re-execute the research run.** The deliverable is complete and now twice-validated.
  The one open *decision* for the owner is unchanged: scope and run the Step-0 format-carrier probe.
