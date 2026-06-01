# Write-Layer Viability — Three Options + Recommendation

**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-01. **Status:** synthesis, orchestrator-validated. **Supersedes** the prior "read-only-first, write layer gate-locked" disposition by *reframing* it: the pseudonymous write half is LOAD-BEARING for the self-coordination goal, so this document specifies **how to make it viable**, not whether to drop it.

> **Reframe addendum (2026-06-01, later session — see new [§§9–12](#9-the-reframe-in-force--option-a-as-posture--a-cdso-controlled-staged-opening-ladder)).** The recommendation is now structured as **Option A as a standing POSTURE** (the participatory *validation* layer ships on **informational / non-police** content) **+ a CDSO-controlled, staged-opening LADDER** for police content (CDSOs decide *whether to climb at all*, the *pace*, the *operating-rules once open*, the *per-CDSO/federated scope*), **+ method-pluralism by decision TYPE** (different collective-choice methods for DUAs vs opening-content vs operating-rules, with method-selection-per-type itself a CDSO choice). **Options B and C are no longer competing architectures — they are *rung mechanisms* the ladder may invoke at a police-content rung**, where the B↔C content-readability conflict (§5/§8) is now located. **Three honesty caps govern this material and are stated inline, not softened:** (1) method-pluralism + the ladder are **NET-NEW / desired-but-UNBUILT** design — the shipped CDSO is a single prescriptive board+veto and the distributed-democracy decision procedure is a STUB on an unfrozen basis; do **not** cite either as already providing this; (2) the "quadrilemma" is **OUR analogy, not a formal 4-way impossibility proof**; (3) the decision-property→method mapping is **OUR synthesis**, stated by no single source. §§1–8 below are unchanged validated analysis; §§9–12 are the net-new authored design.

**Method/provenance:** three independent option-dev agents (A/B/C) developed one strategic thrust each against the corrected gates; one independent adversarial pre-mortem (teacher-student) stressed all three; the orchestrator independently re-validated the load-bearing claims against primaries (FRAMEWORK §3:152, §4:173-178, §6:226/229; APCG §3.4/§4.5/§16; VCITE `schema:35` + `vectors.yaml` OV1). Source files: `research/OPT-A-domain-sequencing.md`, `research/OPT-B-operator-blind-crypto.md`, `research/OPT-C-partner-federation.md`, `review/write-layer-premortem.md`, `review/_orientation-{vcite,geopulse}-side.md`.

---

## 0. The headline (read this first)

**No single option clears all seven gates for the *literal* goal — open, pseudonymous, self-coordinating writes on *policing* data — as a near-term ship.** Each of the three clears every gate only for a **re-scoped target**, and each option's own author disclosed this (no manufactured agreement, no buried FAIL — verified). The literal target is a conjunction:

> **{open} × {pseudonymous} × {self-coordinating} × {policing data} × {ships near-term}**

and each option survives only by relaxing one conjunct:

| Option | Relaxes | Keeps |
|---|---|---|
| **A** sequence-by-domain | **policing data** (Phase 1 runs on cold curriculum/public-doc content) | open + self + pseudonymous |
| **B** operator-blind crypto | **open** (anon writes invisible until reputation-tier co-sign) | policing + pseudonymous (strongest) |
| **C** partner/federation | **open + self** (a funded partner reviews & publishes) | policing + pseudonymous |

This is **not** a defeat of the reframe. It is the precise shape of the path to it: the goal is reachable, but only as a **sequenced roadmap** whose **first step is a cheap, decisive kill-test** — not as any one architecture shipped now. The binding constraints are **G2 (funded moderation)** and **G3 (proven demand)** — *not* the cryptography. Only **B** can ever clear **G1** for policing data; only **C** can cheaply clear **G2**; and **B's G1 mechanism directly conflicts with C's G2 mechanism** (see §5), which is the real open design problem. The recommendation (§6) is the sequence that maximizes P(eventually reaching the literal goal) without shipping anything unsafe or goal-betraying in the interim.

**How to read this with the reframe (§§9–12):** §§1–8 establish the gates and prove the "no single architecture ships the literal goal near-term" result against primaries. The reframe does **not** overturn that result — it *re-homes* it. The "which conjunct to relax" choice (§7) becomes **"which rung mechanism the CDSO ladder invokes at the police-content rung"**; the §6 Phase-0/1/2 roadmap becomes the **mechanism sequence that rung executes**; and the B↔C quadrilemma (§8) becomes the **tradeoff that bites at that specific rung**. The default posture — ship the validation layer on non-police content — is what makes this safe to hold open rather than forced.

---

## 1. The gates (corrected yardstick)

These are the **operational write-layer gates**, corrected against the primaries during this engagement. (Note, per the GeoPulse-side orientation: the *framework's* own architecture is **one invariant — socioemotional health on a legal/safety base — + nine exemplary commitments**, not seven co-equal gates; G1–G7 are valid operational gates derived from it, several of them consequences of the single beneficiary test. Do not present G1–G7 as the framework's own taxonomy.)

- **G1 — No operator/single-party-held relink map reachable by subpoena, breach, or bankruptcy.** Board consent is *not* sufficient (a subpoena/bankruptcy bypasses it — 23andMe). **Currently UNMET**: APCG §3.2 is architecture (a) (operator-derivable key→pseudonym). Must be **signable by an external digital-rights attorney** (FRAMEWORK §8 item 4b). Acceptable solutions: arch (b) local-first + ZK; arch (c) one-off keys; genuine non-colluding threshold/MPC custody; re-scoped threat model.
- **G2 — Property-2 HARD SHIP-BLOCK** (FRAMEWORK §3:152, verbatim): *"a domain may not ship if its minimum socioemotional/safety floor requires unfunded human labor."* Guaranteed floor = **code-enforced/zero-labor** (caps, cooling, one-click opt-out, no-decay, async+WCAG); human-labor mechanisms (co-review, crisis/abuse response) are **best-effort** and **"may not ship until they can be staffed"** (§4:178). Must bound **dispute-panel brigading** + a **single targeted abusive annotation** (not just astroturf homogeneity).
- **G3 — Pre-build empty-room/concierge kill-test** (FRAMEWORK §6:226). PASS = ≥1 unaffiliated participant acts safely; **null = KILL, not iterate** → ship the honest-disclosure/read-only pass and stop. MUST **pre-register + timestamp-publish 4 operational definitions** (unaffiliated participant / acts safely / sample frame / decision rule) **before** the window. Watch-item: sunk-cost relabeling of a null as a "recruitment problem."
- **G4 — Sybil-resistant top tier** via diversity/bridging (Pol.is cross-cluster) **or** costly issuance — **not headcount**. Must close the live **15×0.10 = 1.5 "Well-validated"** hole. (Verified: APCG rate-limits *flags* (3/wk) and *vouching* per-org, **not validations**; bridging is a 15%-weight *confidence* input, not a *depth-tier* gate — so the fix is unbuilt in **all three**.)
- **G5 — Per-passage pseudonymity vs OTHER USERS** is the hard requirement. **Cross-passage stylometry relinkage is an accepted, DISCLOSED residual — not solvable** (APCG §3.1 "Weak — not addressed architecturally"). May not be claimed "solved"; mitigations (length caps, style-normalization) fight usability.
- **G6 — Spec-safe (PASS by construction).** Participatory data additive under `enrichment.*` only (Enrichment `additionalProperties:true`; top-level `false`); hash computed over `target` only → hash-inert; FROZEN set untouched; an accepted text revision **mints a NEW VCITE object** (`supersedes_vcite_id → result_vcite_id`), never mutating `text_exact`/`hash`. The one previously-cited blocker — the `captured_by` enum — **is fixed** (`schema:35` = `["author","tool","model"]`; regression vector OV1 at `vectors.yaml:248`; both impls + suites green).
- **G7 — Design-justice / PVEST floor.** WCAG 2.1 AA + async-first are **code-enforced floor** items (not guidance). No streaks/points/decay/countdowns/leaderboards (beneficiary test: *who benefits if the user complies?*). "Not right now" penalty-free + no-decay-on-absence. Honest status (depth 0 = neutral "Unreviewed," never red). Data-sovereignty needs **material** mechanisms ("board seats without infrastructure control is advisory theater"). Non-crypto org-vouching path that does **not** park low-resource users at bottom weight (the design-justice inversion).

---

## 2. Option A — Sequence by domain

**Thesis.** The launch-blocking force of G1/G2 is a property of the **threat model**, which is a function of the **domain** (FRAMEWORK §1B:41: "For policing data, the GTFO-ICE threat model … is what makes this base launch-blocking"). On a domain naming no officer/incident/community-member, that force is absent. So ship the *same* write mechanism on a **cold domain** first (curriculum, methodology, public-document/policy annotation), prove the full stack cheaply, and **graduate** to policing data behind a named gate. A **path to** the goal, not a substitute.

**Mechanism.** Pseudonymous write on cold content; **strict per-domain identity isolation** (no shared server-side key between cold and policing partitions — a fail-closed content classifier routes passages); `enrichment.*` carries the public de-identified read-model, the APCG write-model carries any linkage; revision-lineage mints new objects. **Graduation gate (GG-1..GG-5):** policing write unlocked only when operator-blind crypto (=Option B's job) lands, funded moderation (=Option C's job) is secured, a **second, policing-specific** kill-test passes, the Sybil fix lands, and the attorney signs.

**Gate-by-gate (for POLICING data unless noted).**

| | Verdict | Note |
|---|---|---|
| G1 | **FAIL** (cold: CONDITIONAL) | Sequencing does *not* solve policing G1; the **relinkage bridge** (a shared key turning the easy-to-subpoena cold table into a deanonymization oracle for policing contributors) is its scariest failure mode. |
| G2 | **FAIL** (cold: PASS) | Cold domain has a zero-labor floor (no dispute panel to brigade; worst case is an offensive comment on a lesson plan). Policing still needs funding. |
| G3 | **UNMET**, live KILL risk | Cold kill-test has **near-zero transfer validity** to policing (different community, no GTFO-ICE fear) — A concedes this is "the deepest limit." Needs its own policing kill-test. |
| G4 | CONDITIONAL | Domain-independent; the unlanded DESIGN §3 bridging-gate fix. |
| G5 | PASS + residual | Honest own-goal: cross-domain participation *enlarges* the stylometry corpus. |
| G6 | **PASS** | By construction. |
| G7 | CONDITIONAL | Org-vouching must not become the *only* policing on-ramp (re-inverts design justice for the highest-stakes content). |

**Tradeoffs.** (1) Decouples the blockers so a real write layer ships *now* — but on a domain A itself calls "not the GTFO-ICE self-coordination tool that motivated the project." (2) **Transfer risk**: the pilot de-risks the *engineering + kill-test methodology* but **not** policing demand, harm-sufficiency, crypto feasibility, or the adversary (peer-reviewed: reputation/trust "does not transfer easily across contexts," Springer/*Electronic Markets* 2023, T2). (3) Two partitions add infrastructure + a single misclassified passage or shared key collapses the G1[cold] argument.

**Sources (tiered, full list in the option file):** FRAMEWORK §1B/§6 (T1); reputation-non-transfer (T2); staged annotation rollouts Hypothes.is/Wikipedia (T3); Narayanan open-world stylometry ~20–35%@100k authors (T2, *corrected down* from an overstated "85–98%").

**Honest probability + biggest risk.** Cold-domain write **~55–65%** (gated on the cold kill-test); **policing-data write ~10–20%** and *should* be (gated on GG-1 crypto + GG-2 funding + GG-4 kill-test + sign-offs). **Biggest risk:** the relinkage bridge — any shared key makes the cold table a 23andMe-style oracle for the protected population.

---

## 3. Option B — Operator-blind crypto (local-first + arch (b) + ZK reputation)

**Thesis.** Solve G1 head-on so the operator holds **no map to seize, ever**. The only option that can clear the otherwise-unconditionally-fatal G1 for policing data **by construction** — and the only one whose *end-state* is plausibly open.

**Mechanism.** Master secret generated/held **in-browser** (never leaves the device); per-passage child keys **HD-derived** (BIP32-style) → public child keys mutually unlinkable without the master; reputation presented as a **portable anonymous credential / ZK proof** (Idemix/AnonCreds/BBS+) of "tier ≥ T" without revealing which account; server stores **only per-passage public keys + tier labels** — no master→child map, no relink map. **Moderation-by-tier** (the G2 pairing): anon-tier writes are *invisible until N-of-M reputation-tier co-sign* (code-enforced fail-closed-to-invisible). Non-crypto/low-resource users via org-vouching (arch (c)). **Credential issuance is the Sybil bottleneck** (G4).

**Gate-by-gate (POLICING data).**

| | Verdict | Note |
|---|---|---|
| G1 | **CONDITIONAL → reachable PASS (uniquely)** | No map exists to subpoena. Conditional on **blind issuance** (VOPRF/CL closes the issuer-log seam) + metadata hardening + the attorney signing the specific design. "G1 is the entire reason Option B exists." |
| G2 | **CONDITIONAL — optimistic (closer to FAIL)** | **B-KILL-2 (pre-mortem's strongest catch, orchestrator-confirmed against §3:152):** the code enforces only *that N keys signed*, not *whether the content is safe*; the safety judgment (co-sign, revocation) is **unfunded human labor**, which Property-2 forbids. Defensible only if read as a *harm-exposure bound*, not a *care* function. |
| G3 | **UNMET** + a B-specific in-browser-ZK feasibility spike | Sequence the cheap technical GO/NO-GO before any build. |
| G4 | CONDITIONAL (most natural) | Issuance gated by org-budget/bridging closes 15×0.10 structurally. |
| G5 | **PASS** (also vs operator) + stylometry residual | Strongest pseudonymity of the three. |
| G6 | **PASS** | By construction. |
| G7 | CONDITIONAL | **Strongest data-sovereignty** (local-first = material control) **but builds the design-justice inversion by construction** (privacy for capable devices; prepaid-phone users at anon 0.01). Fixes (SVR2 PIN-recovery, org-weighted vouching) are real but net-new builds. |

**Feasibility (the make-or-break).** ZK is feasible **iff built as a credential-SHOW, not a general SNARK.** Best case **~8–10 ms / 272-byte BBS proof** (Dyne/Zenroom, T3, native single-core); deployed on phones (IRMA/Yivi, T3 — *caveat:* uses a keyshare server that re-introduces a server in the loop, a G1 seam to close). Worst-case stacked WASM×mobile estimate **~100–600 ms** (capped MODERATE — never measured on a worst-case prepaid device). **Danger regime to avoid:** general Groth16/snarkjs = **832 ms–60 s + memory failures** (T2). **Pre-registered GO threshold:** median ≤1.0 s / p95 ≤2.5 s / ≤150 MB on a ≤2 GB prepaid Android.

**Tradeoffs.** liveness↔safety (tier-gating delays anon writes); inclusion↔self-sovereignty (the inversion is B's biggest equity risk); heaviest build/audit — but the only one that makes G1 *signable*.

**Honest probability + biggest risk.** **~25–35%** (the ~65–75%-won't-ship base rate is largely *unchanged* — B fixes G1, not G2/G3). But B is the **only** path on which >0% is reachable at all (the attorney blocks arch (a) outright). **Biggest risk is NOT the crypto — it is G2 funding + G3 demand, the gates B doesn't touch.**

---

## 4. Option C — Move the trust (partner/federation custody + mediated write)

**Thesis.** Route identity and/or publication through **community-rooted partner org(s)** so GeoPulse-the-operator holds nothing, and so the moderation labor is a **funded partner function** — the framework's actual G2 unlock ("**staffed/funded**," §4:178; *not* "partner-mediated," a label this engagement corrected against the primary). Ships **soonest**, but **mediated**.

**Mechanism.** (i) **Custody:** either *no map at all* (client keys; partner issues only a blind credential) or a *genuine non-colluding threshold/MPC/Shamir split* across legally-independent orgs so no single party can relink; (ii) **async partner-mediated publication:** contributions go to a funded/staffed partner who reviews and publishes (human-in-the-loop). **Federation:** multiple orgs run their own intake. Sybil via org-vouching + cross-org bridging.

**Gate-by-gate (POLICING data).**

| | Verdict | Note |
|---|---|---|
| G1 | **CONDITIONAL — either laundered or collapses into B** | A *single* partner holding a plaintext map is "just as subpoenable as GeoPulse" (relocates 23andMe risk to a *more*-fragile org). Threshold custody is defeated by **coordinated same-jurisdiction subpoena** (Chicago-rooted orgs are plausibly all in-jurisdiction). The only *clean* variant (no-map issuance) **is** Option B. C's distinctive add is *legal* hardening (privilege) — verified **"real but narrow"** (privilege waived by third-party sharing). |
| G2 | **CONDITIONAL — C's strongest gate** | Funded partner-staffed review is the explicit "staffed" unlock. **Conditional on a *named, funded, mission-aligned* partner** — re-fails if it falls to unfunded volunteers (Mastodon failure mode, T2). |
| G3 | **PASS-able** | Partner-as-recruiter is a genuine positive for the concierge window. |
| G4 | **PASS-in-design** (strongest Sybil story) | Vouching + cross-org bridging; 15 tabs = anon-tier only. |
| G5 | PASS + residual | Mediation only marginally reduces the corpus. |
| G6 | **PASS** | By construction. |
| G7 | PASS-story + gatekeeper hazard | **Strongest material sovereignty** (partner holds infrastructure) — but the same partner can silently suppress/shape; "material control by an unaccountable intermediary is sovereignty for the *institution*, not the contributor." Route-around needs ≥2 funded independent orgs. |

**Tradeoffs.** (1) **Partner dependency** — C doesn't remove the blocking risk, it *relocates* it from "can IDEP build crypto/fund labor" (no) to "can IDEP recruit funded mission-aligned orgs" (maybe); every CONDITIONAL is an unsecured external "yes." (2) **Mediated, not open** — a real haircut on the self-coordination telos; the "evolution toward open" is gated and "may never arrive." (3) **Funding realism** — must *name* the line (partner's existing mission, e.g. a police-accountability nonprofit reviewing police-data annotations as core work; or a secured grant — SecureDrop-style intake is funded at 60+ orgs), not assume it.

**Sources (tiered):** FRAMEWORK §3:152/§4:178/§8 item 4 (T1); Shamir secret-sharing (T2); SecureDrop org-mediated model (T3); CPDP/Invisible Institute, Ada Lovelace/ODI data trusts (T3); Mastodon moderation-labor failure (T2); attorney-client privilege doctrine (T3, *an unverifiable case cite was removed*).

**Honest probability + biggest risk.** **~45–60% for a mediated Stage-0 write *if* ≥1 funded independent partner commits**; collapses to the ~65–75%-won't-ship prior (read-only, identical to A/B) if none does. **Biggest risk:** partner **non-commitment** — partnerships are **un-evidenced** in the source material (Invisible Institute appears only as a §8-item-4c *input* reviewer, not a committed custody/moderation partner); **IDEP cannot execute this unilaterally.**

---

## 5. Cross-option findings (validated)

- **Manufactured agreement: NONE (verified).** Convergence is **fact-driven** — each shared point (G6 PASS + `captured_by` fixed; G5 disclosed-residual; G4 unlanded; G3 unmet; G1 arch-(a) attorney-unsignable) independently verifies against the primaries; the shared gate framing routed all three to the same sources. **Residual concern:** ship-probability *magnitudes* are mildly self-anchored to the prior "65–75%" base rate (each lands just above it). **Trust the ordering, discount the magnitudes.** No author marked a PASS the primary calls FAIL.
- **Gate backsliding: CLEAN.** No author committed a prohibited backslide (no "stylometry solved," no single-partner-map-as-G1, no board-consent-sufficient, no G6-implies-safe-write, no flags-close-G4). C even corrected the charge prompt's framing against the primary. A point in all three authors' favor.
- **Composability: WISHFUL as a simultaneous stack; GENUINE as a sequence.** A naive **B+C** inherits the worst of each: it still fails **G3** (neither generates demand), and its ship probability is the *product* of B's unrun-ZK risk × C's un-evidenced-partner risk × the shared empty-room risk — **lower** than C alone.
- **The deepest open problem — B↔C conflict (undesigned in all three):** **funded human moderation requires reading content; operator/partner-blindness requires not persisting a readable record.** You cannot human-review a doxxing annotation you cannot read. Candidate reconciliation (in *none* of the files): **transient-readable, never-persisted, SecureDrop-style challenge-before-disclosure on credential-gated submissions** — this must be designed before an open *and* moderated policing write is conceivable.

---

## 6. Recommendation — a sequenced roadmap (not a single option, not a stack)

> **Reframe (§§9–12):** under the CDSO-controlled ladder, this roadmap is **the mechanism sequence a *police-content rung* executes** once a CDSO has decided (by the §10 veto-protective method, behind the §9 gates) to climb to it. It is **not** the path the *informational* validation layer takes — that ships now as the default posture (§9), no kill-test gating, because its threat model names no officer/incident/community member. Read "the write half" below as "the **police-content** write rung"; the kill-test, the B-track, and the C-track are the rung's prerequisites.

The honest answer to "make the [police-content] write rung viable" is an **ordering**, whose first step is the cheapest and most decisive:

**Phase 0 — the cheap decisive gate (do FIRST, before any architecture).**
Run the **pre-build concierge kill-test on a REAL POLICING passage** (FRAMEWORK §6 — Tier 0 only, no microservice, no crypto), fusing **A's pre-build discipline** with **C's partner-as-recruiter** strength. **Pre-register + timestamp-publish the 4 operational definitions** before the window. **A null result is a KILL** → ship the read-only + individual-data-rights layer and stop (FRAMEWORK §6:229 — this kills the *grail claim*, **not** IDEP's value; read-only is the framework's own directed outcome, not project failure). This is the highest-expected-value step in the entire analysis: near-zero cost, gates everything downstream, and doubles as C's partnership due-diligence. Guard explicitly against sunk-cost relabeling of a null.

**Phase 1 — only on a kill-test PASS: pursue the two hard prerequisites IN PARALLEL (independent, different owners).**
- **B-track (G1):** run the in-browser-ZK **GO/NO-GO spike** on a worst-case prepaid device (days, cheap); verify the **blind-issuance ↔ Sybil-resistance** composition (the single highest-leverage thing to confirm). NO-GO → B is not viable on inclusion-target devices; fall back consciously.
- **C-track (G2):** secure a **named, funded, legally-independent partner** with policing-annotation review in-mission. This is the load-bearing external dependency; start it early; treat its failure as an honest read-only signal.
- **Shared:** land the DESIGN §3 **Sybil fix** (G4 depth-tier bridging gate); resolve the **G7 non-crypto inversion** + the **D3 depth↔confidence** tier vocabulary.

**Phase 2 — the undesigned reconciliation (the real research problem).**
Reconcile **B's operator-blindness with C's funded moderation** (transient-readable / never-persisted / challenge-before-disclosure on credential-gated submissions). Until this is designed, the achievable ship is **B's co-sign-gated surface OR C's mediated surface** — a **conscious choice of which conjunct to relax**, made explicitly, not by drift.

**One-line path:** *Run the policing-data kill-test now (A-discipline + C-recruitment — cheap, decisive); on a PASS, pursue B's ZK-spike (G1) and C's funded-partner (G2) in parallel; treat the B↔C blindness-vs-moderation reconciliation as the gating open design problem; and if the kill-test is null or no partner commits, ship read-only honestly — the framework's own directed outcome, not failure.*

**On partners — avoiding cart-before-horse (a distinction the roadmap depends on).** There are **two different partner roles**, and conflating them *is* the cart-before-horse error:
- **Phase-0 role = light, exploratory recruiter/host.** A community partner that helps surface the kill-test passage to a real constituency and channels out-of-band responses. This is a *relationship + recruitment* role — **not** a committed funded-moderation MOU. It is the *horse*: you cannot honestly run the policing kill-test without real community reach, and the kill-test is precisely the instrument that prevents building before demand is proven.
- **Phase-1+ role = heavy, funded custodian / co-moderator** (C's G2 dependency). This is the *cart*: a named, funded partner whose mission covers ongoing review. **Do not commit it before the kill-test passes** — that would be building the funded-moderation apparatus for a surface not yet shown to be wanted.

Approaching **two** community orgs *jointly* (e.g. **Invisible Institute + a South Side partner**) is well-aligned with the analysis even at the exploratory stage: it seeds the **≥2-independent-org** structure C needs for both **G7 route-around** (no single gatekeeper can silently suppress) and a **non-colluding threshold** posture for **G1** — while keeping the Phase-0 commitment light. The exploratory approach *is* the horse; the funded MOU is the cart.

**Ranking (two questions, two answers):** against the **literal goal** — **B > C > A** (B is the only G1-honest, plausibly-open endpoint). Against **near-term ship of something real** — **C > A > B** (C ships a mediated surface *if* a partner commits). The roadmap above is what reconciles them.

---

## 7. What this means for the "load-bearing" reframe

The write half is **not** abandoned and **not** indefinitely gate-locked. It is **viable as a sequenced path**, and the first gate (the policing kill-test) is cheap enough to run **now**. What the analysis honestly establishes is that **the literal open-policing-data write is not a near-term ship by any architecture** — so the owner's decision is *which conjunct to relax while the prerequisites mature* (cold domain via A / co-sign-gated via B / mediated via C), with **B as the only architecture whose end-state is the literal goal**. The cheapest way to learn whether any of this is worth building is to run the kill-test — and a null there is information, not failure.

> **Under the CDSO ladder (§9), "which conjunct to relax" is not a one-time owner call — it is a per-rung CDSO decision.** A CDSO that decides to climb to a police-content rung chooses, by the §10 veto-protective method and behind the §9 gates, *which rung mechanism* to invoke: B's co-sign-gated surface (relax *open*), C's mediated surface (relax *open + self*), or hold at the read-only/informational default posture (climb no further). "B is the only architecture whose end-state is the literal goal" survives intact — it simply becomes "B is the only rung mechanism that can *eventually* reach open policing self-coordination" (the top of the ladder, reached only when the §8(a)/(b) step becomes credible). The owner's job is to build the ladder and its gates honestly; the *climbing* is the community's.

**Confidence calibration.** Gate verdicts + disclosures: HIGH (independently re-verified). Ship-probability magnitudes: MODERATE (motivated; trust the ordering). ZK worst-device latency, partner availability, the B↔C reconciliation: MODERATE/UNVERIFIED — the named Phase-0/Phase-1 spikes exist precisely to resolve them cheaply before any large build.

---

## 8. The B↔C reconciliation, in full — the operator-blindness / funded-moderation quadrilemma

> **FLAG 2 — this "quadrilemma" is OUR construction by ANALOGY, not a formal theorem.** No 4-way impossibility proof exists, and none is claimed. We argue by analogy to established results: **Zooko's triangle** (identity; Wilcox-O'Hearn 2001 — a conjecture, partly defeasible); **Masnick's Impossibility Theorem** (moderation-at-scale, itself explicitly modeled on **Arrow** — Techdirt 2019, an *essay*, not peer-reviewed → MODERATE as a formal claim) and **Gillespie**, *Custodians of the Internet* ch.4 (2018); **Fishkin's deliberative trilemma** (equality/participation/deliberation); **Buterin's scalability ("blockchain") trilemma** (a sibling pick-any-three framing — verified at Buterin's own 2021 primary, MODERATE-HIGH); and the peer-reviewed privacy↔visibility leg, **"Bugs in our Pockets"** (Abelson et al., *J. Cybersecurity* 2024, T2/HIGH). Treat the table below as a **reasoning aid for what each ladder rung gives up**, not a derived impossibility.
>
> **Under the reframe (§9), this entire section is the tradeoff space of *one ladder rung* — the police-content rung** — the point where the operator-blind ↔ policing-visibility leg bites hardest. Informational-content rungs do not touch the policing leg at all, which is why the default posture (ship validation on non-police content, §9) is safe without any of this, and why the police-content rung escalates to the §10 veto-protective method and the three §9 gates.

This is the deepest open problem and the reason the path is a **sequence, not a stack**. Stated precisely:

- **B clears G1** by guaranteeing that **no readable record linking a contributor to their content persists** anywhere a subpoena/breach/bankruptcy can reach (operator-blind: no relink map, ideally no persisted plaintext tied to a durable identity).
- **C clears G2** by having a **funded human read each contribution** and decide whether it is safe to publish — the only thing that reliably catches the doxxing-a-named-officer / targeted-threat case that code cannot adjudicate on policing data.

**The tension:** to moderate, a human must *read* the content; to be operator-blind, the system must *not persist* readable content linkable to a contributor. Naively stacking B+C re-creates, **at the partner**, a readable "who-submitted-what" record — a softer version of the very map G1 forbids, now subpoenable from the partner. So B+C done carelessly **re-opens the G1 surface B closed.**

**It is not a hard contradiction — content-moderation and identity-linkage are separable.** Candidate reconciliations (none yet designed in the deliverables; all MODERATE-confidence):
1. **Ephemeral review (transient-readable, never-persisted):** the moderator sees content in a review UI, decides publish/reject, and the system never stores content tied to a durable identity. Published → public with a per-passage pseudonym only; rejected → discarded. No persisted content↔identity map. *Residual:* the moderator is transiently a "knows-the-content" node, and the **decision record itself** must be engineered to carry no relinkable identifier.
2. **SecureDrop-style compartmentation:** submissions arrive under a per-passage credential; intake is designed so even the receiving org cannot link a submission to a persistent source (SecureDrop model, T3 — *caveat:* built for whistleblower documents, not real-time annotation; the analogy is partial).
3. **Sanction by credential revocation, not relinkage:** a repeat abuser is handled by **revoking the credential** (kills future use) rather than linking their past passages — so actor-level sanction works **without** the cross-passage map B forbids.
4. **Code pre-filter + human-on-escalation:** B's tier-gated visibility bounds the unmoderated surface by code; a funded human reads only escalated/flagged cases, transiently — bounding both labor (G2) and readable-content exposure (G1).

**The harder truth — a quadrilemma.** Even a perfectly operator-blind *moderated* pipeline is **mediated, not open.** You can have any **three** of {operator-blind, open, funded-moderated, policing}, not all four near-term:

| Combination | What it is | Fails |
|---|---|---|
| operator-blind + open + policing | **B alone** | **G2** — co-sign safety labor is unfunded (B-KILL-2) |
| operator-blind + moderated + policing | **B+C via ephemeral review** | **not open** (a pre-publication human gate) |
| open + moderated + policing | **C with operator-readable intake** | **G1** — readable map persists |
| operator-blind + open + moderated | **A** (non-policing domain) | drops **policing** |

So the reconciliation **buys "operator-blind + funded-moderated + policing"** — a real, gate-clearing, *shippable* target — but it is **mediated**. Reaching **open** policing writes additionally requires either (a) a code-enforced safety floor strong enough to moderate adversarial doxxing **without** humans (not credible today), or (b) post-hoc moderation (publish-then-takedown) with a **funded** fast-takedown team — which still needs G2 funding and accepts a live-harm window. **That last step is the genuine open research problem; everything before it is careful engineering.** This is why "open self-coordination on policing data" is the *destination*, reached by relaxing "open" first (ship mediated, operator-blind, funded) and re-earning it only when (a) or (b) becomes credible.

---

## 9. The reframe in force — Option A as POSTURE + a CDSO-controlled staged-opening ladder

*Net-new authored design (this session). §§1–8 are the validated substrate; this section re-homes their result.*

**Frame.** Option A stops being a domain *bet* ("ship on cold content, graduate later") and becomes the standing **posture**: the participatory **validation** layer's default home is **informational / non-police** content. The read-only layer is already the Phase-1 plan (DESIGN §0); when a *write* validation surface ships, it ships **here first**, on content whose threat model names no officer, incident, or community member — so the launch-blocking force of G1/G2, which is a property of the *threat model* (FRAMEWORK §1B:41), is absent by construction. No kill-test gates the informational posture.

**Opening police content is a separate decision — and it is not GeoPulse's to make.** It belongs to **CDSOs** (Community Data Stewardship Organizations — GeoPulse's shipped governance unit: a CLT-style tripartite board + community veto, `03-CDSO-Model.md`), taken as a **staged ladder**. Per fractal subsidiarity (`CDSO_FORMATION_TOOLKIT.md:728`: "No higher governance layer can override these decisions without the CDSO's explicit, revocable consent"), each CDSO decides:
- **whether to climb at all** — including *never*; read-only/informational is a legitimate terminal state, not a failure;
- **the pace / sequence** of rungs;
- **the operating rules once open** (moderation, dispute, signal classes);
- **the per-CDSO / federated scope** — federation is voluntary and revocable (`:729`), so a federation cannot push a CDSO up a rung.

**B and C are recast as RUNG MECHANISMS, not competing architectures.** At a police-content rung, the ladder may invoke **B** (operator-blind crypto — the only mechanism that clears G1 for policing data by construction, §3) and/or **C** (a funded, mission-aligned partner — the G2 unlock, §4). The §6 Phase-0/1/2 roadmap *is* the mechanism sequence such a rung executes: kill-test first; on a PASS, B's ZK-spike and C's funded partner in parallel; and the **B↔C content-readability conflict (§5/§8) is that rung's gating open design problem** — it lives here, on the police-content rung, not as a doc-level dilemma.

> **FLAG 1 — method-pluralism + this ladder are NET-NEW design, desired-but-UNBUILT. Do NOT cite the shipped CDSO or the distributed-democracy programme as already providing them.** Verified against primaries this session: (i) the programme's decision *procedure* is a literal **STUB** on an **unfrozen** basis — the deliberative-democracy discipline card is titled "(STUB)", its completion BLOCKED on a bibliography import + a collaborator, and `basis_frozen` STAYS FALSE (`SYNTHESIS_gateL.md:25`); (ii) the **shipped CDSO is a single PRESCRIPTIVE design** — one `templates: ['Governance Design']`, a tripartite board + community veto, **no method selector** (`StartCdso.tsx:108-112`); it varies **threshold/veto** by decision type (`03-CDSO-Model.md:52-58`), not method *family*. The ladder is a **composition of existing primitives** (subsidiarity + DARK-until-threshold + the decision-rights matrix); the method matrix (§10) is a **scaffold to author**. Both are well-motivated by the primaries and specified by neither.

**Three hard gates are baked into every rung** (escalating with stakes; all three are the substrate programme's *own* flagged requirements, not our inventions):

- **Gate R1 — DARK-until-threshold.** No rung opens — *informational or police* — until the governing board crosses a **stated threshold** (minimally ≥ functional majority of seats filled) **AND ≥1 real CDSO is operating and has consented to report back** (programme BR-6, `SYNTHESIS.md:163`; Charter D-D). The product menu stays dark until a community-led board exists to turn it on. **No board, no rung.**
- **Gate R2 — placebo-null BLOCKING gate (+ live HALT).** A rung's "the community validated this" signal must be **referent-backed, not metric-backed**: random/bot micro-acts must **not** yield coordination structure above chance (programme blocking gate, `SYNTHESIS.md:184`; B-9). No points/streaks/leaderboards as the *source of meaning* (this also satisfies G7's beneficiary test, §1). If the placebo-null fails — if manufactured/astroturfed activity is indistinguishable from real validation — the rung **halts**. Most dangerous on contested police content.
- **Gate R3 — IRB wall.** **No real-human participation or report-back on any rung precedes IRB** (programme Phase-4 gate, `00_CHARTER.md:126`). Method-pluralism is being designed on a substrate that is itself pre-freeze; the wall keeps the design honest about that.
- **Police-content escalation.** A police-content rung inherits **DUA-grade irreversibility** (police-data annotation, once shared/validated, can't be unshared). Its *opening decision* therefore escalates from the lighter informational method to the **veto-protective method** (§10, DUA row): high-consensus + an affected-community-segment veto / sociocratic consent. Its *mechanism sequence* is the §6 roadmap; its *tradeoff space* is the §8 quadrilemma.

**Ladder schematic** (illustrative; a CDSO authors its own rungs — content-class × validation-scope × per-CDSO opt-in):

| Rung | Content class | Opening method (§10) | Rung mechanism (§§2–4) | Gates |
|---|---|---|---|---|
| **0** | Read-only / individual-data-rights (all content) | n/a — the default posture (FRAMEWORK's first on-ramp) | — | — |
| **1** | **Informational write** (curriculum, methodology, public-document/policy annotation) | Deliberative + delegated (forum sets rung conditions) | direct pseudonymous write (no police threat model) | R1 · R2 · R3 |
| **2** | **Sensitive non-police** (affected-community consent required) | Deliberative + **consent of the affected community** | B optional · C optional | R1 · R2 · R3 |
| **3** | **Police content** | **DUA-grade veto-protective** (§10) | **B (operator-blind) + C (funded partner); B↔C reconciliation required (§8)** | R1 · R2 · R3 + escalation; §6 roadmap; kill-test first |
| **4** | **Open police self-coordination** | veto-protective + standing review | B end-state + §8(a)/(b) safety floor | all + the genuine open research problem (§8) |

Rungs are **CDSO-local and revocable**: a rung can be re-closed (subsidiarity gives the CDSO standing), and a CDSO may stop permanently at any rung — Rung 0 included.

---

## 10. Decision-type × method-family matrix — authored design (NOT a found artifact)

> **FLAGS 1 + 3.** This matrix is **net-new** (FLAG 1), and the decision-property→method mapping is **OUR synthesis, stated by no single source** (FLAG 3). It **generalizes** the shipped decision-rights matrix — which varies the *vote threshold / veto* by decision type (`03-CDSO-Model.md:52-58`: majority / 2/3 / 2/3 + ratification / community-segment veto) — to vary the **method *family*** by decision type, drawing the method vocabulary from the programme's STUB bibliography wishlist (consensus/consent, sortition, liquid/delegative, deliberative polling, participatory budgeting, social-choice — `discipline_card…:18-24`, un-imported). The in-grain precedent: GeoPulse already varies mechanism **by scale** (`FRACTAL_COMMONS_MODEL.md:17`: "the principle … is the same; the mechanism (board vote vs. treaty ratification) differs"); **scale→type is the natural extension.** The mapping is defensible from **Ostrom** (graduated/nested; principles 3/5/8), **Arrow** (no aggregation rule is universal → method must vary), **Fishkin** (deliberation↔participation tradeoff), and **PolicyKit** (one substrate, many methods — UIST 2020) — but it is a **grounded design synthesis, not a literature finding.**

| Decision type | Candidate method family | Driving property |
|---|---|---|
| **DUA** (external party uses community data) | **Veto-protective**: high-consensus + affected-community-segment **veto** / sociocratic consent (≈ the shipped "consent negotiations" cell, `03-CDSO-Model.md:57`) | High stakes + **low reversibility** (shared data can't be unshared); the affected community must be able to bind |
| **Opening content for validation** (the ladder rung) | **Deliberative + delegated**: a forum sets rung conditions, execution delegated; per-rung gate | Reversible-ish / pilotable for *informational* content → lighter method; **police-content rungs inherit DUA-grade irreversibility → escalate to veto-protective** |
| **Operating rules once open** (moderation, dispute, signal classes) | **Majoritarian board vote / liquid delegation** to a working group; revisable on cadence | Reversible + iterative → fast, low-ceremony, revisit quarterly |
| **Federation / scope** (join a federation; interop) | **Consent + explicit REVOCABLE opt-in** (already specified, `CDSO_FORMATION_TOOLKIT.md:728-729`) | Sovereignty-sensitive; **exit must remain** → voluntary, never majority-imposed |
| **Calibration** (discipline / strain / score thresholds) | **Sortition panel or expert-delegated + community RATIFICATION** | Technical + low day-to-day salience → delegate to a capable subset, ratify for legitimacy |

**Method-selection-per-type is itself a CDSO choice (meta-pluralism).** The shipped model hard-codes the meta-choice as "tripartite board + veto, always"; making *which method governs which decision type* a community decision is the net-new move. The rows above are a **default starting menu** a CDSO may adopt, amend, or replace — not a prescription. (The owner-open items — the **DESIGN §3** Sybil fix, depth carry-over on accepted revision, the calibration knobs — all live in the **Calibration** row, decided by sortition/expert-delegation + ratification rather than set by the operator.)

---

## 11. Identity at each rung — Zooko's triangle + CDSO-local petnames

The identity requirement (DESIGN §4; G4/G5) is a **trilemma**, mapped onto **Zooko's triangle** (Wilcox-O'Hearn 2001): of *decentralized / secure / human-meaningful*, pick ~2.
- **operator-blind** ≈ *decentralized* (the platform cannot deanonymize contributors);
- **usable pseudonyms** ≈ *human-meaningful* (low-friction, memorable, reputation-bearing);
- **Sybil-resistant** ≈ *secure* (one-person-one-voice; resists sockpuppet flooding of validation).

You cannot maximize all three near-term: operator-blind + Sybil-resistant forces costly/centralized proof-of-personhood (kills usability or blindness); operator-blind + usable invites Sybils; Sybil-resistant + usable tends to require an operator who can see/link identities — exactly the **G1 relink map**.

**The escape is petnames (Stiegler/Miller): drop GLOBAL human-meaningful names; keep CDSO-LOCAL trusted pseudonyms.** Per-community identity scoping, not platform-global identity — which **dovetails with the per-CDSO ladder**: identity is scoped to the same unit that governs opening, and composes with B's mechanism (HD-derived per-passage keys, ZK reputation-tier proofs) at the police-content rung. **Cap:** Zooko's triangle is a conjecture, partly defeasible (Namecoin-style "cheats") — a strong heuristic, not a proven impossibility (MODERATE on the impossibility; HIGH on the framing's existence/content).

---

## 12. Limits the design must respect + honesty caps + verified literature

**The substrate programme's OWN flagged risks (carry these — they are its self-critique, triangulated where noted):**
1. **Advantage-amplification / Matthew effect** *(strongest, most decision-relevant)*: a uniform participation layer **widens the absolute participation gap**, because it lowers the activation threshold uniformly on unequal baselines (`DEVPSYCH.md:99`; B-10; SR-2). For police content, the validators who show up may be the already-resourced — the wrong skew for contested data. *Design response:* **who self-selects OUT is a named, measured outcome** of every rung, not an afterthought.
2. **Frame-restriction — a participation layer cannot self-validate** (`SYNTHESIS.md:237`, SR-1; Gate-L SOC FAIL): opening a rung is **not evidence it was right to open it.** "Democracy works" is a coordinate-restriction artifact unless anti-democratic coordinates are full coordinates. *Design response:* the ladder's success criterion is **coordination-change on a real referent, never engagement volume** (= Gate R2).
3. **Placebo-null** = **Gate R2.**  4. **Riggability / outcome-conditioned sampling** is the programme's **#1 methods risk** (`00_CHARTER.md:116`; `ECON.md:23,37`): a kill-switch used as a halt condition is "near-theatrical," and survivorship sampling manufactures agent-locus. *Design response:* pre-register the kill-test's 4 operational definitions + decision rule **before** the window (§6 Phase 0); guard against sunk-cost relabeling of a null.
5. **DARK-until-threshold** = **Gate R1.**  6. **IRB wall** = **Gate R3.**  7. **Foundational immaturity** *(carry as context)*: the decision *mechanism* is a STUB, the CDSS basis is **unfrozen**, the bibliography import is undone — method-pluralism is being designed on a pre-freeze substrate. This is *why* the §10 matrix is authored as a scaffold, not wired to the programme.

**The three honesty caps, consolidated (do NOT soften):**
- **FLAG 1** — method-pluralism + the staged-opening ladder are **NET-NEW / desired-but-UNBUILT**; the shipped CDSO is single-prescriptive (board+veto), the programme's procedure is a STUB on an unfrozen basis. Never cite either as already providing this. *(§9, §10.)*
- **FLAG 2** — the "quadrilemma" is **OUR analogy, not a 4-way impossibility proof.** *(§8.)*
- **FLAG 3** — the decision-property→method mapping is **OUR synthesis**, stated by no single source; grounded design, not a citable finding. *(§10.)*

**Verified literature (pre-publication check — `review/_source-verification-2026-06-01.md`; three prior MODERATE/folk flags resolved against primaries this session):**
- **Roberts, *Behind the Screen* (Yale UP 2019)** — T2, **HIGH** (was T3/MODERATE/not-fetched; verified at the Yale UP primary). Funded moderation is real, costly human labor — grounds the G2 leg and the B↔C "a human must *read* content" premise.
- **Wikipedia graduated-trust** — T3, **MODERATE-HIGH** (was MODERATE/not-fetched; semi-protection, pending-changes, and the autoconfirmed 10-edit/4-day threshold verified at the policy pages). A real-world graduated-trust precedent for the ladder + the operating-rules method.
- **Buterin's scalability ("blockchain") trilemma** — T3, **MODERATE-HIGH** (was T4/folk-framing; **prior "no primary" overturned** — Buterin defines it in his own 2021-04-07 post). A sibling pick-any-three framing for the §8 analogy list (rhetorical reach only; below HIGH as a personal-blog primary).
- Other §8 anchors unchanged: **"Bugs in our Pockets"** (Abelson et al., *J. Cybersecurity* 2024) T2/HIGH; **Arrow** (1951) T2/HIGH; **Ostrom** (1990) T2/HIGH; **Gillespie** *Custodians* (2018) T2/HIGH; **PolicyKit** (UIST 2020) T2/HIGH; **Masnick** (Techdirt 2019) T3/MODERATE (essay, not peer-reviewed); **Zooko's triangle** + **petnames** T3 (conjecture; MODERATE on impossibility); **Fishkin** deliberative trilemma T2/T3 MODERATE-HIGH; **News Genius harassment** (Dawson/Bailey 2016) T3, n=1 cautionary anchor.

**Spec-safety (unchanged — PASS by construction).** All participatory data — validation depth, discussion, revisions, and any per-rung method/governance state — remains **additive under `enrichment.*` only** (hash computed over `target` alone → hash-inert; FROZEN set untouched). An accepted text revision **mints a NEW VCITE object** (`supersedes_vcite_id → result_vcite_id`), never mutating `text_exact`/`hash`. The ladder, the matrix, and the method state are **governance metadata, not VCITE schema** — they live in the APCG write-model + the `enrichment.*` projection (§5/DESIGN §5), so none of §§9–11 touches the spec. The one prior schema blocker, the `captured_by` enum, **is fixed** (`schema:35` = `["author","tool","model"]`; OV1 regression vector; suites green).
