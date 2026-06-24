# REGISTRY-OPTIONS — VCITE Network-Wide Identity + Attention Layer: Three Architectures, Gate-Tested

**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Status:** synthesis, independently re-validated. **Effort:** max.

**What this is.** A stress-test of the proposed VCITE-network-wide identity + attention layer against the
established governance gates (G1–G7 + the CDSO-ladder gates R1–R3 + the Matthew-effect), a sweep of the
decentralized-identity + attention prior art, and a convergence on **exactly three viable architectures —
CENTRAL / FEDERATED / SELF-SOVEREIGN** — each evaluated gate-by-gate, plus an honest adoption-strategy verdict
and a sequenced roadmap. Built from five specialist research axes (`research/R1..R5`), an adversarial
teacher-student pre-mortem (`review/pre-mortem.md`), the quote-backed gate reference (`research/R0-gates-and-priors.md`),
and the orchestrator's independent web-verification of every load-bearing external fact.

**Inputs read-first and inherited (not re-derived):** the GeoPulse write-layer corpus (the architecture
(a)/(b)/(c) crux, gates G1–G7, the WLO §6 roadmap pattern, the Zooko/petname framing); the FRAMEWORK bright
line + beneficiary test; the absurdity Round-3 report (`~/idep-strategy/absurdity-research/round3/FINAL-REPORT.md`):
the **"virality = legitimacy" hinge is dead for IDEP**, the **transfer-membrane** model (§4.4), and the
**"portable validator record (pseudonymous-but-verifiable)"** as the open thread this work inherits.

---

## 0. Executive verdict (read this first)

**The collision is real and it leads (anti-sycophancy §1).** As *literally stated* — "a centrally-managed
registrar of ID-hashes→profiles" — the proposal **IS architecture (a)**, the operator-held relink map, promoted
from one-project scope to **network scale**. That architecture was already rejected for sensitive data on **G1**
(no operator/single-party relink map reachable by subpoena/breach/bankruptcy; must be attorney-signable —
`WLO:36`). Centralizing does not relax G1; it **multiplies the blast radius**: one subpoena, breach, or
bankruptcy now exposes every participating project's contributors at once. The **23andMe** precedent is the
load-bearing, web-verified analogue (§2).

**But the benefits the owner wants do not require centralization (the reframe).** Frictionless portable
identity, recognition, cross-project continuity of voice, discovery/attention, and easy adoption are all
deliverable **without** the central custodial map — by an **operator-blind self-sovereign record** (the user
holds the key; the registrar is a *discovery index, not a custodian*) plus **per-CDSO identity scope** (petnames
/ pairwise DIDs). This is the same reframe move the write-layer engagement made: not "validate the registrar,"
not "drop it," but **find the excellent, gate-clearing version.**

**The convergent finding across all five axes + the pre-mortem:**

| Layer | Verdict | One-line why |
|---|---|---|
| **Record / identity** | **SELF-SOVEREIGN** (W3C VC/DID + per-passage ZK) | the only architecture clearing G1 by construction AND a steward-independent format (survives the registrar dying) |
| **Discovery / index** | **FEDERATED in *shape* (AT-Proto template) — but "economically hardened" is an UNSOLVED open problem** | a `getFeedSkeleton`-style decoupling is real; but federation has a **~99%-confirmed prior of recentralizing to whoever pays** — it buys censorship-resistance, NOT funding-independence |
| **Attention pool** | **A separate subsystem; a non-manipulative version exists ONLY as a low-reach opt-in directory** | the membrane to validation must be one-directional and **mechanically** enforced; reach-as-legitimacy is forbidden |
| **CENTRAL** | **Permissible ONLY single-project / non-sensitive / time-boxed** | G1's launch-blocking force is domain-dependent; ORCID is the live proof it is fine for a low-coercion domain — and fatal across the sensitivity line |

**The decisive reframe (from the pre-mortem, REC-1 — the single most important finding).** This is **NOT a
buildable stack; it is a conditional research agenda.** The architecture fork is *downstream* of a question that
is only **~20–35% likely** to resolve in the registry's favor: *does the VCITE standard even need an identity
carrier to spread?* The **cheapest, most decisive first step is FREE and builds nothing**: recruit 2–3 real
third parties (a newsroom, a lab, an AI pipeline) to emit conformant VCITE **with no identity layer at all**.
That probe gates everything. Building any identity architecture before it is "the Solid mistake" (§7–8).

**Decoupling + anti-hinge, honored throughout.** The attention pool and the identity/validation layer are two
subsystems, each optimized for its own function; the only coupling is a bounded, one-directional transfer
membrane (§6). "Virality = legitimacy" is not re-imported anywhere — reach feeds discovery, never legitimacy.

---

## 1. The proposal, the benefits, and the two binding constraints

**The proposal (owner's shape).** A centrally-managed registrar of ID-hashes→profiles; anonymous-by-default
(local anon ID only); optional sign-up with "identifying information of some kind" mints a **token** bound to an
account/profile; the VCITE protocol **auto-appends** the token alongside the local anon ID; **browsers detect**
whether a user has a token and include it per context; the registrar doubles as a **"pool of public attention"**
— a cross-project directory/feed of projects-in-progress and activity. Mental model: "Sign in with VCITE" IdP +
ORCID-style registry + an activity/discovery feed, wired into the protocol so identity travels with citations
across any project that drops VCITE in.

**The benefits the owner actually wants** (the thing to preserve through any reframe): **(B1)** frictionless
portable identity; **(B2)** recognition; **(B3)** cross-project continuity of voice; **(B4)** discovery /
attention; **(B5)** easy adoption (the bootstrap bet). Every architecture below is scored on which of B1–B5 it
keeps vs sacrifices.

**Binding constraint #1 — DECOUPLE virality/engagement from the participatory system.** The "pool of public
attention" must be architecturally separate from the participatory identity/validation layer; the only coupling
is a deliberate, bounded transfer membrane. Do not wire the attention feed into the identity registry.

**Binding constraint #2 — the "virality = legitimacy" hinge is REJECTED for IDEP** (Round-3 §4.2/§4.5, rec #7).
QF/broad-listening legitimacy collapses without Sybil-resistant uniqueness, which **collides with IDEP's
foundational "no identity-to-activity map" invariant** — the *same* G1 collision this proposal centers.
**Adaptation buys reach, not legitimacy.** The open thread this work inherits is the **portable validator record
(pseudonymous-but-verifiable)** — which §4C/§8 give a concrete (if unbuilt) form.

---

## 2. The collision, stated first (anti-sycophancy §1), and the domain-dependent carve-out (anti-sycophancy §2)

**Central registry = architecture (a) at network scale.** A3 defines (a) as "the server emits … a fresh
per-passage display pseudonym drawn from a **server-side random map** … and … a tier label" (`A3:117-119`); the
DESIGN comparison row reads "(a) operator holds map" with the explicit cost "The server is *trusted not to
publish the relink map*" (`A3:138`). For **policing data, architecture (a) is rejected for any write path** —
"its operator-held relink map is the GTFO-ICE exposure" (`DESIGN:171-172`) — and the digital-rights attorney the
framework requires (FRAMEWORK §8 item 4b) **cannot sign it** (`DESIGN:268`, confirmed `VALID:21`). Network scale
makes this strictly worse: the map becomes the relink store for *every* contributor on *every* participating
project, so one legal/insolvency/breach event exposes the whole network at once.

**23andMe is the load-bearing precedent — web-verified by the orchestrator (independent of the research team):**
- Chapter 11 filed **March 2025**; a two-stage auction (Regeneron **$256M**, then a reopened auction won by
  **TTAM Research Institute** — Anne Wojcicki's nonprofit — at **$305M**); sale of the genetic data of
  **>15 million customers**; closing filed **July 14 2025**.
- A coalition of **27 states + DC** (= 28 jurisdictions; the corpus's "28-AG" figure — precise form is "27
  states + DC") sued to block the data transfer absent explicit consent; the **court approved the sale as
  structured**, holding it did not violate privacy law. (Foley Hoag, 2025, T3; NY-AG primary, 2025, T4;
  reporting T3.)
- **The mechanism G1 names exactly:** board "we won't sell" promises did **not** bind — a bankruptcy court /
  trustee bypasses the board. "Board consent is *not* sufficient" (`WLO:36`) because a subpoena or bankruptcy
  reaches the map regardless. **A central ID-hash→profile map is precisely this movable asset.**

**But — anti-sycophancy §2, do not manufacture a problem — CENTRAL is genuinely fine for low-stakes domains.**
G1's launch-blocking **force is a function of the threat model, which is a function of the domain**
(`FRAMEWORK:41`; `WLO:48`: "On a domain naming no officer/incident/community-member, that force is absent").
**ORCID is the live proof** (§4A): a central registry of researcher identities is useful and uncontroversial
because scholarly authorship is a low-coercion domain. The defect is not centralization *per se*; it is
centralization *spanning the sensitivity line* — a shared central registry cannot be re-scoped per project, so
it inherits its **most-sensitive participant's** threat model.

---

## 3. The three architectures, formally

All three keep the attention `[FEED]` as a **separate component** with only a one-directional, bounded membrane
to the identity/validation registry `[ID-REG]` (constraint #1). They differ only in **who holds the
person↔key map** (full component diagrams in `research/R2-architecture-threat.md` Finding A).

| Proposed arch | = crux arch (corpus) | Operator holds person↔key map? | Blast radius if breached | Closest live system |
|---|---|---|---|---|
| **CENTRAL** (ORCID/Gravatar-style single registry) | **(a)** | **YES — one global map** | **the whole network at once** | ORCID (benign domain); Gravatar (the failure) |
| **FEDERATED** (many community-run registrars/relays) | **(c)** | YES — one per registrar | one community per breach; *same-jurisdiction coordinated subpoena collapses the set* | AT-Proto/Bluesky; ActivityPub/Mastodon; Nostr |
| **SELF-SOVEREIGN** (user holds keypair/DID; registrar = discovery INDEX) | **(b)** | **NO** (operator-blind) | nothing to surrender | W3C DID+VC; Nostr keys; Keyoxide/Ariadne |

**The prior-art validates the decoupling instinct and names the dominant failure** (`research/R1-prior-art.md`):
the closest working analogue to the owner's whole vision is **AT Protocol / Bluesky** — the only system shipping
all three of the owner's pieces *simultaneously and decoupled*: portable identity (DID + signed repo) ⟂ data
custody (PDS) ⟂ an open attention marketplace (feed generators via `getFeedSkeleton`). **No catalogued system
couples identity custody to its attention feed** — the owner's decoupling instinct is the prior-art norm, not a
novelty risk. The catalog's dominant failure mode (5 of 10 systems) is **economic recentralization**, not a
cryptographic break — and it is the load-bearing warning for the FEDERATED layer (§4B).

---

## 4. Gate-by-gate evaluation

**Reading the gates.** G1–G7 are the operational write/identity gates (derived from the framework's ONE
invariant — socioemotional health on a legal/safety base — not a co-equal taxonomy, `WLO:34`). R1–R3 are the
CDSO-ladder gates. The Matthew-effect is the substrate's #1 named risk. **G3, R1, R3 are
*sequencing/governance* gates that sit UPSTREAM of any architecture** — no architecture clears them; they gate
*when* anything may be built or deployed (see §8). The architecture-discriminating gates are **G1, G4, G5, G7,
Matthew** (G2 discriminates mainly via cost/funding; G6 passes for all three by construction).

### Master matrix

| Gate | CENTRAL | FEDERATED | SELF-SOVEREIGN |
|---|---|---|---|
| **G1** no operator relink map (domain-dependent) | **FAIL** sensitive / **PASS** low-stakes (arch (a); 23andMe; attorney-unsignable for policing) | **FAIL by construction** (single-partner map = subpoenable; threshold = same-jurisdiction subpoena; clean no-map variant *is* SS) | **PASS by construction** (operator-blind; nothing to surrender) |
| **G2** funded-moderation ship-block | **WOUND** (most expensive service + saleable-map liability; the feed's moderation is unfunded) | **FAIL-prone** (diffuses + *hides* moderation labor onto under-funded relays = the Mastodon failure R0 names) | **PASS-best for the index** (thin, ISRG-shaped, near-zero marginal cost) — but the *feed* is G2-blocked in all three → defer feed |
| **G3** pre-build kill-test / proven demand | **UPSTREAM** — gated by the format-carrier probe + policing kill-test (all three) | **UPSTREAM** | **UPSTREAM** |
| **G4** Sybil-resistant top tier | "solves" G4 only by being the G1 map (operator sees all) — a contradiction | per-CDSO Sybil-resistance possible, but each node is arch (a) | **CONDITIONAL — UNBUILT**: ZK + bridging is the right shape, but the four-way conjunction is the #1 open build (R-i) |
| **G5** per-passage pseudonymity (+ stylometry disclosed residual) | fails the *operator* half (operator relinks); OK vs other-users | per-CDSO; node relinks within community | **PASS-best** (HD-derived keys unlinkable by construction); fingerprint/stylometry a **disclosed** residual (R-viii) |
| **G6** spec-safe, enrichment-only | **PASS by construction** | **PASS by construction** | **PASS by construction** (identity only under `enrichment.*`; registrar is service metadata outside the schema — §5) |
| **G7** design-justice / PVEST / data-sovereignty | weak data-sovereignty (central custody); no per-passage device burden | better per-CDSO sovereignty; relay-consolidation exclusion | best sovereignty (self-held) **BUT key-loss = Matthew-inversion (R-iii) + ZK-on-device may fail inclusion (R-ii)** → CONDITIONAL on a no-cost non-crypto recovery path |
| **R1** DARK-until-board-threshold | **UPSTREAM** (no rung opens before the board threshold + ≥1 consenting real CDSO) | **UPSTREAM** | **UPSTREAM** |
| **R2** placebo-null / referent-backed (membrane) | membrane must be mechanically one-directional | same | same — engagement may never manufacture tier (POOL-1, §6) |
| **R3** IRB wall | **UPSTREAM** (no real-human participation/report-back before IRB) | **UPSTREAM** | **UPSTREAM** |
| **Matthew-effect** | uniform frictionless layer amplifies advantage; who-opts-out measured | relay consolidation excludes the under-resourced | **INVERTS at the key layer** unless a no-cost non-crypto recovery/vouching path is built (R-iii) — the "equitable" architecture's sharpest risk |

### 4A. CENTRAL (ORCID / Gravatar-style single registry) — the literal proposal

**Gate verdicts.** G1 **FAIL for any sensitive/policing domain** (arch (a); attorney-unsignable; 23andMe asset
risk) — and at network scale a *shared* central registry cannot be signable for the policing project even if
other projects on it are benign, because the same map holds the sensitive contributors too. G1 **PASS for an
explicitly low-stakes domain** (force absent — ORCID). G2 **wounded** (highest-cost full-service backend +
liability; the Signal-shaped cost an org of IDEP's size cannot carry — `R5 §E.3`). G4 only "solved" by being the
G1 map. G7 weakest on data-sovereignty. Matthew: uniform layer amplifies advantage.

**Tradeoffs / kept-vs-sacrificed benefits.** **Keeps B1–B5 maximally** — frictionless, *global* recognition and
continuity, central discovery, fastest bootstrap. **Sacrifices** G1-safety across the sensitivity line, data
sovereignty, and structurally pulls toward the **auto-append supercookie** (a central registry *wants* a single
resolvable token — §5). 

**Honest probability / edge cases.** As a **network-wide root of trust for sensitive data: KILLED** (pre-mortem
CEN-2 LANDS). As a **single-project, non-sensitive, time-boxed bootstrap: SURVIVES — wounded**, permissible
*only* with three residuals carried (pre-mortem CEN-1/CEN-2/CEN-3 → R-vi, R-vii): **(i)** a hard, fail-closed
"no relinkage bridge to any sensitive domain — no shared key, no shared derivation path, no stable cross-domain
handle"; **(ii)** the migration-OFF path **executed before**, not merely *planned before*, any sensitive data;
**(iii)** minimal identifying payload + a pre-committed wind-down/deletion trigger ("low-stakes today" ≠
"low-stakes against a future buyer/subpoena"). And the **ID-hash must be a high-entropy key/DID, NEVER a hash of
email/name/phone** (Gravatar: ~167M scraped / ~114M cracked, `R1 Finding 7`, T3) — a **headline** constraint.

### 4B. FEDERATED (many community-run registrars/relays; ActivityPub / AT-Proto-style)

**Gate verdicts.** G1 **FAIL by construction as a *G1 solution*** — a *single* partner holding a plaintext local
map "is just as subpoenable as GeoPulse" (`WLO:108`); threshold/MPC custody "is defeated by coordinated
same-jurisdiction subpoena" (the common case for a US civic network); the only *clean* variant — issuance with
no map at all — **is Option B / SELF-SOVEREIGN** (`DESIGN:184`). So **federation clears G1 only by becoming
operator-blind at each node, at which point it is the self-sovereign architecture wearing a federation
topology.** G2 **fail-prone**: federation **diffuses and HIDES** the moderation-funding cost at the relay layer,
where labor is most likely unfunded (the Mastodon-instance failure — `R5 §E.4`), and creates **joint-controller
GDPR liability** that replicates rather than reduces per-node duty (`R5 §A`). 

**Tradeoffs / kept-vs-sacrificed.** **Keeps** portable identity (per-home-registrar), per-community recognition,
cross-CDSO continuity via a discovery index, federated discovery; **composes naturally with CDSO subsidiarity**
(identity custody at the proximate unit — `R2 §E`). **Sacrifices** a global single handle and — decisively —
**funding-independence**.

**Honest probability / edge cases — the strongest single kill in the review (pre-mortem FED-1 LANDS).** "Many
community-run registrars/relays, economically hardened so no single party is the mandatory payer" is **magical
thinking against the catalog's #1 failure**: web-verified, **~99.4% of Bluesky/AT-Proto users sit on Bluesky
PBC infrastructure** (99.39%, Jan 2026 measurement; ACM CoNEXT 2024, T4) and **~95% of Nostr relays
cannot cover their costs** (T2 — MODERATE on the exact number, HIGH on the direction). Economic recentralization
is the most-empirically-confirmed failure in the entire catalog, from both ends of the design space. **The
synthesis reconciles the one genuine internal disagreement** (R1's "FEDERATED-hardened" vs R2's "topology, not a
fix" vs R5's "hides the cost") **to the skeptical reading:** federation is a discovery *shape* worth borrowing
(the `getFeedSkeleton` membrane is real and deployed), but it **buys censorship-resistance and reduced legal
blast-radius — it does NOT buy funding-independence, which has never held in the wild.** If IDEP becomes the
mandatory index-payer, the "discovery INDEX, not custodian" **quietly becomes a custodian** → collapses
FEDERATED → CENTRAL → arch (a) → attorney-unsignable. **The only real insurance is the steward-independent SS
record** (§4C). Survives as a *discovery topology with a documented ~99% recentralization prior* (R-iv) — never
as a G1 or funding solution.

### 4C. SELF-SOVEREIGN (user holds keypair/DID; registrar = discovery INDEX only) — the recommended record layer

**Gate verdicts.** G1 **PASS by construction** — the user holds the master key; the registrar holds only a
DID-document index (public keys + service endpoints) and can resolve neither token→person nor pseudonym→key, so
there is nothing for a subpoena/breach/bankruptcy to reach ("only architecture clearing G1 for policing by
construction," `DESIGN:182`). This is **web-verified at the standard level**: W3C DID Core's Privacy
Considerations prescribe exactly this — "DID controllers can mitigate this privacy risk by using **pairwise
unique DIDs** … each DID acts as a pseudonym" — *including the honest caveat* that "anti-correlation protections
… are easily defeated if the data in the corresponding DID Documents can be correlated" (W3C DID Core, 2022,
T5). Pairwise/per-relationship DIDs = **per-CDSO petnames** (the Zooko-triangle escape, `WLO:266`), which
**resolves the operator-in-threat-boundary contradiction** (you cannot have a custodian that holds the profiles
and is blind to them — `R2 §C`): drop the *global* custodial profile, keep a *self-held* key + CDSO-local
trusted pseudonyms. **Identity scope = governance scope = the per-CDSO subsidiarity unit.** G5 **PASS-best**
(per-passage unlinkability by construction). G6 PASS (§5). G2 **PASS-best for the index** (thin, ISRG-shaped).

**Tradeoffs / kept-vs-sacrificed.** **Keeps** B1 (frictionless after setup), B2 (per-community recognition via
petname + ZK tier proof), B3 (a *self-held* voice travels across projects), B4 (discovery via an index); and it
is the **only G1-clean, steward-independent format** — it survives the registrar dying (the Keybase/Ariadne
design answer: self-verifying proofs that outlive the steward). **Sacrifices** a single *global*
human-meaningful handle (you are not "@alice everywhere" resolvable to Alice) and **B5 adoption-acceleration**:
SS is, at best, **adoption-NEUTRAL** (it needs a *carrier*; building it first with no carrier is the **Solid
mistake** — Solid: ~8 years, low adoption, ODI stewardship handoff Oct 2024 — `R4`).

**Honest probability / edge cases — three residuals LAND on the recommendation's own pick (attacked hardest per
the brief):**
- **R-i (highest risk) — the G4 four-way conjunction is UNBUILT.** Blind issuance (G1) ∧ costly/bridged
  Sybil-resistance (G4) ∧ per-passage unlinkability (G5) ∧ *portable* reputation — **no catalogued system
  combines per-passage unlinkability with portable reputation**, and the corpus marks this "the open B↔C
  reconciliation" with no reference implementation on policing data. The team did **not** oversell it (clean
  backslide check), but it is the single highest-risk element and its build must be **gated behind the cheap
  decisive tests**, never undertaken speculatively (pre-mortem SS-2).
- **R-ii — ZK-on-prepaid-device is unproven.** If per-passage ZK is the inclusion mechanism and it fails on a
  ≤2GB Android, **inclusion fails at the device.** The WLO B-track GO/NO-GO spike was never run; it is a cheap,
  **mandatory** pre-build gate; a NO-GO forces a fallback (coarser tiers, or server-assisted-but-blind issuance
  à la IRMA keyshare — which reintroduces a server seam to keep blind) (pre-mortem SS-1c).
- **R-iii — key-loss is a Matthew *inversion* (the pre-mortem's strongest original catch).** Key-management
  burden falls hardest on exactly IDEP's marginalized population, making the "equitable" operator-blind
  architecture a Matthew-*inverter* at the key layer. **SS REQUIRES a no-cost, non-crypto, Matthew-neutral
  recovery/vouching path** (PIN-recovery + org-vouching weighted by org standing, **not** floored at 0.01) as a
  **gating G7 condition** — without it, SS fails G7/Matthew for the target population (pre-mortem SS-1b).
- **R-viii (disclosure) — "G1-clean" ≠ "anonymous."** SS clears G1 against the *operator* and gives per-passage
  unlinkability against *naive other-users*; a determined GTFO-ICE adversary with fingerprint + stylometry
  capability is a **disclosed, unsolved residual** (the same posture G5 already takes). Do not inflate "G1-clean
  by construction" into "anonymous."

---

## 5. Cross-cutting threats (apply regardless of architecture)

**The auto-append + browser-detect supercookie (the sharpest technical threat — `R2 §D`).** As *literally
specified* — a single stable token auto-attached to citation activity on every participating site — **this is a
cross-site correlation vector, a supercookie**, and a harm **distinct from G1** (it hurts the user even against
a blind operator). It is structurally the **Verizon UIDH "permacookie"** — web-verified: the **FCC consent
decree of March 7 2016, $1.35M**, for an auto-injected, account-bound, cross-site header that "cannot be readily
deleted," with a partner caught using it to **respawn deleted cookies**; the settlement required **opt-in
consent**. Legally the token is a **GDPR Recital 30 "online identifier"** (→ personal data → controller duties)
and triggers **ePrivacy Art 5(3) consent** per **EDPB Guidelines 2/2023** ("unique identifiers derived from
personal data for tracking across different datasets is covered"). The 3p-cookie-deprecation reversal (Jul 2024
/ Apr 2025) does **not** license it. **Neutralizing design (mandatory):** (1) **no global identifier on the
wire** — per-domain/per-passage HD-derived tokens, mutually unlinkable (= the SS arch + pairwise DIDs); (2)
**explicit per-context consent — no silent auto-append** (anonymous-by-default is correct; the *automatic token
attach* is the defect); (3) **attach a ZK tier proof, not a resolvable handle.** CENTRAL structurally pulls
toward the supercookie; SELF-SOVEREIGN with per-domain derivation structurally resists it — **the gate-clearing
identity core and the tracking-safe token are the same design.**

**Spec-safety: G6 PASS by construction, identically for all three (`R2 §F`).** Identity touches a VCITE object
**only** via `enrichment.identity` (`Enrichment` is `additionalProperties:true`, and the write is **hash-inert**
because the hash is computed over the closed `target`). Identity **can never** be a `captured_by` value (FROZEN
enum `["author","tool","model"]`, `SCHEMA:35`; adding one requires a SemVer major bump) nor a `target`/top-level
field (both `additionalProperties:false`). **The registrar itself is service/governance metadata outside the
schema entirely** — it cannot violate the spec because it is not *in* the spec. This is a schema-inspection
proof, not a probability. Hash FROZEN, data model field-frozen, L1/L2/L3 conformance untouched.

---

## 6. The attention pool — beneficiary-tested design (`R3`)

**Does a non-manipulative "pool of public attention" exist? CONDITIONAL YES — with an honest negative half.**
- **YES** as an **opt-in, pull-based, chronological-or-curated discovery directory** with a **fixed, seeable
  ordering rule** and **no engagement ranking / leaderboard / follower-count / virality metric / per-user
  retention-personalization.** This passes the **beneficiary test** (beneficiary = the searcher), the **PVEST
  floor** (no comparative feedback), and the **placebo-null gate** (it makes no legitimacy claim). It is the
  empirically *neutral* baseline in the feed field-experiments (switching to algorithmic caused opinion-shift /
  worse-feeling; chronological did not — Guess et al., *Nature* 2026; Meta, *Science* 2023, T4), with live
  positive prior art (Georgetown "Better Feeds" 2025; New_Public Civic Signals).
- **NO** for a **high-reach engagement engine that bootstraps adoption by manufacturing attention** — that has
  no non-manipulative version (triangulated across the dark-patterns taxonomy, hypernudge/autonomy literature,
  attention-economy foundations, and the feed experiments; all null). **The honest cost: the non-manipulative
  pool is low-reach by construction, so the adoption thesis cannot lean on it** (this directly limits §7).

**The design — "The Workbench."** An opt-in, **per-CDSO-scoped**, reverse-chronological/curated cross-project
directory of work-in-progress, with: a **published ordering rule**; an **optional equity-weighted lift** (the
*only* ordering that counteracts Matthew rather than amplifying it — recency/curation favors the high-frequency
poster); an **optional, opt-in bridging *filter*** (never default — eyes open to Birdwatch's ~13.55% coverage
and Wack & Warren 2026's **adverse selection**, where the hardest/most-contested cases are *least* surfaced);
and a **one-directional, coarse-outward-only membrane** to the validation layer. Bridging stays in the
validation **core** (per R2 / Round-3 rec #1), **not** the feed.

**Two residuals the design carries loudly:**
- **R-v (POOL-1 LANDS — a cross-axis catch) — the membrane is incentive-*pulled* toward breach.** R4's
  adoption-carrier pressure + R5's zero moderation budget convert the "standing temptation" into an **incentive
  gradient pointing at the breach.** The one-directional membrane is **not self-enforcing**; it must be enforced
  **mechanically** (coarse-outward-only, structurally impossible to reverse) **AND** the recommendation must
  **forbid using the pool's reach as a success metric to a funder/board** — that is the precise incentive that
  pulls the breach. Engagement-as-legitimacy back-flow is a **HALT-gating** violation (R2 placebo-null),
  monitored, not merely deprecated.
- **R-ii(pool) (POOL-2 WOUNDS) — even the permitted directory amplifies Matthew until instrumented.** The
  "CONDITIONAL YES" rests on an **unbuilt equity instrument**: a **self-selection-OUT cohort** (of all
  VCITE-citation-bearing projects/contributors eligible to appear, the fraction that never opt in / never get
  surfaced, segmented by a resource/visibility proxy) **plus an exposure-concentration (Gini) index**, both
  **HALT-gating**. Ship the pool **with** the instrument, or not as an equity claim at all. The pool is a
  **discovery convenience, not an adoption engine.**

**G2 funding (the honest gap).** A cross-project feed surfacing activity around policing-adjacent citations
recreates the News-Genius/Property-2 failure — its safety floor needs **funded human moderation + DSA
notice-and-action triage**, **not** fundable by engagement, with **no obvious funder** (`R5 §D`). **The feed
does not ship on goodwill.** It ships only if (a) its floor is code-enforced/zero-labor, or (b) a named funded
mission-aligned partner staffs moderation — else **defer it** (R0's directed outcome: ship the registry/standard
honestly without the amplifying feed).

---

## 7. Adoption-strategy verdict (honest probability)

**The owner's premise is CORRECT; the conclusion is most likely WRONG (`R4`).** Pure verification *does* have
weak day-one same-side network effects, and standards *do* need a **carrier** (the prior-art lesson: no identity
layer ever bootstrapped on its own merit — ORCID rode funder/publisher **mandates**; Bluesky rode exogenous
shocks; SIWE/Farcaster rode pre-existing wallets; Solid, with pure architectural merit and no carrier, sat empty
~8 years). **But the identity *registry* is not the easier first step — it directly negates VCITE's headline
adoption property: L1's "offline, no central party"** (the thing that makes an L1 citation trivially adoptable
with zero infrastructure). Coupling a central/networked identity service to a clean offline format **forks trust
on a verification standard whose whole job is removing the trust-the-intermediary burden.**

- **Honest probability the identity+attention bootstrap NET-accelerates VCITE-standard adoption (vs the
  counterfactual = ship the pure standard + reference impls + the no-identity ResearchOr sparks deployment):
  ~20–35%, MODERATE-HIGH confidence.** (Trust the *ordering* — below 50% — more than the exact magnitude; the
  pre-mortem flags probability magnitudes as mildly co-anchored across axes.)
- **Strongest analogue FOR:** ORCID — a research-integrity identity registry, web-verified **~14.7M accounts /
  1,258 member orgs (Aug 2022)**. **Sharp limit:** its carrier was a **mandate at a chokepoint**, NOT the
  registry's network effects — and **IDEP has no mandate authority.** Supports "a registry *can* carry a
  standard"; refutes "*by itself*."
- **Strongest analogue AGAINST:** RSS (+ BibTeX) — a pure format with **no registry** that got strong
  multi-sided network effects riding a host toolchain ("nobody could turn it off") — the same shape as VCITE's
  L1. Most-relevant cautionary case: **W3C Web Annotation** (which VCITE *extends*) — a Rec since 2017, WG now
  closed, and its carrier (Hypothesis) **was** an identity+attention layer that still plateaued.
- **Category error surfaced (pre-mortem REC-1, the single most important finding):** the bet **conflates
  *standard adoption* with *a commercial product built on the standard*.** The identity+attention layer is
  plausibly a good open-core **product/revenue** play (per the commercialization memory — license the *layer*,
  never the spec) — but a product on the standard is **downstream of adoption, not its cause** (R-ix).

---

## 8. Recommendation + sequenced roadmap (cheapest-decisive-step first)

**This is a conditional research agenda, not a buildable stack** (pre-mortem REC-1/REC-2/REC-3 LAND). The
architecture *verdicts* survive intact; what does not survive is presenting them as a settled design to build
now. Mirroring the WLO §6 pattern — *an ordering whose first step is the cheapest and most decisive*:

**Step 0 — the FREE format-carrier probe (do this first; it builds nothing).** Ship the standard + reference
implementations + the no-identity sparks deployment, then run a time-boxed, pre-registered probe: recruit **2–3
real third parties (a newsroom, a lab, an AI pipeline) to EMIT conformant VCITE with NO identity layer.**
**PASS** = ≥1 unaffiliated party emits/retains without hand-holding (the format found a toolchain carrier →
identity may be unnecessary; revisit only if a *specific* need appears). **NULL** = the format needs a stronger
carrier → only *then* is the architecture fork below reached. This is the highest-expected-value step: near-zero
cost, gates everything (R-ix, R-x).

**Step 1 — IF a carrier is needed: adopt the SELF-SOVEREIGN record format.** **ADOPT** (do not reinvent): **W3C
Verifiable Credentials** (issuer = CDSO, holder = per-passage DID, verifier = any reader, with selective
disclosure for G5) as the "portable validator record"; **AT-Proto's three-way decoupling shape + feed-generator
membrane** as the template for constraint #1; **SIWE-style signed-challenge** proof-of-control as the auth
pattern; the **ORCID carrier lesson** (embed identity into the existing VCITE citation flow, not a standalone
destination). All identity data lives under `enrichment.*` (§5).

**Step 2 — the two highest-risk builds are RESEARCH, gated, never speculative.** Rank **R-i (the G4 four-way
conjunction)** and **R-ii (the ZK-on-prepaid-device GO/NO-GO spike)** as gate-everything. Run the cheap ZK spike
*before* committing to per-passage-ZK as the inclusion mechanism; build the conjunction only after Step 0 + the
policing kill-test pass. Build the **no-cost non-crypto recovery/vouching path (R-iii)** as a *gating* G7
condition before any inclusion claim.

**Step 3 — discovery + attention, with eyes open.** Discovery = **FEDERATED *shape*** (AT-Proto template), with
**IDEP explicitly NOT the mandatory index-payer** (else it becomes the custodian = arch (a)); treat
"economically hardened" as an **unsolved open problem**, not a delivered property (R-iv). The attention pool =
**"The Workbench"** (§6) **only with** the equity instrument + the mechanically-enforced membrane — or **defer
it** (the feed is G2-blocked without a named funder).

**Step 4 — funding line (HYPOTHESIS, not a secured commitment).** Fund the **thin self-sovereign index** via
**public-good philanthropy** (the ISRG/Let's Encrypt model — ~$7M/yr, 100% charitable, a thin index is a clean
"digital public infrastructure" grant target) transitioning to **institutional membership** (the ORCID model —
web-verified ~$5.7M FY2023 / ~$6.8M FY2024, ~95% membership, 10 staff; the **only** comparator self-sufficient
without a large endowment). **Do NOT commit to a moderated cross-project feed** until G2's moderation labor is
named and paid.

**The CENTRAL exception.** A central registry is allowed **only** as a single-project, non-sensitive,
explicitly time-boxed bootstrap, with the §4A residuals (fail-closed no-bridge + executed migration-off +
minimal payload + high-entropy ID + wind-down trigger) — never as the network-wide root of trust.

**On a NULL outcome at Step 0, or no funder, or a null policing kill-test:** **ship the standard honestly without
the identity/attention layer.** This is the framework's own *directed* outcome (`WLO:150`), not failure.

**Upstream governance gates that bind all of the above (R-x).** Nothing here authorizes a build or deploy before:
**R1** (the CDSO board crosses its seat threshold + ≥1 consenting real CDSO), **R3** (IRB approval before any
real-human participation/report-back), and the Step-0 format-carrier probe + the policing kill-test. The
architecture work is **design-ahead-of-gate** and must be labeled as such.

---

## 9. The residuals the recommendation carries (loudly, ranked)

| # | Residual | Gate | Mitigation / status |
|---|---|---|---|
| **R-i** | the G4 four-way conjunction (blind ∧ Sybil-resistant ∧ per-passage-unlinkable ∧ reputation-portable) is **UNBUILT**, no policing reference | G4/G5 | the single highest-risk element; **gate its build** behind Step 0 + kill-test |
| **R-ii** | **ZK-on-prepaid-≤2GB-Android unproven**; inclusion can fail at the device | G7/Matthew | mandatory GO/NO-GO spike; NO-GO forces a fallback (server-assisted-but-blind reintroduces a seam) |
| **R-iii** | **key-loss = Matthew *inversion*** for IDEP's population | G7/Matthew | **gating condition**: a no-cost, non-crypto recovery/vouching path, not floored at 0.01 |
| **R-iv** | FEDERATED discovery **recentralizes to the infra-payer** (~99% prior); "economically hardened" unsolved | G1/G2 | IDEP must NOT be the payer (else custodian = arch (a)); steward-independent SS record is the only insurance |
| **R-v** | the attention-pool membrane is **incentive-pulled** toward breach (reach-pressure + zero budget) | R2/G7 | enforce **mechanically**; forbid reach-as-success-metric; HALT-monitor back-flow |
| **R-vi** | CENTRAL low-stakes carve-out: "low-stakes today" ≠ "low-stakes against a future buyer" | G1 | fail-closed no-relinkage-bridge + **executed** migration-off + minimal payload + wind-down trigger |
| **R-vii** | the "ID-hash" deanonymization oracle (Gravatar) | G5/G7 | **high-entropy key/DID only, NEVER hash(email/name/phone)** + enumeration rate-limiting — a **headline** constraint |
| **R-viii** | "G1-clean by construction" ≠ "anonymous" | G5 | fingerprint + stylometry relinkage by a determined GTFO-ICE adversary is a **disclosed, unsolved** residual |
| **R-ix** | bootstrap net-accelerates adoption only ~20–35%; product ≠ adoption | — | run the FREE format-carrier probe first; the identity layer is a downstream *product*, not the adoption cause |
| **R-x** | design-ahead-of-gate | R1/R3/G3 | nothing authorizes build/deploy before board-threshold + IRB + format-probe + kill-test |

---

## 10. Validation note (independent re-validation + manufactured-agreement)

**Independent web-verification by the orchestrator (not the research team) — all load-bearing external facts
CONFIRMED**, with minor precisions logged: **23andMe** (Ch.11 Mar 2025; TTAM $305M; >15M profiles; **27 states +
DC**, not "28 AGs"; court approved as structured; board promises non-binding); **Bluesky/AT-Proto** (**~99.4%**
(99.39%, Jan 2026 measurement, ACM CoNEXT 2024, T4) on Bluesky PBC infra — consistent with the "~99%" body
figure; a draft "99.99%" in §4B has been **corrected to ~99.4% on independent 2026-06-24 re-validation**;
did:plc still PBC-operated, Swiss spin-out only *planned*); **Verizon UIDH** (FCC consent decree Mar 7 2016, $1.35M, opt-in required, respawn behavior
confirmed); **ORCID** (14,727,479 live accounts / 1,258 members, Aug 2022; membership-funded; **FY2024 revenue
~$6.8M** so the "$5.7M" FY2023 figure is one year stale — model unchanged); **W3C DID Core pairwise DIDs**
(confirmed verbatim, *including* the correlation caveat). The pre-mortem independently verified 13 load-bearing
claims (10 clean, 2 minor flags matching the above, 1 mild over-claim — Nostr "zero" Sybil-resistance, since
NIP-13 PoW is a weak opt-in throttle). **No fabrication, no material mis-dating.**

**Manufactured-agreement audit: CONVERGENT VALIDITY, not echo** (pre-mortem §4). The five axes converged on
SELF-SOVEREIGN-record + FEDERATED-shape-discovery + CENTRAL-low-stakes from **five genuinely different lenses**
(R1 format-stewardship, R2 G1-construction, R4 L1-preservation, R5 GDPR/bankruptcy-minimization; R3 the pool)
each anchored to an independently web-verified primary. **Backslide check CLEAN** across all five: no
single-partner-map-as-G1-clear, no board-consent-sufficient, no stylometry-solved, no engagement-as-legitimacy,
no flags-close-G4, no G6-implies-safe; no agent marked a PASS the primaries call FAIL; no manufactured dissent.
**Two framing artifacts corrected here:** (1) the one papered-over disagreement — R1's "FEDERATED-hardened" vs
R2/R5's "topology / hides-the-cost" — is **reconciled to the skeptical reading** (§4B); (2) probability
magnitudes are mildly co-anchored — **trust the ordering, discount the exact numbers.** **Confidence caps:**
unverified findings held at MODERATE (Nostr 95% number; the worst-case ZK latency never measured on a worst-case
device; "economically-hardened federation" as an open problem, not a solved one).

---

## 11. Handoff

**Produced this session** (`integration/identity-attention-registry/`): this synthesis (`REGISTRY-OPTIONS.md`);
the quote-backed gate reference (`research/R0-gates-and-priors.md`); five axis files (`research/R1-prior-art.md`,
`R2-architecture-threat.md`, `R3-attention-pool.md`, `R4-adoption.md`, `R5-legal-funding.md`); and the
adversarial pre-mortem (`review/pre-mortem.md`). ~110 trusted sources across the axes; every load-bearing
external fact web-verified twice (axis agent + orchestrator).

**The bottom line for the owner.** The registrar idea, *as literally stated*, is architecture (a) at network
scale and fails G1 for sensitive data — but the **benefits you want do not require centralization.** The
gate-clearing version is a **self-sovereign record (W3C VC/DID + per-passage ZK) + a federated-shape discovery
index (IDEP not the payer) + a separate, low-reach, beneficiary-tested attention directory** — and even that is
a **conditional research agenda, not a build order.**

**The one decision in front of you (cheapest, decisive, free): run the format-carrier probe.** Ship the standard
+ reference impls + the sparks deployment, and try to get 2–3 third parties to emit conformant VCITE **with no
identity layer.** Its outcome tells you whether the identity architecture is even on the critical path — at
**~20–35%** it is. Everything downstream (the SS record, the unbuilt G4 conjunction, the ZK-device spike, the
Workbench) is gated behind that probe **plus** the board threshold (R1), IRB (R3), and the policing kill-test.

**Open threads for the next session:** (1) the **R-i/R-ii** feasibility pair (the G4 four-way conjunction and
the ZK-on-device spike) — the two highest-risk builds, both cheap to *test* before committing; (2) the
**R-iii** no-cost non-crypto key-recovery design (the gate on SS clearing G7/Matthew); (3) scoping the **Step-0
format-carrier probe** as a concrete, pre-registered protocol (who are the 2–3 third parties? what is PASS?);
(4) the **open-core boundary** (the identity+attention layer as a licensable *product* downstream of adoption —
ties to the commercialization strategy; license the layer, never the spec).
