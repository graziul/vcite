# A3 — Graduated Identity-Assurance, Per-Passage Display Pseudonymity, and the Per-Passage Forum

**Agent:** A3-identity · **Team:** vcite-geopulse-participation (Pillar C) · **Date:** 2026-06-01
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — never attribute to University of Chicago.**
**Output contract:** BRIEF §5 (persistence), §7 (≥6 trusted sources), §2.1 (the resolved tension is the crux).

> Status legend for claims: [EVIDENCED] = cited source read and supports the claim · [HYPOTHESIS] = design
> proposition, not a tested outcome · [UNVERIFIED] severity capped at MODERATE per anti-sycophancy §5.

---

## 0. Independent pre-assessment (written BEFORE reading peer deliverables A1/A2/A4/A5/A6)

I read BRIEF.md, the full APCG design doc (`PARTICIPATORY_GOVERNANCE_DESIGN.md`), and the framework
socioemotional stream (`research/05-socioemotional.md`) before writing this. Peer files A1–A6 do not yet
exist on disk (verified: `research/` contained only my own file at scaffold time — §13 null check below).
My assessment is therefore my own, not an echo of peers.

**The crux is a real contradiction, not a framing gap.** My charge (per-passage display pseudonymity:
a user shows a *different* display name on each passage, non-relinkable across passages by other users) is
in **direct tension with the identity design APCG already shipped on paper.** APCG §3.2 derives the
pseudonym **deterministically** — `pseudonym = wordpair(SHA-256(publicKey)[0:4])` — from **one persistent
keypair per user**. That design is *intentionally* cross-context-linkable: §2 ("Reputation without
identity"), G5 ("portable, verifiable governance reputation"), and §10.1 ("time-based reputation") all
depend on the same pseudonym recurring so reputation can accrue to it. **A single persistent pseudonym and
per-passage unlinkability are mutually exclusive by construction.** You cannot have "SteadyLantern"
visible on 40 passages (so reputation accrues) AND have those 40 passages be unlinkable. This is the knot
A3 must cut.

**Three honest observations I will not soften (1st-order anti-sycophancy):**

1. **The owner steer in BRIEF §2.1 — "graduated assurance-weighted validation resolves it" — resolves the
   *political* tension (low-assurance input is included but can't dominate) but does NOT by itself resolve
   the *cryptographic* one** (how a reputation-bearing contribution earns ≤1.0 weight without emitting a
   cross-passage linkable id). The weight ladder tells you *what weight to grant*; it is silent on *how the
   server knows a per-passage pseudonym deserves the reputation-bearing tier without learning a stable id*.
   That gap is exactly architectures (a)/(b)/(c) below. The brief is right that the ladder is the frame; it
   is incomplete as a mechanism. I flag this as a MODERATE design risk the owner should see explicitly.

2. **Per-passage unlinkability against *other users* is achievable and cheap; unlinkability against the
   *server/operator* is the hard and partial case.** APCG's own threat model (§3.1) already rates
   "Platform operators" only **Strong** (not absolute): "Operators with DB access can see contribution
   patterns and timing." Any architecture I propose inherits that ceiling. I will be explicit about which
   adversary each design defeats, per BRIEF §2.1's {server trust, deanonymization risk} axes.

3. **Reputation portability and per-passage unlinkability trade off against each other on a continuum,
   and the brief's weight ladder already encodes the compromise** — "reputation-bearing ≤1.0, flat 1.0
   until the reputation system lands." That means **for Phase 1 we do not actually need cross-passage
   reputation at all** (the tier is flat). This is the single most important un-stated simplification: the
   hardest crypto (architecture b's ZK reputation proofs) is **not on the Phase-1 critical path.** Phase 1
   needs only a *tier label per passage*, not a *portable score*. I build the recommendation around this.

**What I am confident about going in:** the per-passage forum UX, revision history (APCG §5.5 already
specifies the "Updated …: previously X; corrected to Y" pattern), and the PVEST floor are well-grounded and
low-risk to specify. The identity architecture is where the genuine options-with-tradeoffs work lives, so
this file front-loads it.

---

## Finding 1 — Spec-safety boundary: identity + forum data live in `enrichment.*`, NEVER in `target`

[EVIDENCED — read `schema/vcite.schema.json` $defs on 2026-06-01.] The VCITE schema constrains where
Pillar-C data can live:

| `$def` | `additionalProperties` | Consequence for Pillar C |
|---|---|---|
| `Target` | **`false`** | The reader-selected passage anchor (`text_exact`, `text_before/after`, `hash`, `char_start/end`, `page_ref`, `section`, `fragment_url`) is a **closed** object. **No forum, identity, or weight field may be added to `target`.** A reader selection becomes a Target using only these fields (BRIEF §1 Pillar C is satisfiable as-is). |
| `Enrichment` | **`true`** | All participatory data — per-passage discussion, per-passage display pseudonym, contribution weight, validation depth, accepted-revision history — attaches under `enrichment.*` as **additive OPTIONAL** properties. This honors the FROZEN BLOCKING rules (`CLAUDE.md`: no hash change, no field removal/rename; `Enrichment` is the sanctioned extension surface). |

**Design rule for A5 to enforce:** the canonical hash (§5.2, FROZEN) is computed over `text_exact` (NFC) only;
nothing A3 proposes touches the hashed bytes. Forum threads, revision history, and identity tiers are
**enrichment metadata about a Target**, never part of it. The accepted-revision history is the one subtlety:
a *revision* changes `text_exact`, which changes the hash — so a revision produces a **new Target/VCITE
object** (new hash), and the "history" is a linked chain of Target hashes under
`enrichment.revision_history[]`, not a mutation of one Target. (Detailed in Finding 5.)

> Proposed enrichment shape (additive; coordinate exact keys with A2/A5):
> ```jsonc
> "enrichment": {
>   "participation": {                       // A3-owned namespace
>     "depth": 1.21,                          // Σ weight(human validations); starts at 0 (BRIEF §3)
>     "depth_by_tier": {"anon": 0.04, "pseudo": 0.30, "reputation": 0.87},
>     "display_pseudonym": "QuietBridge",     // PER-PASSAGE, non-relinkable (Finding 2)
>     "assurance_tier": "reputation-bearing", // LABEL only, never a cross-passage id (Finding 2)
>     "thread_id": "op-aware-opaque-handle",  // forum anchor; resolves server-side, not a user id
>     "revision_history": [ /* chain of prior Target hashes + reasons; Finding 5 */ ]
>   }
> }
> ```
> This is a *proposal*, not a spec change. `Enrichment.additionalProperties=true` makes it legal without a
> version bump. A2 owns `enrichment.verification`; A3 owns `enrichment.participation`; A5 reconciles.

---

## Finding 2 — The crux: three identity architectures for per-passage unlinkability + Sybil-resistant weight

**The contradiction, stated precisely.** APCG §3.2 ships *one persistent keypair → one deterministic
pseudonym* (`wordpair(SHA-256(pubkey)[0:4])`), which is **cross-passage linkable by design** (that linkage
IS the reputation substrate, G5/§2). My hard requirement is the opposite: a user shows a **different**
display pseudonym on each passage, **not relinkable across passages by other users**. The weight ladder
(BRIEF §3) resolves the *inclusion-vs-domination* politics; it does not, by itself, say how the **server
grants the reputation-bearing tier to a per-passage pseudonym without minting a cross-passage linkable id.**
Below are three architectures that do, with explicit tradeoffs across BRIEF §2.1's six axes.

**Adversary taxonomy (used in every row below).** *Other users* = the public reading the rendered page
(APCG §3.1 row 1). *Operator* = APCG governance microservice with DB access (§3.1 row 2, rated only
**Strong**, not absolute — "operators can see contribution patterns and timing"). *Subpoena* = legal
compulsion against the operator (§3.1 row 3, **Moderate**). No A3 architecture can exceed APCG's own
operator ceiling; I mark where each *meets* vs *erodes* it.

### Architecture (a) — One persistent key + server-side reputation that emits only a per-passage TIER LABEL

- **Mechanism.** User keeps APCG's single persistent keypair (§3.2 unchanged). The server stores the
  public key and accrues reputation to it (G5 works as designed). **But the rendered page never shows the
  global pseudonym.** For each passage a user contributes to, the server emits (i) a **fresh per-passage
  display pseudonym** drawn from a server-side random map `(stable_id, passage_id) → display_name` and
  (ii) a **tier label** ("reputation-bearing", "pseudonymous", "anonymous") with **no identifier attached.**
  Other users see "QuietBridge · reputation-bearing · weight 0.87 on THIS passage" and, on another passage,
  "AmberFerry · reputation-bearing" — and **cannot tell they are the same person.**
- **Per-passage unlinkability (vs other users): STRONG.** The display→stable_id map lives server-side; the
  public payload (A5's read-only API, APCG §3.5) exposes only the per-passage display name + tier + weight.
  [EVIDENCED that the linkage is removable: APCG §3.5 already specifies the main app "consumes governance
  outputs via read-only API returning only content IDs, confidence scores, pseudonyms, and decision
  outcomes" — we simply make "pseudonyms" per-passage-scoped.]
- **Per-passage unlinkability (vs operator): NONE.** The operator holds the map and can relink trivially.
  This **inherits, does not worsen,** APCG's operator rating (§3.1: operators already see patterns/timing).
- **Sybil-resistance: STRONG / cheapest to run.** One key = one reputation principal; making N sock-puppets
  costs N independent reputation-building histories (Douceur 2002: Sybil is cheap only when identities are
  cheap *and* unverified-input is accepted at full weight — here sock-puppets sit at the ≈0.01 anon / ≈0.1
  pseudo tiers until they earn reputation, so they are *included but cannot dominate*, exactly BRIEF §3).
  [EVIDENCED — Douceur 2002, IPTPS: a reputation system's Sybil-vulnerability "depends on how cheaply
  identities can be generated and the degree to which the system accepts inputs from entities without
  verification."]
- **Reputation portability: NATIVE.** Reputation is the persistent key; nothing to port.
- **Key recovery: = APCG's** (IndexedDB → WebAuthn → PBKDF2 encrypted export, §3.3). Lose the key → lose
  the reputation principal but not contributions (§3.3, G8). No new recovery burden.
- **Server trust: HIGH (the cost).** The server is *trusted not to publish the relink map.* Deanonymization
  risk = a malicious/breached operator or a subpoena that reaches the map. **MODERATE deanonymization risk**
  [UNVERIFIED-capped]: APCG §3.1 already accepts this class for the *global* pseudonym; architecture (a)
  does not add exposure beyond it, and arguably *reduces* public exposure (no global handle on the page).
- **Failure mode (name it, per BRIEF §8 discipline):** This is the **"trust-the-server" pattern** — same
  failure class as any pseudonym-mapping service (e.g. a forum that shows handles publicly but stores
  email↔handle internally). It fails **closed against other users, open against the host.** If the host is
  the adversary in your threat model (APCG §2.3 lists CPD surveillance history as the *reason* for
  pseudonymity), (a) is insufficient *on its own* and must be paired with the deletion/sovereignty controls
  (APCG §9: cryptographic deletion destroys pseudonym linkage on request).

### Architecture (b) — Per-passage derived keys (HD-wallet style) + aggregate/ZK reputation proof

- **Mechanism.** User holds a **master secret** in-browser. For passage *p* the client derives a child
  keypair `k_p = HD-derive(master, p)` (BIP32-style hardened derivation) and signs the contribution with
  `k_p`. The **public child keys are mutually unlinkable** without the master secret/chaincode. Reputation
  is **not** held by the server as a stable principal; instead the client presents an **anonymous credential
  / ZK proof** that "the holder of some reputation ≥ tier-T threshold is signing this passage" **without
  revealing which reputation account** (Camenisch-Lysyanskaya / Idemix / AnonCreds style selective
  disclosure).
- **Per-passage unlinkability (vs other users AND operator): STRONG.** [EVIDENCED — BIP32 unlinkability:
  "signatures created by wallets derived from the same root are unlinkable as long as the chaincode remains
  hidden" (HD-wallet security literature, eprint.iacr.org/2021/1287, 2023/312). EVIDENCED — CL credentials:
  "even if an issuer and a verifier collude, they cannot link an issued credential and a shown credential"
  (Camenisch & Lysyanskaya 2001; Idemix/AnonCreds).] This is the **only** option that defeats the
  *operator*, because the server never holds a child→master map.
- **Sybil-resistance: STRONG but harder to bootstrap.** Reputation must be issued as a credential by *some*
  authority (the governance service or a community-board issuer). One human → one master credential is the
  Sybil bottleneck; the unlinkable derivation does not create new Sybils (each child still proves the *same*
  single underlying credential). Risk: credential issuance itself must resist Sybils (vouching/org tokens,
  APCG §3.4) — the ZK layer does not solve *who deserves a credential*, only *how to use it unlinkably*.
- **Reputation portability: STRONG (cryptographic, not server-bound).** The credential is the user's;
  it can be re-shown anywhere that trusts the issuer. This is the strongest portability of the three.
- **Key recovery: WORST.** Lose the master secret → lose ALL per-passage identities AND the reputation
  credential at once (single root of failure). Recovery needs the same backup ladder as (a) **plus**
  credential re-issuance. Higher cognitive/operational burden — directly in tension with APCG G4 (inclusive
  participation: "people without cryptographic literacy") and the PVEST floor (don't punish the
  non-expert). [HYPOTHESIS] this complexity excludes exactly the shared-device/low-literacy users APCG §3.4
  is built to include.
- **Server trust: LOWEST (the win).** Server verifies proofs; learns only "a tier-T holder signed," never
  an id. Deanonymization risk: **LOW** (subpoena yields no map because none exists).
- **Failure mode:** **complexity/implementability** is the failure. ZK anonymous-credential stacks
  (Idemix, AnonCreds, BBS+) are real but heavy; in-browser ZK proof generation is slow and the developer/
  audit surface is large. For a **static prototype + Phase-1 handoff** (BRIEF deliverable scope), this is
  almost certainly over-engineered. **It is the right *eventual* target if the operator is in the threat
  model and portable reputation is required — but it is not the Phase-1 build.** (Recall pre-assessment
  obs. 3: Phase-1 weight is *flat 1.0*, so portable cross-passage reputation is not yet needed.)

### Architecture (c) — True independent per-passage keys (max privacy, NO reputation)

- **Mechanism.** Client generates a **fresh, independent keypair per passage** (no shared root). Each
  contribution is its own island. No reputation accrues anywhere.
- **Per-passage unlinkability: MAXIMAL** (vs everyone incl. operator) — there is simply nothing to link;
  each key is information-theoretically independent.
- **Sybil-resistance: WEAKEST.** With no reputation and free keys, every contribution is effectively the
  **anonymous tier (≈0.01 weight)**. Douceur 2002 [EVIDENCED] is exactly this regime: unlimited
  pseudonymous identities at negligible cost. The weight ladder *contains* the damage (anon weight is near
  zero, so a Sybil flood cannot move depth much), but (c) can **never** earn the reputation-bearing tier —
  by construction it forgoes >0.1 weight.
- **Reputation portability: N/A** (none exists). **Key recovery: trivial / irrelevant** (keys are
  disposable; losing one loses only one passage's authorship, which the user may not even want to retain).
- **Server trust: LOWEST** (nothing to betray). **Deanonymization risk: LOWEST.**
- **Failure mode:** **no reputation = no Sybil-resistance above the floor, and no continuity of voice.**
  A reviewer who does excellent work across 30 passages cannot be recognized as the same trustworthy
  contributor even if they *wanted* to be. This forfeits APCG's entire G5 ("reputation without identity")
  premise. (c) is the right model for *one-off anonymous flags/comments*, not for sustained review labor.


### Architecture comparison (BRIEF §2.1's six axes)

| Axis | (a) persistent key + tier label | (b) HD-derived keys + ZK reputation | (c) independent per-passage keys |
|---|---|---|---|
| Per-passage unlinkability **vs other users** | Strong | Strong | Maximal |
| Per-passage unlinkability **vs operator** | **None** (server holds map) | **Strong** | Maximal |
| Sybil-resistance | Strong | Strong (issuance is the bottleneck) | **Weakest** (anon-tier only) |
| Reputation portability | Native (server-bound) | **Strong** (cryptographic) | N/A |
| Key recovery burden | = APCG today (Low–Med) | **Worst** (single root; re-issuance) | Trivial |
| Server trust required | **High** | Lowest | Lowest |
| Deanonymization risk | Moderate* | Low | Lowest |
| Phase-1 implementability | **High** (server map + label) | Low (in-browser ZK stack) | High |

*Moderate and [UNVERIFIED]-capped: (a) does not exceed APCG §3.1's existing operator/subpoena ratings.

---

## Finding 3 — RECOMMENDED: (a) for Phase 1, with a documented migration seam to (b); never (c) for review labor

**Recommendation: ship architecture (a) — persistent key + per-passage display pseudonym + tier-label-only
public payload — for the Phase-1 handoff, and document the data-model seam that lets GeoPulse migrate the
reputation-bearing tier to (b)'s unlinkable credential later WITHOUT a VCITE spec change.** Rationale,
grounded in the brief's own constraints:

1. **Phase-1 weight is flat 1.0 (BRIEF §3), so portable cross-passage reputation is not yet needed.** The
   one capability (b) buys that (a) lacks — *unlinkable* portable reputation — is **not on the Phase-1
   critical path.** Paying (b)'s cost (worst-in-class key recovery, heavy in-browser ZK, large audit
   surface) to buy a capability the weight ladder doesn't yet use would be premature optimization, and it
   would violate APCG G4/§3.4's inclusion mandate (the non-crypto, low-literacy on-ramp). [EVIDENCED by the
   brief's own ladder: "Flat 1.0 until the reputation system lands; reputation-scaled after."]

2. **(a) already satisfies the HARD requirement against the adversary the requirement names.** The hard
   requirement is "not relinkable across passages **by other users**." (a) delivers that with Strong
   assurance: the public/read-only payload (APCG §3.5) carries only per-passage display name + tier + weight.
   The residual gap (operator can relink) is *exactly the gap APCG §3.1 already documents and accepts* for
   the global pseudonym — (a) does not widen it, and removes the global handle from the page entirely
   (a net privacy *improvement* over shipping §3.2 as written).

3. **Context-collapse theory says per-passage display unlinkability is the RIGHT default even if reputation
   wanted otherwise.** [EVIDENCED — Marwick & boyd 2011, *New Media & Society* 13(1):114–133.] Their finding:
   social platforms "collapse multiple audiences into single contexts," and every contributor writes to an
   *imagined audience*; collapse strips the contextual cues people use to manage self-presentation. A
   reviewer's testimony on a use-of-force passage about *their own district* and a methodological comment on
   a *citywide data* passage are different audiences; a single persistent handle collapses them, raising
   deanonymization-by-aggregation and chilling participation — precisely the risk APCG §2.3 (CPD
   surveillance history) is built to avoid. **Per-passage display names resist context collapse by design.**
   This is a substantive reason to prefer (a)'s per-passage display *even where* the server could show a
   stable handle.

4. **The migration seam (a → b) is purely server-side + enrichment-additive.** Because the public contract
   is already "per-passage display name + **tier LABEL** + weight" (never a stable id), GeoPulse can later
   replace the server-side reputation principal with (b)'s anonymous-credential issuance **without changing
   the rendered payload, the VCITE `Target`, or the hash.** The only change is *how the server decides the
   tier label* — from "look up this key's reputation" to "verify this ZK proof of tier." A3's
   `enrichment.participation.assurance_tier` field is forward-compatible with both. **This is the single
   most important architectural property of the recommendation: it makes the hard crypto deferrable, not
   foreclosed.**

5. **Never (c) for sustained review labor.** (c) forfeits G5 and caps every contribution at the anon tier.
   Reserve (c) for the genuinely one-off case (a drive-by flag/comment from someone who explicitly wants no
   continuity) — and even then, (a) with a "use a throwaway per-passage identity" toggle dominates it,
   because (a) can *offer* disposability while still *supporting* reputation for those who opt in.

**The one tradeoff I would flag to the owner (the honest cost of recommending (a)):** Architecture (a)
**trusts the GeoPulse/APCG operator not to publish or be compelled to surrender the per-passage→stable-key
relink map.** For the threat model that motivates the whole project — CPD/law-enforcement surveillance
(APCG §2.1, §2.3) — *the operator-as-adversary is not hypothetical.* (a) defeats other users and reduces
public exposure, but it does NOT cryptographically defeat a hostile or subpoenaed host the way (b) does.
**If, in owner review, the operator is judged to be inside the threat boundary, the recommendation flips to
prioritizing (b)'s issuance path sooner** — at the documented cost to inclusion (G4) and recovery (G8). This
is a genuine values choice (server-trust vs inclusion-vs-recovery burden), not a technical detail, and it
belongs to the owner, not to A3. Mitigations that keep (a) defensible meanwhile: APCG §9 cryptographic
deletion (destroy the linkage map entry on request), no-IP-logging (§3.6), and storing the relink map in a
separate, board-consent-gated store (§9.2) so operator access is itself audited.

---

## Finding 4 — Per-passage forum: thread model, selection→action, sociocratic-consent decision flow

The forum is anchored to a **VCITE Target** (the reader-selected passage). One Target = one thread. UX and
governance below; every interactive mechanism is tagged `scaffolding`|`forbidden` via the beneficiary test
(BRIEF §5; framework §8 decision rule: *who benefits if the user complies?*).

### 4.1 Selection → action (coordinate visual/drawer UX with A1; A3 owns governance semantics)

A reader selects any logical passage (text range). On mouse-up / long-press, a small **action menu** offers
four verbs, each of which writes to `enrichment.participation` on the Target (never to `target`, Finding 1):

| Verb | Creates | Identity tier default | Beneficiary test |
|---|---|---|---|
| **Comment / discuss** | a post in the passage thread | per-passage pseudonymous (≈0.1) | `scaffolding` — lowers friction to contribute knowledge; benefits the reader/community |
| **Suggest a source** | a `supports`/`contextualizes`/`contradicts` VCITE relation candidate + provenance | per-passage pseudonymous | `scaffolding` — makes evidence legible; benefits content quality (coordinate relation vocab with A5/A2) |
| **Validate** (affirm) | a weighted validation event → contributes to `depth` | tier-dependent weight (BRIEF §3 ladder) | `scaffolding` — the Phase-1 strategic act itself (APCG §2.4); benefits community authority |
| **Propose revision** | a revision proposal (new `text_exact` → new Target/hash; Finding 5) | tier-dependent | `scaffolding` — corrects stale/wrong claims; benefits readers |

The menu shows the **weight the action will carry** *before* the user acts ("Your validation will count as
0.1 — pseudonymous tier. Sign in to your reputation key to count as up to 1.0"). This is transparency, not a
nudge to upgrade: it states the fact and the option without loss-framing. **`scaffolding`** (the framework
§8 test: the disclosure benefits the *user's* informed choice, not platform metrics). It must **not** become
a guilt prompt ("contributions from anonymous users are less trusted — verify now!") — that would be
`forbidden` (deficit framing + manufactured pressure).

### 4.2 Thread display

- **Posts show: per-passage display pseudonym + assurance-tier badge + timestamp.** No avatars, no profile
  links, no cross-passage history link (that link is what relinkability would leak — Finding 2). [Mirrors
  APCG §3.1 "no profile data, no avatars."]
- **No vote counts that rank people.** Posts may carry *content* signals (e.g. "3 reviewers from this
  district confirmed," APCG §4.3 community-testimony validation) but never a karma score attached to a
  contributor. Karma-on-people is `forbidden` (it is a leaderboard in disguise; framework §6, PVEST §7
  "no leaderboards/streaks").
- **Disagreement is legible, not resolved** (APCG §7.2): a thread can simultaneously hold a community-
  confirmed comment, a contesting comment, and an editorial flag, each labeled. The thread does not collapse
  to a single "answer."

### 4.3 Decision flow = sociocratic consent (APCG §4.4), surfaced in the thread

[EVIDENCED — APCG §4.4 + framework §1 sociocratic-consent grounding.] A proposed change (revision or
source) attached to a passage moves through:

1. **Proposal posted** → immediately **visible** at low confidence (APCG G1: no moderation queue). Labeled
   "Proposed — not yet adopted."
2. **Consent window** (72h standard / 7d structural, APCG §4.4). The decision rule is **consent, not
   consensus**: the proposal is adopted unless a Reviewer raises a **reasoned objection demonstrating
   specific harm**. This deliberately shifts burden off the proposer — critical for marginalized
   contributors who otherwise bear disproportionate burden-of-proof (APCG §4.1; framework rationale).
3. **Objection** → the *existing* version stays displayed; the proposal enters a **72h cooling period**
   (APCG §4.4). Objections must cite evidence or a governance principle (not mere disagreement).
4. **Unresolved** → **3-person dispute panel** (1 Steward, 1 Reviewer from a different geographic focus, 1
   Community Auditor/Advisory designee), round 1 Delphi-anonymized, round 2 deliberative, decided by consent
   (APCG §4.4). The panel composition (cross-geography) is an anti-capture control (APCG §4.5).
5. **Suspensive veto** (Community Auditor) pauses any action with written harm explanation; 72h cooling,
   then 75% supermajority of active Reviewers+Stewards reaffirms or the action reverts (APCG §4.4).

**Bridging as an OPTIONAL quality signal — borrow with eyes open (BRIEF §8 discipline).** APCG §4.5 lists
"cross-cluster consensus (bridging)" as an anti-capture mechanism, and Pol.is/Community Notes are cited
prior art. Bridging *does well*: it elevates cross-viewpoint agreement and resists echo-chamber/co-partisan
validation [EVIDENCED — Wojcik et al., Birdwatch; the bridging algorithm deems a note helpful "only if it
receives positive ratings from contributors with opposing viewpoints"]. But its **documented failure modes
are severe and directly relevant**, and I recommend GeoPulse treat bridging as an *advisory* signal, **not**
a gate, for these reasons:
- **Coverage collapse.** [EVIDENCED — arXiv 2510.09585, 4-year retrospective] Only **13.55%** of posts with
  ≥1 proposed note ever got a helpful note shown; **87.7%** stayed "Needs More Ratings." A bridging *gate*
  on GeoPulse would leave the vast majority of community testimony permanently sub-threshold — catastrophic
  against APCG G1 (visibility before validation) and the design-justice mandate to center community voice.
- **Latency.** [EVIDENCED — same] Mean **26h** (some measures **75.5h**) before a helpful note displays,
  "well past peak visibility." A passage-level forum that hides contributions until bridged would feel dead.
- **Gameability + power-user concentration.** [EVIDENCED — arXiv 2511.02615 (rater bias/coordinated
  infiltration) + 2510.09585 (one bot authored 33,186 notes; power-user concentration mirrors Wikipedia/
  Reddit)] Small coordinated groups can move which notes gain visibility. GeoPulse's weight ladder + APCG
  §4.5 behavioral-diversity monitoring + rate-limited flags are the *primary* anti-capture layer; bridging
  is a *secondary* signal, never the sole arbiter.
- **Floor verdict (framework §2.5 variation-validation style):** Bridging = *respected system* (Twitter/X
  Community Notes, Pol.is/vTaiwan) with a *downstream consequence* (coverage/latency/gameability) that would
  **breach the visibility-before-validation floor (APCG G1) if used as a gate.** Verdict: **adopt as
  advisory confidence input only**; the depth score + sociocratic consent remain the decision substrate.


---

## Finding 5 — Accepted-revision history: a hash-chained Target lineage, not a mutated Target

This is the subtlest spec-safety interaction in Pillar C, so I make it explicit for A5/A6.

**The problem.** APCG §5.5 requires transparent corrections: *"Updated April 2026: Previously stated X;
corrected to Y based on [source]."* A "revision" changes the passage text. But in VCITE the **hash is
computed over `text_exact` (NFC) and is FROZEN** (`CLAUDE.md` BLOCKING rule 1; SPEC §5.2). Therefore **a
revision is not an edit to a Target — it MINTS A NEW Target with a new hash.** Treating revision as a
mutation of one Target would either (i) break the hash invariant or (ii) silently desynchronize hash from
text. Neither is permitted.

**The model: an append-only chain of VCITE objects, linked in enrichment.** Each accepted revision is a new
VCITE object whose `target.hash` reflects the new `text_exact`; the prior version is referenced by hash:

```jsonc
"enrichment": {
  "participation": {
    "revision_history": [
      {
        "supersedes_hash": "sha256:abc…",   // the Target this revision replaced
        "accepted_at": "2026-04-22T…Z",
        "reason": "consent-decree benchmark updated",        // APCG §5.5 tagged reason
        "evidence": ["doi:10.…", "https://…"],               // supporting source(s)
        "decided_by": "Community Reviewer",                  // role label, not pseudonym (APCG §5.5 default)
        "diff": { "before": "…X…", "after": "…Y…" }          // for the UI diff view
      }
    ]
  }
}
```

**Standards grounding (W3C Web Annotation Data Model).** [EVIDENCED — fetched w3.org/TR/annotation-model
2026-06-01.] The W3C model has **no** `hasReplacement`/`isReplacedBy` property; it handles "Web resources
change over time" via the `modified`/`created`/`generator` timestamps and **`TimeState`** ("record the time
at which the resource is appropriate for the Annotation … and/or a link to a persistent copy"). VCITE's
revision chain is therefore the *domain extension* of that pattern: `accepted_at` ≈ `modified`; the
"persistent copy" of a superseded version maps onto VCITE's existing **L3 `archive_url` / `fragment_url`**
(the renderer already emits these — `tools/fragment_url.py`, archive integration). So a superseded passage
can deep-link to its archived form. This reuses VCITE machinery rather than inventing new fields, and stays
inside W3C's vocabulary intent.

**UX (the APCG §5.5 surface).**
- **Default display = current accepted version**, carrying a small **"revised" affordance** (e.g. a clock/
  history glyph next to the passage). `scaffolding` (informs the reader of provenance; benefits the reader).
- **History dropdown** lists accepted versions newest-first, each row: `accepted_at` · role label · tagged
  reason · "view diff." Selecting two versions shows an inline **before/after diff** (reuse a standard diff
  renderer; coordinate component with A1).
- **Inline correction line**, exactly APCG §5.5's wording: *"Updated {month year}: previously '{X}';
  corrected to '{Y}' based on {evidence}."* Rendered as a quiet caption, not an alert.
- **Attribution = role label by default** ("Community Reviewer," "AI-Assisted Check"); **individual
  pseudonym attribution is opt-in** (APCG §5.5). This is consistent with per-passage unlinkability: the
  history shows *what changed and on what authority tier*, not *which cross-passage identity* did it.
- **Immutability.** The chain is append-only and publicly logged (APCG §4.5 "transparent edit history …
  every change logged publicly and immutably"). Superseded versions are never deleted — they recede, they
  do not disappear (this is also why content sovereignty/deletion in APCG §9 operates on *pseudonym
  linkage*, not on the content record).

**Failure mode to flag (BRIEF §8):** Wikipedia's immutable edit history is the model here, and its known
failure is **edit wars / churn** on contested passages. GeoPulse's containment is the **72h/7d cooling
periods + sociocratic-consent gate** (Finding 4): a contested revision does not flip the displayed version;
the existing version stays until consent or panel resolution (APCG §4.4). So the *displayed* passage is
stable even while the *proposal* queue is active — no public edit-war thrash.

---

## Finding 6 — PVEST socioemotional floor INSIDE the per-passage forum (the non-negotiable invariant)

The framework's **one non-negotiable invariant** is socioemotional health (FRAMEWORK.md, revised 2026-05-20:
*"otherwise this is an anti-social system for pro-social efforts"*). Reviewing policing passages = net
stress engagement, not neutral info processing (framework §5.1, PVEST Component 2; the owner is Co-PI with
Spencer on NIH R01MD015064 — treat as practitioner-grounded). The forum must carry the floor, not just the
content pages. Each mechanism below is tagged via the §8 decision rule (*who benefits if user complies?*).

| Forum mechanism | PVEST/SAMHSA grounding | Beneficiary test | Verdict |
|---|---|---|---|
| **Per-passage review counts toward the weekly cap** (default 8, community-config 2–15; APCG §8.2) | Component 2 (bound stress); Roberts 2019 / Gray & Suri 2019 structural labor protection | reviewer wellbeing | `scaffolding` |
| **"Not right now" on every passage action** — one button, no confirm dialog, no reason field, zero penalty | Component 3 (adaptive coping); SAMHSA Empowerment | reviewer | `scaffolding` |
| **No-decay-on-absence** — a reviewer's standing/tier does not degrade while away; returning, they see unchanged status | Components 3–4; Edmondson (no penalty for stepping back) | reviewer | `scaffolding` |
| **Content warnings before category-flagged passages** (reuse `ContentWarning.tsx`); per-district / per-category opt-out, persistent + one-click | Component 1 (reduce net vulnerability); SAMHSA Safety + Cultural/Historical | reviewer | `scaffolding` |
| **Co-review on a passage** — one-click request; system surfaces an available co-reviewer without identifying them until mutual consent | Component 3 (peer support); SAMHSA Peer Support; Edmondson | reviewer | `scaffolding` |
| **Personal contribution log** — the reviewer's OWN private view of passages they touched; "what you've contributed," never ranked vs others | Component 4 (emergent identity of self-determined participation) | reviewer | `scaffolding` |
| **No leaderboards / no streaks / no karma-on-people / no "you haven't reviewed in N days"** | framework §6 (dark patterns); PVEST §7 | — | **`forbidden` (excluded by design)** |
| **No variable-ratio rewards, no badge-as-trophy, no friction-padded exit ("are you sure?")** | Brignull 2010; Schüll 2012; framework §8 | platform metrics | **`forbidden` (excluded by design)** |

**The badge clarification (carries BRIEF tension #2 into the forum).** The assurance/depth badge (Pillar B,
A2) is **epistemic status on the *passage content*** — never a contributor trophy. In the forum this means:
the badge sits on the *passage* ("depth 1.2; reviewed by 3 tiers"), never next to a *person* as a score they
"earned." A per-passage display pseudonym carries a **tier label** (anon/pseudo/reputation-bearing) so the
reader can weight the input — that label is an *epistemic* signal about *this contribution's assurance*, not
a gamified rank. The line (framework §8): a tier label on a contribution = `scaffolding` (helps readers
weight evidence); a cumulative public score on a person = `forbidden` (it is a leaderboard).

**Context-collapse + PVEST interaction (why per-passage unlinkability is itself a socioemotional control).**
Per-passage display unlinkability (Finding 2/3) is not only a privacy mechanism; it is a **net-vulnerability
reducer** (PVEST Component 1). [EVIDENCED — Marwick & boyd 2011 on context collapse + APCG §2.3 surveillance
risk.] A reviewer who can speak to *this* passage about their district without that speech aggregating into
a cross-passage profile faces lower net vulnerability and can engage adaptive (not avoidant) coping. So the
identity architecture and the socioemotional floor are the *same* design move viewed from two angles.


---

## 7. Options + tradeoffs (consolidated) and what belongs to the owner

| Decision | Options (each cited above) | A3 recommendation | The tradeoff the owner owns |
|---|---|---|---|
| **Identity architecture** | (a) persistent key + tier label · (b) HD keys + ZK reputation · (c) independent per-passage keys | **(a) for Phase 1; documented seam to (b); never (c) for review labor** (Finding 3) | **Is the operator inside the threat boundary?** If yes (CPD/subpoena risk realized against the host), prioritize (b) sooner at the cost of inclusion (G4) + key-recovery burden (G8). Genuine values choice. |
| **Per-passage display** | persistent global handle (APCG §3.2 as written) vs per-passage display name | **per-passage display name** (hard requirement + context-collapse, Finding 2/3) | Costs the "recognizable trusted reviewer" affordance; mitigated by opt-in pseudonym attribution on revisions (APCG §5.5) |
| **Bridging signal** | gate vs advisory vs omit | **advisory confidence input only** (Finding 4) | Bridging-as-gate breaches visibility floor (G1) given 13.55% coverage / 26h latency [arXiv 2510.09585]; advisory keeps the signal without the floor breach |
| **Revision model** | mutate Target vs new hash-chained Target | **new Target + `enrichment.revision_history[]` chain** (Finding 5) | None on spec-safety (forced by FROZEN hash); UI cost is building a diff+history view (coordinate A1) |
| **Decision rule** | consensus vs sociocratic consent | **sociocratic consent** (APCG §4.4, Finding 4) | Shifts burden to objector — intended, corrects marginalized-contributor burden-of-proof asymmetry (APCG §4.1) |

**Verdict on the resolved tension (BRIEF §2.1).** The owner's steer is *correct and load-bearing*: the
weight ladder is what lets low-assurance input be **included but non-dominant**, which is the political
resolution. A3's contribution is the **mechanism** the steer left open: per-passage display names + a
**tier LABEL** (never a cross-passage id) in the public payload, backed by architecture (a) now and (b)
later. The hard problem in the charge — "how can a reputation-bearing contribution earn ≤1.0 weight WITHOUT
exposing a cross-passage linkable identifier?" — has a clean Phase-1 answer (the server emits the label, not
the id) and a clean eventual answer (an anonymous-credential ZK proof emits the tier without an id), and the
**same enrichment field serves both**, so the choice is deferrable.

## 8. Open questions / unverified (severities capped at MODERATE per §5)

1. **[MODERATE, design]** **Operator-in-threat-boundary decision.** The (a)-vs-(b) flip hinges on it; A3
   cannot decide it. Needs owner arbitration with the community board (APCG §9 board controls). *Positive
   probe: if the operator is in-boundary, (a)'s relink map is a subpoena target and (b)'s issuance path must
   be funded for Phase 1 — a resourcing question, not just a crypto one.*
2. **[MODERATE, technical, UNVERIFIED]** **In-browser ZK feasibility for (b).** I cited that CL/Idemix/
   AnonCreds/BBS+ exist and provide issuer-verifier-collusion unlinkability, but I did **not** benchmark
   in-browser proof-generation latency on low-end devices (the APCG §3.4 prepaid-phone user). Claim capped
   at MODERATE; A6/GeoPulse should benchmark before committing (b) to any timeline.
3. **[LOW, governance]** **Tier-label granularity.** Three labels (anon/pseudo/reputation-bearing) vs more.
   More granularity leaks more about a contributor → erodes unlinkability. Recommend staying at three.
4. **[LOW, open in APCG itself]** APCG §10.2 Q2 (Steward eligibility), Q6 (cross-district review ethics),
   Q7 (org vouching cap) bear on who reaches the reputation-bearing tier; inherited, not resolved here.
5. **[LOW, UX]** Stylometric/linguistic relinkage (APCG §3.1 rates this **Weak**, "not addressed
   architecturally"). Per-passage display names do **not** defeat stylometry — a prolific reviewer's prose
   can be linked across passages by an adversary doing authorship analysis. **No A3 architecture fixes
   this**; it is an honest residual limit. *Positive probe: if it existed as a mitigation it would look like
   client-side style-normalization or per-passage length caps; neither is proposed, and both fight usability
   — so I flag it as an accepted limitation, not a solved problem.*

## 9. Negative-claim triangulation (BRIEF §13)

**Claim: "APCG's identity/pseudonym system is design-only, not yet implemented; Finding 3's 'ship (a)' means
build it green-field, not modify existing code."**
- **Where I looked:** `grep` across `/home/cgraziul/GeoPulse` (excl. `node_modules`/`.git`) for
  `generateKey|P-256|ECDSA|wordpair|pseudonym|crypto.subtle.(generateKey|sign)` in `.ts/.tsx/.js/.py/.md`;
  inspected `client/src/utils/vciteHash.ts`, `client/src/components/governance/`, and searched for any
  `*apcg*`/`*governance*` service directory.
- **Null results:** zero `generateKey`/`ECDSA`/`P-256` in client/server source; the only client
  `crypto.subtle` use is **SHA-256 hashing** (`vciteHash.ts:80`), not identity. `components/governance/`
  contains only `AdvisoryBoardStatus.tsx` + `CharterStatus.tsx` (status displays). No APCG microservice on
  disk. `pseudonym` matches were in **cache-key** code and **design docs**, not an identity module.
- **Positive probe:** if the identity system were implemented, it would appear as an ECDSA `generateKey`
  call + a pseudonym-derivation util + a signature-verifying governance API. None exists. → **Confirmed
  design-only.** Consequence: (a) is a *green-field build*, which makes the (a→b) migration seam (Finding 3)
  a forward design choice, not a refactor of shipped code.

## 10. Sources (tiers: 5=foundational/systematic · 4=peer-reviewed · 3=standards/primary-design · 2=reputable secondary)

- **[T5] Douceur, J. R. (2002).** *The Sybil Attack.* IPTPS 2002, LNCS 2429. Microsoft Research.
  https://www.microsoft.com/en-us/research/publication/the-sybil-attack/ — cheap unverified identities ⇒
  reputation systems are Sybil-vulnerable; grounds the weight-ladder rationale (anon ≈0.01). *Read via MSR
  abstract + Wikipedia/ScienceDirect corroboration; core claim verified.*
- **[T5] Marwick, A. E., & boyd, d. (2011).** *I Tweet Honestly, I Tweet Passionately: Twitter Users,
  Context Collapse, and the Imagined Audience.* New Media & Society 13(1):114–133.
  https://journals.sagepub.com/doi/10.1177/1461444810365313 (open PDF: https://tiara.org/wp-content/uploads/2018/05/Marwick_boyd_TweetHonestly.pdf)
  — context collapse / imagined audience; grounds per-passage display unlinkability as a default and as a
  net-vulnerability reducer. *Abstract + PDF passage verified.*
- **[T4] Camenisch, J., & Lysyanskaya, A. (2001).** *An Efficient System for Non-transferable Anonymous
  Credentials with Optional Anonymity Revocation.* EUROCRYPT 2001, LNCS 2045.
  https://link.springer.com/chapter/10.1007/3-540-44987-6_7 — unlinkability even under issuer–verifier
  collusion + selective disclosure (Idemix/AnonCreds lineage); architecture (b)'s portable-reputation proof.
- **[T4/T3] BIP32-wallet security analyses:** Das & Erwig et al., *The Exact Security of BIP32 Wallets*
  (https://eprint.iacr.org/2021/1287.pdf) and *BIP32-Compatible Threshold Wallets*
  (https://eprint.iacr.org/2023/312.pdf) — HD-derived child keys are unlinkable while the chaincode stays
  hidden; architecture (b)'s per-passage key derivation.
- **[T4] Truong et al. (2025).** *Community Notes are Vulnerable to Rater Bias and Manipulation.*
  arXiv:2511.02615. https://arxiv.org/pdf/2511.02615 — rater bias + coordinated infiltration of the rater
  pool; bridging-as-gate failure mode. *Fetched; failure modes verified.*
- **[T4] (2025).** *From Birdwatch to Community Notes: four years of community-based content moderation.*
  arXiv:2510.09585. https://arxiv.org/html/2510.09585v1 — **13.55%** coverage, **87.7%** stuck "Needs More
  Ratings," **26h** (–75.5h) latency, power-user concentration (33,186-note bot). *Fetched; numbers verified.*
- **[T3] W3C (2017).** *Web Annotation Data Model.* https://www.w3.org/TR/annotation-model/ — `modified`/
  `created`/`generator`/`TimeState` for resources that change over time; **no** `hasReplacement` — grounds
  the hash-chained revision lineage (Finding 5). *Fetched; property set verified.*
- **[T3] GeoPulse APCG design (2026-04-16).** `/home/cgraziul/GeoPulse/docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md`
  — §3 identity/threat model, §4 roles/sociocratic consent, §5.5 revision tracking, §7 design-justice, §8
  PVEST, §9 sovereignty, §10 tensions. *Read in full.*
- **[T3] Community-governance FRAMEWORK + §05 socioemotional.**
  `/home/cgraziul/GeoPulse/.claude/research/community-governance-framework/{FRAMEWORK.md,research/05-socioemotional.md}`
  — socioemotional-health invariant; PVEST (Spencer et al. 1997, *Dev. & Psychopathology* 9(4):817–833,
  DOI:10.1017/S0954579497001454); SAMHSA 2014; Edmondson 1999; Roberts 2019; Gray & Suri 2019; Brignull
  2010; the §8 scaffolding-vs-manipulation decision rule. *Read.*
- **[T3] VCITE schema.** `/home/cgraziul/vcite/schema/vcite.schema.json` — `Target.additionalProperties=false`,
  `Enrichment.additionalProperties=true`; the spec-safety boundary (Finding 1). *Read.*

— end A3 —
