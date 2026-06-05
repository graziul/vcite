# R2 — Architecture + Threat Model: Central / Federated / Self-Sovereign

**Axis:** Architecture + Threat Model + Spec-Safety for the proposed VCITE-network-wide
identity + attention layer.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Effort:** max. **Status:** in progress.

**Scope (what THIS file owns).** The central/federated/self-sovereign fork formally
(component diagrams); the G1 collision in full; the operator-in-threat-boundary
contradiction + its resolution; whether auto-append + browser-detect is a cross-site
tracking/fingerprinting surface (the sharpest technical threat) + the neutralizing
design; composition with CDSO federation/subsidiarity; and a G6 spec-safety
construction proof. **Out of scope (do NOT duplicate):** R1 owns the prior-art system
catalog (ORCID/DID/Nostr/AT-Proto mechanisms); R3 owns the attention-pool feed-ranking
/ beneficiary-test design. I treat the attention feed ONLY as a separate component in
the diagrams (binding constraint #1) and never wire it into the registry.

**Two binding constraints (load-bearing for this axis).**
1. **DECOUPLE the attention pool from the identity/validation layer** — two subsystems,
   each optimized for its own function; the ONLY coupling is a deliberate, bounded
   "transfer membrane" (Round-3 §4.4 model: *"an off-ramp that rents a narrow on-ramp
   it does not let into the building"*). My diagrams keep the attention feed and the
   identity registry as SEPARATE components; the feed is not wired into the registry.
2. **"Virality = legitimacy" is REJECTED** (the QF Sybil-uniqueness collision with the
   no-identity-map invariant = the same G1 collision). Adaptation buys reach, not
   legitimacy. I do not re-import the hinge.

**Citation tiers (ResearchOr).** T5 canonical standard/seminal; T4 peer-reviewed/primary
spec; T3 reputable secondary; T2 named blog; T1 anon (triangulate-only). External-system
claims web-verified. Internal corpus cited `file:line` via R0 abbreviations (WLO, DESIGN,
A3, FRAMEWORK, APCG, SPEC, SCHEMA, VALID, PREMORTEM, ORIENT).

---

## PRE-ASSESSMENT (written before any external source read; my independent prior)

**Question put to me:** can the centrally-managed registrar (ID-hashes→profiles,
operator-held) be made gate-clearing at NETWORK scale?

**My prior, stated plainly (anti-sycophancy §1 — the collision leads):**

> **LOW** that the literal central registrar clears G1 for any sensitive/policing
> domain — and the probability *falls* as scope widens. A single operator-held
> relink map covering EVERY project that drops VCITE in is architecture (a)
> (A3:111-119; DESIGN:171-172) promoted to network scale: it concentrates the
> 23andMe failure mode (one Ch.11 / one breach / one subpoena exposes every
> project's contributors at once) into a single target. The attorney the framework
> requires (FRAMEWORK §8 item 4b) cannot sign that for policing data (VALID:21).
> Centralizing does not relax G1; it MULTIPLIES the blast radius. This is a
> structural verdict, not a tuning problem — no consent flow, encryption-at-rest,
> or board policy removes a map that a subpoena can reach (WLO:36 "board consent is
> not sufficient").

**But (anti-sycophancy §2 — do not manufacture problems; central is genuinely fine where
the threat model is absent):**

> **MODERATE-to-HIGH** that the SAME central registrar is perfectly acceptable for
> **explicitly low-stakes domains** — a domain naming no officer, no incident, no
> identifiable community member. G1's launch-blocking FORCE is a property of the
> threat model, which is a function of the domain (FRAMEWORK:41; WLO:48). On a
> cold domain that force is *absent* (WLO:48: "On a domain naming no officer/
> incident/community-member, that force is absent"). ORCID is a live, useful,
> central registry precisely because researcher-authorship is a low-coercion
> domain. So the honest verdict is NOT "central is bad" — it is **central is
> domain-scoped**: fine below the sensitivity line, attorney-unsignable above it.

**My prior on the resolution (the reframe the owner needs):** **HIGH** that the benefits
the owner actually wants — frictionless portable identity, recognition, cross-project
continuity of voice, discovery, easy adoption — are deliverable WITHOUT the central
custodial map, by an operator-blind self-sovereign core (arch (b)) plus a discovery
INDEX (not a custodian) and a per-CDSO identity SCOPE (petnames, WLO:266). The owner's
stated desire for "operator-blindness AND centrally-stored profiles" is a genuine
contradiction; I expect it resolves by dropping GLOBAL custodial profiles and keeping
CDSO-LOCAL trusted pseudonyms + a self-held key.

**My prior on the sharpest technical threat (auto-append + browser-detect):** **HIGH**
that a single token that travels with citations across ANY project is a cross-site
correlation vector — a supercookie / persistent cross-context identifier — and that
this is a distinct threat from G1 (it harms the USER's unlinkability across sites even
if the operator holds no map). I expect it is neutralizable, but ONLY by per-domain
token derivation (no single global identifier on the wire) + explicit per-context
consent — i.e., the auto-append-everywhere behavior as literally specified must be
redesigned, not shipped.

**My prior on spec-safety (G6):** **HIGH (near-certain) PASS by construction**, because
the registry is service/governance metadata that need not touch the VCITE object at
all; and where identity DOES touch an object it can only live under `enrichment.*`
(open), never `captured_by` (FROZEN `author|tool|model`, SCHEMA:35) or `target`
(closed, SCHEMA:142). This is a construction proof, not a probability.

I now test each prior against the primaries and external standards.

---

## FINDING A — The central/federated/self-sovereign fork, formally

Three architectures, each as a component diagram. The convention across all three:
boxes are components; **`[ID-REG]`** = identity/validation registry; **`[FEED]`** = the
"pool of public attention" (discovery feed); **`[CLIENT]`** = the user's browser/agent
holding the local anon ID and (optionally) a token; **`[VCITE-OBJ]`** = a citation
object on some host project. **The arrow `[FEED] ⇠┊membrane┊⇢ [ID-REG]` is the ONLY
permitted coupling** — a deliberate, bounded transfer membrane (binding constraint #1:
"an off-ramp that rents a narrow on-ramp it does not let into the building"). In every
diagram the feed is a separate box; it is never inside the registry, and the registry
never reads the feed. **Where identifying info lives** is annotated `⟦…⟧` on each box.

The membrane is unidirectional and lossy by design: the registry MAY publish a
*coarse, non-identifying* signal outward to the feed (e.g. "a Well-validated-tier
contribution exists on passage P") — it MUST NOT accept engagement signals inward as
inputs to validation (constraint #2: virality ≠ legitimacy; the feed cannot manufacture
tier). R3 owns the feed's internal ranking; I only fix the membrane's shape and
direction here.

### A.1 — CENTRAL (ORCID / Gravatar-style single registry) = the literal proposal

```
                         ┌───────────────────────────────────────────┐
                         │  CENTRAL OPERATOR (single org, IDEP-run)    │
                         │                                             │
   ┌──────────┐  token   │  ┌─────────────────────────────────────┐   │
   │ [CLIENT] │─────────▶│  │ [ID-REG]  ⟦RELINK MAP⟧               │   │
   │ anon_id  │  sign-in │  │  account_id ↔ token ↔ profile        │   │
   │ + token? │◀─────────│  │  ↔ identifying-info (email/etc.)     │   │  ← arch (a)
   └────┬─────┘  mint     │  │  ↔ EVERY contribution, ALL projects │   │    at NETWORK
        │                 │  └──────────────┬──────────────────────┘   │    scale
        │ auto-append     │      membrane    ⇣ (coarse pub. signal)     │
        │ token to        │  ┌──────────────────────────────────────┐  │
        ▼                 │  │ [FEED]  cross-project activity/dir.   │  │
   ┌───────────┐          │  └──────────────────────────────────────┘  │
   │[VCITE-OBJ]│          └─────────────────────────────────────────────┘
   │ enrichment.identity ◀── token resolves at [ID-REG] to a global profile
   └───────────┘
```

- **Who holds what.** One operator holds **one global relink map**:
  `account_id ↔ token ↔ identifying-info ↔ every contribution on every project`.
- **Where identifying info lives.** Inside `[ID-REG]`, custodially, in plaintext or
  operator-decryptable form — the operator can resolve token→person on demand.
- **How a token attaches to a VCITE object.** The client auto-appends the token; the
  host writes it under `enrichment.identity.token` (G6-safe — see Finding F); a reader's
  renderer resolves the token AT the central registry to a profile.
- **Feed placement.** Separate `[FEED]` box; fed only the coarse membrane signal.
- **Verdict pointer.** This **IS architecture (a)** (operator-held map, A3:111-119;
  DESIGN row "(a) operator holds map", DESIGN:163-169) lifted from one project to the
  whole network. Gate analysis: Finding B.

### A.2 — FEDERATED (many community-run registrars/relays; ActivityPub / AT-Proto-style)

```
   ┌──────────┐        ┌───────────────────────┐   ┌───────────────────────┐
   │ [CLIENT] │──tok──▶ │ CDSO-A REGISTRAR       │   │ CDSO-B REGISTRAR       │
   │ anon_id  │        │ [ID-REG_A] ⟦local map⟧ │   │ [ID-REG_B] ⟦local map⟧ │
   │ + token? │◀──────  │ account↔token↔profile  │   │ account↔token↔profile  │
   └────┬─────┘ (home   │ (CDSO-A members only)  │   │ (CDSO-B members only)  │
        │        reg.)  └───────────┬────────────┘   └───────────┬───────────┘
        │                  membrane ⇣                  membrane  ⇣
        │ auto-append   ┌────────────────────────────────────────────────────┐
        ▼               │ [FEED] relay mesh — cross-registrar discovery        │
   ┌───────────┐        │ (separate relays; subscribe to coarse signals only)  │
   │[VCITE-OBJ]│        └──────────────────────────────────────────────────────┘
   │ enrichment.identity = {registrar: CDSO-A, token: …}  (home-server resolvable)
   └───────────┘
```

- **Who holds what.** *Each* registrar holds a *local* relink map for *its* community's
  members (the home-server model, AT-Proto PDS / Mastodon instance). No single party
  holds the whole network's map. **Each local map is, however, still arch (a) at the
  community scope** (an operator-held map for that community) — Finding B shows this
  launders rather than removes G1 risk.
- **Where identifying info lives.** In the user's HOME registrar (the CDSO that governs
  them), not in a global store. A discovery INDEX (≈ AT-Proto's `did:plc` directory,
  T4: did-method-plc, 2024; criticized as a centralization point, spin-out planned)
  resolves "which registrar holds X" — but the directory holds pointers, not the
  identifying info, if built as index-only.
- **How a token attaches.** Token carries a registrar reference; a reader resolves it at
  the *home* registrar. Cross-registrar verification uses the index to find the home.
- **Feed placement.** A separate **relay mesh** (AT-Proto's feed-generators / ActivityPub
  relays are *already* separate services from the identity PDS — this is the real-system
  precedent that binding-constraint #1 mirrors). Relays subscribe to coarse signals.
- **Verdict pointer.** ≈ architecture **(c)** with partner/threshold custody
  (DESIGN:163-169 "(c) independent / threshold"). Finding B: a *single-partner* local map
  is "just as subpoenable as GeoPulse" (WLO:108); threshold custody is defeated by a
  coordinated *same-jurisdiction* subpoena (WLO:108).

### A.3 — SELF-SOVEREIGN (user holds own keypair/DID; registrar = discovery INDEX only)

```
   ┌───────────────────────────────────────┐
   │ [CLIENT]  ⟦MASTER KEY + per-domain     │   user holds the only relink-capable
   │  derived keys + VC store⟧              │   secret; NO operator holds a map
   │  k_p = HD-derive(master, domain/passage)│
   │  ZK proof: "tier ≥ Well-validated"     │
   └───┬───────────────────────────────┬────┘
       │ publishes only:                │ registers only:
       │  per-passage pubkey + ZK tier  │  DID document (pubkeys, service endpoints)
       ▼                                ▼
   ┌───────────┐               ┌───────────────────────────────────────────┐
   │[VCITE-OBJ]│               │ [ID-REG] = DISCOVERY INDEX (operator-BLIND) │
   │ enrichment.identity =     │  DID → DID-document.  NO identifying info.  │
   │  {did:…(per-domain),      │  Cannot resolve DID → person.               │
   │   zkproof:…, tier:…}      │              membrane ⇣ (coarse signal)     │
   └───────────┘               │ ┌─────────────────────────────────────────┐ │
                               │ │ [FEED] discovery — subscribes to coarse  │ │
                               │ │  per-passage tier signals only           │ │
                               │ └─────────────────────────────────────────┘ │
                               └───────────────────────────────────────────────┘
```

- **Who holds what.** The **user** holds the master key + a verifiable-credential store.
  The registrar holds only a **DID-document index** (public keys + service endpoints) —
  it is a *resolver*, not a *custodian*. This is the W3C DID model (T5: W3C DID Core
  v1.0, 2022 / v1.1 CR, 2026) and the Nostr keypair model.
- **Where identifying info lives.** With the user. The registrar is **operator-blind**:
  no `token → person` resolution exists for it to surrender (clears G1 by construction —
  Finding B). To stop the DID itself becoming a correlator, the client derives
  **per-domain / per-passage** child keys and proves tier via ZK (arch (b): A3:148-149).
- **How a token attaches.** What attaches under `enrichment.identity` is a per-context
  DID + a ZK tier proof — not a globally-resolvable account handle. A reader verifies the
  ZK proof *locally* (no registry round-trip needed to confirm tier).
- **Feed placement.** Separate discovery `[FEED]`; coarse signals only.
- **Verdict pointer.** ≈ architecture **(b)** HD-keys + ZK (A3:148-149; DESIGN row
  "(b) Strong"). The only architecture clearing G1 for policing **by construction**
  (DESIGN:182; WLO:74).

**One-line map (the spine of the rest of this file):**

| Proposed arch | = crux arch | Operator holds person↔key map? | Blast radius if breached |
|---|---|---|---|
| CENTRAL | **(a)** | YES — one global map | **Whole network at once** |
| FEDERATED | **(c)** | YES — one per registrar | One community per breach; *same-jurisdiction coordinated subpoena collapses the set* |
| SELF-SOVEREIGN | **(b)** | **NO** (operator-blind) | None to surrender |

---

## FINDING B — The G1 collision, in full

**G1 (R0).** "No operator/single-party-held relink map reachable by subpoena, breach, or
bankruptcy. Board consent is *not* sufficient" (WLO:36), and the design "Must be
**signable by an external digital-rights attorney**" (WLO:36, FRAMEWORK §8 item 4b).
**G1's launch-blocking FORCE is domain-dependent** (FRAMEWORK:41; WLO:48).

### B.1 — CENTRAL = arch (a) promoted to NETWORK scale → the failure is multiplied, not relocated

A "centrally-managed registrar of ID-hashes→profiles" is, *as literally stated*, an
operator-held `key/token ↔ pseudonym ↔ person` map. That is the textbook definition of
architecture (a): "the server emits … a fresh per-passage display pseudonym drawn from a
**server-side random map** … and … a tier label" (A3:117-119); DESIGN's comparison row
reads "(a) operator holds map" (DESIGN:163-169). A3 itself attaches the explicit cost:
"The server is *trusted not to publish the relink map*" (A3:138).

The single-project version of (a) was **REJECTED for any write path on policing data**:
"for **policing data, architecture (a) is rejected for any write path** — its
operator-held relink map is the GTFO-ICE exposure (KS-2; 23andMe)" (DESIGN:171-172), and
"the digital-rights attorney the framework *requires* … cannot sign architecture (a)"
(DESIGN:268); confirmed at VALID:21 ("architecture (a)'s operator-held relink map is
non-signable by the required attorney for policing data … **CONFIRMED**").

**Network scale makes this strictly worse, by a precise mechanism.** At single-project
scope the map's blast radius is one project's contributors. A network-wide registrar that
every project drops VCITE into makes the map the relink store for *every* contributor on
*every* participating project simultaneously. One subpoena, one breach, or one bankruptcy
sale now exposes the entire network at once. The owner's own framing names this:
*"Centralizing makes the registry a single subpoena/breach/bankruptcy target for every
project at once"* (QUEUED-PROMPT:54). The 23andMe precedent is the load-bearing analogue —
Chapter 11, ~15M profiles offered for sale, a 28-state-AG objection (QUEUED-PROMPT:54;
the engagement's KS-2). Centralization does not relax G1; it **multiplies the blast
radius** while leaving the map exactly as subpoenable. Board policy cannot cure it —
"board consent is *not* sufficient" (WLO:36) because a subpoena or a bankruptcy trustee
bypasses the board (the 23andMe mechanism).

**WHERE G1 forbids CENTRAL vs permits it (the domain-dependence — anti-sycophancy both
directions):**

- **FORBIDS** (launch-blocking): any **sensitive / policing** domain — a domain naming an
  officer, an incident, or an identifiable community member. There the GTFO-ICE threat
  model is what makes the legal/safety base launch-blocking (FRAMEWORK:41), and arch (a)
  is attorney-unsignable (VALID:21). At network scale this extends to *any* participating
  project that touches sensitive data — and a *shared* central registry cannot be
  attorney-signable for the policing project even if other projects on it are benign,
  because the same map holds the sensitive contributors too.
- **PERMITS** (genuinely fine — do not manufacture a problem here): an **explicitly
  low-stakes** domain naming no officer/incident/community member. "On a domain naming no
  officer/incident/community-member, that force is absent" (WLO:48); "The launch-blocking
  force of G1/G2 is a property of the **threat model**, which is a function of the
  **domain**" (WLO:48). ORCID is the live proof: a central registry of researcher
  identities is useful and uncontroversial precisely because scholarly authorship is a
  low-coercion domain. **For a low-stakes-only network, CENTRAL is acceptable.** The
  defect is not centralization per se; it is centralization *spanning the sensitivity
  line* — a shared central registry cannot be re-scoped per-project, so it inherits the
  most-sensitive participant's threat model.

### B.2 — FEDERATED = arch (c): a single-partner map launders risk; threshold defeated by same-jurisdiction subpoena

Federation distributes the map into many per-community maps. This *feels* like a fix and
is genuinely better than one global map (a breach is bounded to one community, and a
subpoena in jurisdiction X cannot by itself reach a registrar in jurisdiction Y). But the
corpus is explicit that it does not *clear* G1 by construction:

- A *single* partner holding a plaintext (local) map "is **'just as subpoenable as
  GeoPulse'**" — it **relocates** the risk, it does not remove it (WLO:108; the gate's
  FAILS list: "a single-partner plaintext map (relocates the risk, does not remove it —
  WLO:108)", R0 G1).
- Threshold/MPC custody across partners "is defeated by **coordinated same-jurisdiction
  subpoena**" (WLO:108). If the threshold-holders sit in one legal jurisdiction (the
  common case for a US-based civic network), one coordinated legal action compels the
  whole quorum.
- The only *clean* federated variant — issuance with **no map at all** — "**is** Option B"
  (WLO:108; DESIGN:184), i.e. it has collapsed into self-sovereign (b). So a federation
  *clears* G1 only by becoming operator-blind at each node, at which point it is the
  self-sovereign architecture wearing a federation topology.

**Net:** FEDERATED reduces blast radius and raises the legal cost of a network-wide
compromise (real, MODERATE value), but per node it is still arch (a) at community scope
and is attorney-unsignable for a policing CDSO unless that node is itself operator-blind.
The honest reading: federation is a **deployment topology**, not a G1 solution; the G1
solution is operator-blindness, which can be deployed centrally OR federated.

### B.3 — SELF-SOVEREIGN = arch (b): clears G1 by construction

The user holds the key; the registrar holds only a DID-document index and can resolve
neither token→person nor pseudonym→key. "the client derives a child keypair
`k_p = HD-derive(master, p)` … The **public child keys are mutually unlinkable** … an
**anonymous credential / ZK proof**" (A3:148-149). Because no operator-held relink map
exists, there is nothing for a subpoena/breach/bankruptcy to reach: "only architecture
clearing G1 for policing **by construction**" (DESIGN:182; mapping table R0). This is the
gate-clearing core regardless of whether discovery is centralized or federated.

**G1 verdict table:**

| Arch | = crux | Clears G1? | Where |
|---|---|---|---|
| CENTRAL | (a) | **NO** for sensitive/policing (attorney-unsignable, VALID:21); **YES** for explicitly low-stakes (force absent, WLO:48) | network scale multiplies blast radius |
| FEDERATED | (c) | **NO** by construction (single-partner = subpoenable, WLO:108; threshold = same-jurisdiction subpoena); clean no-map variant = (b) | per-node arch (a) at community scope |
| SELF-SOVEREIGN | (b) | **YES by construction** (operator-blind, DESIGN:182) | nothing to surrender |

---

## FINDING C — The operator-in-threat-boundary contradiction, named and resolved

**The contradiction, stated plainly.** The owner wants two things that, *as literally
combined*, cannot both hold:

1. **operator-blindness** — the operator must not be able to relink token→person (the G1
   requirement); AND
2. **"centrally-stored profiles"** — a central party stores identifying-info-bearing
   profiles bound to tokens (the literal registrar).

A party that *stores the profiles* is, by definition, *inside the threat boundary*: it
can be subpoenaed/breached/bankrupted to surrender exactly the token→person mapping that
(1) forbids. You cannot have a custodian that holds the profiles and is simultaneously
blind to them. This is not a tuning gap; it is a definitional contradiction — the same
one Zooko's triangle predicts: "**Sybil-resistant + usable** tends to require an operator
who can see/link identities — exactly the **G1 relink map**" (WLO:264).

**The Zooko-triangle framing (WLO §11; Wilcox-O'Hearn 2001, T5).** The identity
requirement is a trilemma — of *decentralized / secure / human-meaningful*, pick ~2:
"operator-blind ≈ decentralized … usable pseudonyms ≈ human-meaningful … Sybil-resistant
≈ secure" (WLO:259-262). The owner's combination tries to max all three: a *global*,
*human-meaningful*, *centrally-stored* profile (human-meaningful + secure) that is also
operator-blind (decentralized). That corner of the triangle is the relink map.

**The resolution — drop one conjunct deliberately (petnames + per-domain/per-CDSO scope).**
The escape, per WLO §11 and the W3C/DID literature independently, is to **drop GLOBAL
human-meaningful names and keep CDSO-LOCAL trusted pseudonyms**: "**The escape is petnames
(Stiegler/Miller): drop GLOBAL human-meaningful names; keep CDSO-LOCAL trusted
pseudonyms**" (WLO:266). Concretely this dissolves the contradiction in three moves:

- **(i) No global custodial profile.** The thing that was "a centrally-stored profile"
  becomes a *self-held* identity (master key + VC store on the client, Finding A.3). The
  registrar stores only a **discovery index** (DID-documents = public keys + endpoints),
  which carries no identifying info — so there is no profile store to subpoena. The
  operator is blind because it never holds the secret. This *keeps* the owner's
  cross-project-continuity benefit (a stable self-held identity travels) while removing
  the custodial map.
- **(ii) Per-domain / per-CDSO identity SCOPE.** Identity is scoped to the **same unit
  that governs opening** — the CDSO. Within CDSO-A a contributor has a stable,
  *locally* human-meaningful petname ("the trusted annotator we know as Maple"); that
  petname does NOT resolve to a global handle or to identifying info, and does NOT
  correlate across CDSOs. This is exactly the W3C DID prescription arrived at
  independently: "DID controllers can mitigate this privacy risk by using **pairwise
  unique DIDs** … each DID acts as a pseudonym" and "the anti-correlation protections …
  are easily defeated if the data in the corresponding DID Documents can be correlated"
  (W3C DID Core v1.0, 2022, Privacy Considies, T5). Pairwise/per-relationship DIDs =
  per-CDSO petnames.
- **(iii) Sybil-resistance moved off the operator and onto ZK + bridging.** Because the
  operator is blind, Sybil-resistance cannot come from an operator who "sees" everyone.
  It comes from costly/bridged credential issuance proven in zero-knowledge (arch (b)'s
  ZK tier proof, A3:148-149) — which is the G4 requirement anyway ("diversity/bridging
  … **or** costly issuance — **not** headcount", R0 G4). This keeps "secure" without the
  operator-held map.

**What the resolution keeps vs sacrifices (honest ledger).**
- **Keeps:** operator-blindness (G1 ✔), cross-project continuity of a *self-held* voice,
  per-community recognition (a real petname people trust), Sybil-resistance via ZK/bridging.
- **Sacrifices:** a single *global* human-meaningful handle (you are not "@alice
  everywhere" in a way the operator can resolve to Alice) and operator-side convenience
  features that need to see identities (global block-lists, central abuse adjudication —
  these move to the CDSO scope).
- **Cap.** Zooko's triangle is "a strong heuristic, not a proven impossibility (MODERATE
  on the impossibility)" (WLO:266). So I state the contradiction as **HIGH-confidence
  real** (it follows from the definition of custody) and the petname escape as the
  **standard, well-attested resolution** — not as a claim that no clever scheme could ever
  do better. The resolution does not require believing the impossibility; it requires only
  that IDEP *choose which conjunct to relax*, which the per-CDSO scope does cleanly.

**Composition note (forward ref to E).** Per-CDSO identity scope is not a side-effect; it
is the *same* subsidiarity boundary that the CDSO ladder uses to govern opening. Identity
scope = governance scope. Detailed in Finding E.

---

## FINDING D — Is auto-append + browser-detect a cross-site tracking / fingerprinting surface? (THE SHARPEST TECHNICAL THREAT)

**The mechanism as literally specified.** "the VCITE protocol **AUTO-APPENDS the token**
alongside the local anon ID (users never re-enter it); **BROWSERS DETECT** whether a user
has a token and include it (or not) per context" and "identity travels with citations
across ANY project that drops VCITE in" (QUEUED-PROMPT:52). Decompose: a *single, stable*
token + a browser mechanism that *automatically attaches it* to outbound citation activity
on *every participating site*, without per-act user action.

**The verdict: as literally specified, YES — this is a cross-site correlation vector, a
supercookie-class persistent identifier.** This is a threat *distinct from and additional
to* G1: even an operator who holds no relink map cannot stop a *global token on the wire*
from letting any two participating sites (and any observer) link a user's activity across
contexts. G1 is about the operator; this is about everyone else. The single sharpest way
to see it: **the design is structurally the Verizon UIDH "permacookie."**

### D.1 — The supercookie / UIDH analogue (the exact precedent)

Verizon's UIDH was "an HTTP header field — X-UP-SUBNO or X-UIDH — **automatically added**
by Verizon's network infrastructure to **every outbound HTTP request** from a mobile
device, containing a base64-encoded string **uniquely tied to the subscriber's account**"
and "**every website visited and every advertising network** on that website could use the
X-UIDH, and they didn't need permission" (TechTarget / ExpressVPN reporting, 2015-2016,
T3). It was cross-browser and effectively undeletable ("unlike cookies, they can't really
be deleted"; "does not matter which web browser is being used", T3). The **FCC forced
Verizon to stop** following 2016 enforcement (T3) — i.e. an auto-appended, account-bound,
cross-site identifier attached without per-context consent was found unacceptable by a US
regulator. The proposed auto-append token is the *same shape*: a stable account-bound
identifier, attached automatically, usable by every participating site. The fact that
IDEP's intent is benign (recognition, continuity) does not change the surface — UIDH's
intent was also "just" an identifier; the harm is structural.

A related class to disclose: **respawning / evercookie** — "writing the same identifier to
multiple storage locations … if deleted from one location, it restores itself from
another" (T3). "Browser-detect whether a user has a token" implies client-side storage of
the token; if that storage is replicated or re-derivable, the token inherits
evercookie-style persistence. Design must avoid making the token re-spawnable.

### D.2 — Browser fingerprinting amplifies it (EFF Panopticlick / Cover Your Tracks)

Even *without* a token, "browsers were leaking information that allowed web trackers to
follow their movements" — EFF's Panopticlick (2010) / Cover Your Tracks showed browser
configuration alone often yields a **unique** fingerprint (EFF, 2010/2020, T4). The danger
for this design: a token that is *intended* to be per-context or rotating can be
**re-linked across contexts by fingerprint** — "even if your privacy add-ons are working
well, you may still be vulnerable if your browser fingerprint is unique" (EFF, T4). So
per-domain token derivation (D.4) is *necessary but not sufficient*; the threat model must
disclose fingerprinting as a residual cross-context linker (parallels G5's "cross-passage
stylometry is a DISCLOSED residual, not solvable", R0 G5 — same epistemic posture).

### D.3 — The legal frame: the token is an "online identifier" → personal data + consent

Two independent EU instruments make the auto-append token legally a *consented identifier*,
not a free-floating convenience:

- **GDPR.** Recital 30 names "**online identifiers** provided by their devices,
  applications, tools and protocols, such as … **cookie identifiers** or other
  identifiers" and warns they "may be used to **create profiles** … and identify them"
  (GDPR Recital 30, T5). Article 4(1) includes "an online identifier" in the definition of
  personal data; the ICO confirms this covers cookie-class identifiers (T5/T4). A stable
  cross-site token is squarely an online identifier → **personal data** → the party
  storing/processing it is a **data controller** with erasure/portability/lawful-basis
  obligations (R5 owns the controller analysis; I flag the trigger).
- **ePrivacy Directive Art 5(3) + EDPB Guidelines 2/2023.** Storing or gaining access to
  information on terminal equipment requires **consent or strict necessity**; the EDPB
  reads this broadly — it "covers both personal and non-personal data, including even
  non-identifiable data such as hidden identifiers", and explicitly "**the use of unique
  identifiers derived from personal data for tracking across different datasets is covered
  by Article 5(3)**" (EDPB Guidelines 2/2023, T5). "Browser-detect + auto-append" is
  *precisely* gaining access to a stored identifier and transmitting it across datasets →
  **consent is required, per context**, and silent auto-append fails this.

The W3C's own normative posture agrees: the **W3C Privacy Principles** (W3C Statement,
2025, T5) require Specs to analyze **Unlinkability / Minimization / Tracking**, and
recommend "**using pairwise identifiers for different relationships to prevent unwanted
correlation**" and "enabling users to present multiple identities across contexts,
including ephemeral or anonymous identities". A single auto-appended global token violates
all three (linkable, non-minimal, trackable). The **3p-cookie-deprecation reversal** is
*not* a license to reintroduce cross-site identifiers: Google abandoned *forced* removal
in July 2024 / confirmed no deprecation April 2025 because Privacy Sandbox couldn't
replicate cookie utility AND under CMA competition pressure (CookieYes / DigitalCommerce360
/ Osano, 2024-2025, T3) — it left *existing consent controls in place*; it did not lower
the consent bar for *new* persistent identifiers. If anything it confirms that
cross-site-identifier design is now the most contested surface on the web.

### D.4 — The neutralizing design (what makes it gate-clearing)

The auto-append-everywhere behavior **as literally specified must be redesigned, not
shipped.** Three changes neutralize the tracking surface; together they convert a
supercookie into a privacy-preserving credential:

1. **No global identifier on the wire — per-domain (and ideally per-passage) token
   derivation.** What auto-attaches is `k_ctx = HD-derive(master, domain[, passage])`, a
   *derived* per-context value that is **mutually unlinkable** across contexts (arch (b),
   A3:148-149; pairwise DIDs, W3C DID Core T5). Two sites cannot correlate the same user
   because they never see the same value. The master/token never leaves the client.
2. **Explicit per-context consent (no silent auto-append).** "Browser-detect" may *offer*
   to attach a context credential; it must not attach it without a per-context act of
   consent — this is the Art 5(3)/EDPB requirement (T5) and the W3C "present multiple
   identities … including anonymous" principle (T5). Anonymous-by-default (the owner's
   stated default) is correct; the failure is the *automatic* token attach on top of it.
   Default = local anon ID only; token attaches only on explicit per-context opt-in.
3. **Attach a ZK tier proof, not a resolvable handle.** What a reader needs is "this came
   from a Well-validated-tier contributor", not "this is account #4711". Attaching a ZK
   proof of tier (arch (b)) delivers the recognition benefit with **zero** cross-site
   correlator. Disclose the residual: browser **fingerprinting** can still re-link contexts
   (D.2) — state it as an accepted, disclosed residual (G5 posture), mitigated by standard
   anti-fingerprinting (the user's browser hardening), not claimed solved.

**Architecture sensitivity.** This threat is *architecture-independent in principle* (any
of the three could attach a bad token) but **CENTRAL makes it worst**: a central registry
*wants* a single resolvable token (that is what makes the global profile work), so CENTRAL
structurally pulls toward the supercookie. SELF-SOVEREIGN with per-domain derivation
*structurally resists* it. So D reinforces B: the gate-clearing identity core and the
tracking-safe token design are the *same* design (operator-blind, per-context-derived,
ZK-tier).

---

## FINDING E — Composition with CDSO federation / subsidiarity

**The governing principle.** The CDSO model "operates on the principle of **fractal
subsidiarity**: every decision is governed at the **most proximate level possible**"
(CDSO_FORMATION_TOOLKIT.md:724, T-internal-primary). The CDSO ladder gates *opening* at
that proximate unit: "No rung opens — *informational or police* — until the governing
board crosses a **stated threshold** … **AND ≥1 real CDSO is operating**" (WLO:222 / R1).

**The composition claim: identity SCOPE = governance SCOPE.** Federated identity (Finding
A.2/A.3) scopes a contributor's trusted pseudonym to the **same unit that governs whether
their rung opens** — the CDSO. This is the petname resolution (Finding C) realized as
network topology:

- A contributor's locally-meaningful petname + ZK-tier credential is issued and recognized
  **within their CDSO** — the proximate unit. The CDSO that decides *whether the police
  rung opens for its community* is the same unit that vouches for *who in its community
  may write at the top tier*. The two decisions live at one boundary; neither leaks
  upward to a network operator.
- This **dovetails** with WLO §11's own forward-pointer: per-CDSO scoping "composes with
  (b)'s mechanism (HD-derived per-passage keys, ZK reputation-tier proofs) at the
  police-content rung" (WLO:266 / R0 Zooko section). Identity does not need a network-wide
  namespace; it needs a per-CDSO namespace, federated by a discovery index.
- **Subsidiarity forbids the central map for the sensitive case, on its own terms.** A
  single network registrar holding everyone's map is the *opposite* of "governed at the
  most proximate level" — it elevates the most sensitive identity decision (who-is-who on
  policing content) to the *least* proximate party (a global operator). So the CDSO
  principle independently rejects CENTRAL for the sensitive case, before G1 is even
  invoked: it is a subsidiarity violation as well as a G1 violation.

**How the three architectures compose with CDSO subsidiarity:**

| Arch | Composition with per-CDSO subsidiarity |
|---|---|
| CENTRAL | **Anti-composes** for sensitive domains: one global operator = least-proximate custody (subsidiarity inversion) + G1 fail. Composes fine for a network of *only* low-stakes CDSOs. |
| FEDERATED | **Composes naturally**: one registrar per CDSO = identity custody at the proximate unit; discovery index federates across CDSOs. Residual: each node still arch (a) at community scope unless operator-blind (B.2). |
| SELF-SOVEREIGN | **Composes best**: identity is self-held; the CDSO *vouches/issues credentials* (per-CDSO petname + ZK tier) without custodying keys. Most-proximate possible custody = the user; CDSO governs *recognition*, not *storage*. |

**Decoupling holds across the federation (binding constraint #1).** The attention `[FEED]`
remains a *separate relay mesh* at every scope — per-CDSO or cross-CDSO discovery is a
relay function, never a registry function. AT-Proto is the live precedent that this
separation is real and deployable: feed-generators are distinct services from the
identity-holding PDS and the `did:plc` directory (T4, did-method-plc 2024). The membrane
(coarse outward signal only; no engagement input to validation) is enforced *per node*, so
no CDSO's feed can manufacture another CDSO's tier — constraint #2 (virality ≠ legitimacy)
holds federation-wide by construction, since legitimacy lives in the operator-blind
credential layer and reach lives in the relay layer, and the membrane is one-directional.

**Cap.** HIGH that subsidiarity favors federated/self-sovereign over central for sensitive
content (follows directly from the "most proximate level" principle + G1). The detailed
governance mechanics of per-CDSO issuance are R1/R5 territory; I assert only the
*architectural* composition: identity scope can and should equal governance scope.

---

## FINDING F — Spec-safety: G6 PASS by construction (a construction proof)

**Claim.** Any identity that touches a VCITE object lives under `enrichment.*` ONLY; the
registry itself is **service/governance metadata, NOT VCITE schema**. Therefore G6 passes
**by construction** for all three architectures — this is a proof, not a probability.

**The proof (three steps + a corollary).**

1. **`captured_by` cannot carry identity — FROZEN, closed enum.** The enum is exactly
   `["author","tool","model"]` and is FROZEN: `"captured_by": { "enum": ["author","tool",
   "model"], … "(SPEC §4.1, FROZEN enumeration)" }` (SCHEMA:33-36; SPEC:100). There is no
   contributor/identity value, and adding one "MUST increment the SemVer major version"
   (SPEC §Stability, captured_by FROZEN clause). So a contributor token/DID **cannot** be
   expressed via `captured_by`. (Negative claim, verified by inspection of the enum — not
   asserted.)

2. **`target` cannot carry identity — closed, hash-bearing.** `Target` is
   `"additionalProperties": false` (SCHEMA:142) and is the object the hash is computed over
   (§5, FROZEN). A3 states the asymmetry: "`Target` | **`false`** … **No forum, identity,
   or weight field may be added to `target`**" (A3:67-68). Adding any identity field to
   `target` is rejected by the schema AND would change the hash input on a FROZEN
   algorithm. So identity **cannot** attach to `target`.

3. **The top-level object is closed — no new top-level identity field.** The root is
   `"additionalProperties": false` (SCHEMA:42). A top-level `identity` sibling to
   `source`/`target` is rejected by the schema. So identity **cannot** be a new top-level
   field either.

   **∴ The ONLY schema-legal place an identity can attach to a VCITE object is
   `enrichment.*`** — and `Enrichment` is `"additionalProperties": true` (SCHEMA:203),
   explicitly open: "`Enrichment` | **`true`** | All participatory data … attaches under
   `enrichment.*`" (A3:67-68). Because the hash is computed over `target` only, an
   `enrichment.identity` write is **hash-inert**: it cannot alter `text_exact`/`hash`
   (WLO:41: "hash computed over `target` only → hash-inert"). QED for the
   object-touching case.

4. **Corollary — the registry is not in the schema at all.** The identity+attention
   *registrar* (the `[ID-REG]` and `[FEED]` boxes) is **service/governance metadata**: it
   is infrastructure that *resolves* tokens and *serves* a discovery feed. It is NOT a
   VCITE field and does not appear in `vcite.schema.json`. The only schema contact point is
   the optional, open `enrichment.identity` value a host MAY write onto an object. So the
   entire registry architecture (central, federated, or self-sovereign) is **outside the
   frozen surface by construction** — it cannot violate the spec because it is not *in* the
   spec. The DID/token/ZK-proof live under `enrichment.identity`; the registrar lives in
   service-land.

**Construction-proof one-liner (for the synthesis):** *Identity touches a VCITE object
only via `enrichment.identity` (Enrichment `additionalProperties:true`, hash-inert because
the hash is over the closed `target`); it can never be a `captured_by` value (FROZEN enum
`author|tool|model`) nor a `target`/top-level field (both `additionalProperties:false`);
and the registrar itself is service/governance metadata outside the schema entirely — so
G6 passes by construction for all three architectures.*

**This holds identically for CENTRAL, FEDERATED, and SELF-SOVEREIGN** — the spec-safety is
a property of *where identity attaches to the object* (enrichment-only), not of *how the
registry is decentralized*. The architecture choice is decided by G1/D/E, not by G6; G6 is
satisfied the same way in all three.

**Cap.** Near-certain (this is a schema-inspection proof, not an empirical claim). The only
way to break it is to *change the frozen schema* (add an identity value to `captured_by`
or a field to `target`/top-level), which the Stability section forbids without a SemVer
major bump (SPEC §Stability). An identity layer that respects the freeze is G6-safe with
zero residual.

---

## SOURCE LEDGER (this file)

**External (web-verified), trusted-tier:**

| # | Source | Tier | Used for |
|---|---|---|---|
| 1 | W3C, *Decentralized Identifiers (DIDs) v1.0* (W3C Rec, 2022) + v1.1 (CR, 2026), Privacy Considerations — pairwise DIDs, DID-document correlation, herd privacy | **T5** | C, D.4, A.3 |
| 2 | W3C TAG / Web Privacy Principles TF, *Privacy Principles* (W3C Statement, 2025) — Unlinkability/Minimization/Tracking; pairwise identifiers; multiple/anonymous identities | **T5** | C, D.3, D.4 |
| 3 | GDPR Recital 30 + Art 4(1) (Reg. (EU) 2016/679) — online identifiers incl. cookie identifiers = personal data; profiling/identification | **T5** | D.3 |
| 4 | EDPB, *Guidelines 2/2023 on Technical Scope of Art 5(3) ePrivacy Directive* (2023/24) — unique identifiers derived from personal data, tracking across datasets, consent | **T5** | D.3 |
| 5 | Wilcox-O'Hearn, *Zooko's Triangle* (2001) + Stiegler/Miller petnames (via WLO §11) | **T5** | C |
| 6 | did-method-plc / AT Protocol *did:plc* + PLC directory + feed-generators (AT Proto docs + did-method-plc repo, 2024) — central directory criticism, Swiss spin-out, feed-gen as separate service | **T4** | A.2, E |
| 7 | EFF, *Panopticlick* (2010) / *Cover Your Tracks* (2020) — browser fingerprint uniqueness, residual cross-context linkage | **T4** | D.2 |
| 8 | Verizon UIDH "supercookie" / evercookie reporting (TechTarget; ExpressVPN; FCC 2016 action) — auto-injected account-bound cross-site header; regulator-stopped | **T3** | D.1 |
| 9 | 3p-cookie deprecation reversal (Google, Jul 2024 / Apr 2025; CMA pressure) — CookieYes/DigitalCommerce360/Osano | **T3** | D.3 |

≥8 trusted sources cleared (5× **T5**, 2× **T4**, 2× **T3**); ≥3 from the last ~3 years
(W3C Privacy Principles 2025; EDPB 2023/24; DID v1.1 CR 2026; 3p-cookie 2024/25). Internal
corpus cited throughout via R0 `file:line` (WLO/DESIGN/A3/SCHEMA/SPEC/VALID/FRAMEWORK/
CDSO-TK/QUEUED-PROMPT).

**Negative-claim triangulation (the two absence claims I make).**
- *"identity cannot be a `captured_by` value"* — verified by direct inspection of the
  closed enum (SCHEMA:35) + the FROZEN clause (SPEC §Stability), not asserted; no value
  outside `author|tool|model` is schema-valid.
- *"the registrar is not in the VCITE schema"* — verified by absence: `vcite.schema.json`
  defines only `vcite/id/source/target/relation/captured_at/captured_by/enrichment`
  (SCHEMA:7-41); no registry/identity/feed object exists; the only contact point is the
  open `enrichment.*` (SCHEMA:203). Positive-case probe: the schema *does* admit arbitrary
  enrichment keys (`additionalProperties:true`), confirming the registry attaches there and
  nowhere else.

**LLM-affect note.** Watched for completion bias at the F construction-proof (the temptation
to declare G6 "done" without re-deriving the closed/open asymmetry from the schema lines) —
re-checked SCHEMA:42 (top-level `false`), :142 (`Target` `false`), :203 (`Enrichment`
`true`), :35 (enum) directly before asserting the proof. Watched for scope creep toward
R1's system catalog and R3's feed ranking — held the line: feed appears only as a separate
component + membrane direction, never as a ranking design.

**Status: COMPLETE.** All six tasks (A–F) addressed; source floor cleared; file non-empty.
