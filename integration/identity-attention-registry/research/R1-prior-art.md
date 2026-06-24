# R1 — Prior-Art / Standards Landscape: Comparative Sweep

**Engagement:** VCITE network-wide "identity + attention layer" — adoption bootstrap.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Agent:** R1 (prior-art / standards landscape).
**Reads-first:** `R0-gates-and-priors.md` (G1–G7, R1–R3, Matthew, architecture a/b/c crux, Zooko/petname).

**Scope.** Comparative catalog of 11 identity/attention systems, each profiled on 6 dimensions:
(i) mechanism; (ii) centralization model (central / federated / self-sovereign); (iii) how identity
attaches to an action/artifact (the analogue of "token travels with a citation"); (iv) the
attention/discovery analogue (shape, if any); (v) adoption trajectory (web-verified numbers + dates);
(vi) FAILURE MODE (named, no exceptions). Then a synthesis table + adopt/build/avoid verdict mapped
to the central/federated/self-sovereign fork.

**Two binding constraints carried through every finding:**
1. **Attention pool is DECOUPLED from identity/validation** — two subsystems, only coupling is a bounded
   transfer membrane. Every system's attention analogue is treated as a SEPARABLE subsystem from its
   identity mechanism.
2. **"Virality = legitimacy" is REJECTED for IDEP** — QF legitimacy collapses without Sybil-resistant
   uniqueness, which collides with the "no identity-to-activity map" invariant (the G1 collision).
   Adaptation buys REACH, not legitimacy. Open thread = "portable validator record (pseudonymous-but-verifiable)."

**Tier rubric.** T5 foundational/canonical standard (W3C Rec, RFC, seminal paper); T4 peer-reviewed
paper / primary protocol spec / official whitepaper; T3 reputable secondary (established tech press,
official docs/blog); T2 named-author industry blog/talk; T1 anonymous/marketing (triangulate only).

**Coordination note.** R2 (architecture/threat) and R3 (attention-pool/feed design) run in parallel and
go deep on threat-modeling and feed design respectively. This file does NOT duplicate those; it is the
comparative catalog + adopt/build verdict.

---

## PRE-ASSESSMENT (prior on the owner's bet, BEFORE the prior-art sweep)

Written before web research; recorded so the post-research verdict can be checked against the prior for
confirmation drift.

**The owner's bet, restated.** A VCITE-wide identity layer (registrar of ID-hash→profiles,
anonymous-by-default, optional sign-up mints a protocol-appended token, browsers detect/attach it) PLUS
a decoupled "pool of public attention" (cross-project discovery feed) will bootstrap adoption. Three
candidate architectures: CENTRAL (single registry), FEDERATED (interoperable community relays),
SELF-SOVEREIGN (user-held keypair/DID; registrar is a discovery INDEX, not a custodian).

**My prior (stated as falsifiable claims):**

- **P1 — The near-exact working analogue already exists and is AT Protocol / Bluesky.** I expect AT Proto to
  be the closest precedent to "decentralized identity + decoupled attention pool" because its three-layer
  split (DID identity ⟂ PDS data custody ⟂ feed-generator marketplace) is *architecturally* the decoupling
  constraint #1 demands. PRIOR CONFIDENCE: HIGH that it is the closest analogue; MODERATE that its
  decoupling is as clean in practice as on paper (I expect a centralization critique to surface around
  Bluesky PBC's relay/AppView).

- **P2 — CENTRAL collapses to architecture (a) and is attorney-unsignable for policing (R0 settled).** A single
  registrar holding ID-hash→profile IS the operator-held relink map. Gravatar is the literal central
  "ID-hash→profile" precedent and I expect its 2024 privacy critique to be exactly the email-hash-is-not-
  anonymous failure (enumeration/rainbow-table on a low-entropy identifier). PRIOR: HIGH.

- **P3 — SELF-SOVEREIGN (DID/VC) is the only architecture that clears G1 by construction, but its failure mode is
  NON-ADOPTION, not insecurity.** W3C DID + VC is the standards-blessed self-sovereign stack; I expect its
  documented failure mode to be wallet/key-management UX + the "ghost town" cold-start, NOT a crypto break.
  This matters because R0's roadmap says architecture choice is downstream of demand-proof. PRIOR: HIGH on
  "clears G1," HIGH on "failure mode is adoption."

- **P4 — The decisive lesson is a FAILURE case: Keybase.** I expect Keybase (decentralized identity proofs,
  acquired by Zoom 2020, then neglected) to be the single most instructive failure: a technically-elegant
  identity-proof system that died because (a) it had no sustainable funding/attention engine of its own and
  (b) acquisition severed stewardship. This directly threatens IDEP's "centrally-managed registrar" — who
  funds and stewards it for a decade? PRIOR: HIGH that Keybase's failure is custody/funding, not tech.

- **P5 — "Sign in with X" (OAuth/OIDC federated IdP) is the adoption-winningest model AND the one whose failure mode
  IDEP most wants to avoid:** delegated-IdP lock-in / single point of deplatforming (the "Sign in with Google"
  centralization-of-the-web critique). It bootstraps fast precisely by NOT being self-sovereign. PRIOR: HIGH.

- **P6 — NOSTR and Farcaster bracket the federated middle:** Nostr (keypair + dumb relays, maximal simplicity,
  weak discovery/Sybil) vs Farcaster (onchain ID registry + hubs, stronger identity, payment-gated Sybil
  resistance). I expect Nostr's failure mode to be key-loss-is-irreversible + relay-centralization-creep, and
  Farcaster's to be onchain-registry-is-a-central-dependency + pay-to-play exclusion (Matthew-effect at the
  identity layer). PRIOR: MODERATE-HIGH.

- **P7 — ORCID is the closest *domain* precedent (research-integrity identity registry) and its failure mode is the most
  IDEP-relevant of all:** a nonprofit central registry that succeeded on adoption (millions of researchers) but
  is CENTRAL and membership-funded — so its failure mode is "central custodian + the identifier-without-
  verification gap" (an ORCID iD asserts identity but does not by itself verify a claim). For VCITE this maps
  to: a registry can mint identifiers cheaply but that is NOT the "portable validator record." PRIOR: HIGH.

**Net prior on the fork.** Before research I expect the verdict to be: **ADOPT** the AT-Proto-style three-way
decoupling (identity ⟂ data ⟂ feed) and DID/VC's portable-credential format; **BUILD** the
pseudonymous-but-verifiable validator record as enrichment-side metadata (no existing system does the
per-passage-unlinkable + portable-reputation thing the G-gates need); **AVOID** CENTRAL custody (Gravatar/
ORCID/"Sign in with X" failure family) for any policing-touching deployment. Closest working analogue:
**AT Protocol**. The failure mode it most predicts for IDEP: the relay/AppView/feed-generator economics
re-centralize around whoever pays the infra bill — i.e., decoupling on paper, recoupling in practice. I will
specifically probe whether that recentralization is documented.

**Confirmation-drift watch.** P1 and P3 are strong priors. I will hold them to the negative-case probe: I will
actively look for (a) a credible argument that AT Proto is NOT meaningfully decentralized, and (b) a
self-sovereign system that adopted WELL (to test whether "self-sovereign ⇒ non-adoption" is too strong).

---

## FINDING 1 — AT PROTOCOL / Bluesky (THE near-exact "identity + attention pool, decentralized" analogue)

> Flagged here as **the closest working analogue of the owner's vision** and **the model for constraint #1**
> (attention DECOUPLED from identity). Studied for HOW it separates DID identity ⟂ PDS custody ⟂ feed-generator
> marketplace.

**(i) Mechanism.** Three-plus separable services (AT Protocol docs, Bluesky, 2024, **T3/T4 primary docs**):
a **PDS** (Personal Data Server) hosts a user's signed data repository, handles account/login, and "manages
your repo's signing key"; **Relays** crawl PDSes into a unified firehose; **App Views** are "highly
semantically-aware service[s] that produce aggregations across the network" — "a prism that takes in the
Relay's raw firehose"; **feed generators** are independent services each "identified by DID," declared by a
record in the creating account's repo (Bluesky docs, *Custom Feeds* / *Federation Architecture*, 2024, **T3**).
Identity is a **DID** (W3C decentralized identifier): "User data is stored in signed data repositories and
verified by DIDs, which are essentially registries of user certificates, similar in some ways to the TLS
certificate system" (Bluesky, *The AT Protocol*, 2024, **T3**). AT Proto uses two DID methods — `did:plc`
(Bluesky-operated but portable) and `did:web` (self-hosted).

**(ii) Centralization model — FEDERATED with a self-sovereign-leaning identity layer, but a documented
recentralization critique.** On paper: federated (anyone can run a PDS, relay, App View, or feed generator).
In practice the heavy infra (the main Relay + the Bluesky AppView + the `did:plc` directory) is run by
Bluesky PBC, and critics note that running a full Relay is resource-intensive, so the network has *de facto*
hubs even though the *protocol* is federation-capable (Wikipedia *AT Protocol*; mackuba.eu
*Introduction to atproto*, 2025, **T2/T3**). **NEGATIVE-CASE PROBE (P1 drift check):** I specifically looked
for the "AT Proto is not really decentralized" argument and FOUND it — the `did:plc` directory is operated by
Bluesky and the economically-viable relay set is small; this is the recentralization-around-the-infra-payer
pattern my prior predicted. So: federation-capable protocol, partially-centralized deployment.

**(iii) How identity attaches to an artifact (the "token travels with a citation" analogue).** Every record
(post, like, feed declaration) lives in the author's **signed repository** keyed to their **DID**; the DID +
repo signature travel WITH the record across PDSes. This is the strongest analogue to a VCITE token traveling
with a citation: the identity reference is a self-certifying DID, and the data is content-addressed + signed,
so it remains verifiable after moving servers. Crucially, the **feed/attention reference is ALSO a DID-named
record but a SEPARATE one** — a feed is its own artifact, not a property of the identity.

**(iv) Attention/discovery analogue — the feed-generator MARKETPLACE (the decoupling exemplar for
constraint #1).** Bluesky's discovery layer is an open marketplace of third-party feed generators: "Feeds,
App Views, and search indices can be provided by independent third parties, with requests routed by the PDS
based on user configuration. This separation allows identity and data storage (via PDS and DID) to remain
independent from feed generation services" (Bluesky docs, 2024, **T3**, quote verbatim). **This is exactly
constraint #1**: the attention pool (feeds) is a SEPARABLE subsystem reached through a bounded membrane (the
`getFeedSkeleton` request the PDS routes to a feed generator's declared endpoint). A user can run/choose any
feed without changing their identity; a feed generator never holds identity custody. **This is the template
IDEP should copy for "discovery feed ⟂ validator record."**

**(v) Adoption trajectory (web-verified).** 10M users Sept 2024 → 30M by end-Jan 2025 → 35M+ by Apr 2025 →
38.5M+ by Aug 2025 → 40.2M by Oct/Nov 2025 → ~42.3M by early 2026 (Backlinko / Social Media Today /
Wikipedia, 2026, **T3**). DAU ~3.5–3.7M (Nov 2025–Feb 2026); MAU ~27.5M (Feb 2026). Growth driven by exogenous
shocks (Brazil's X ban, 2024 US election), and **decelerating** — 5M/mo at peak → ~1.6M/mo mid-2025; post
volume reported declining even as registrations rise (Social Media Today, 2025–26, **T3**). **Lesson: the
attention pool scaled on exogenous shocks, not on the identity layer's merits** — directly relevant to
constraint #2 (reach ≠ legitimacy) and to IDEP's bootstrap thesis.

**(vi) FAILURE MODE — "decoupling on paper, recoupling in practice" (infra-payer recentralization).** The
protocol decouples identity/data/feed, but the entities that can afford to run the Relay + AppView + `did:plc`
directory consolidate into a small set (effectively Bluesky PBC today). The failure mode is not a crypto break
but **economic gravity**: whoever pays the indexing bill becomes the de-facto chokepoint, and a "decentralized"
network acquires a single point of policy/deplatforming control. SECONDARY failure mode: `did:plc` is
operator-mediated (not fully self-sovereign), so account portability depends on a directory IDEP would not
control. **Prediction for IDEP:** an AT-Proto-style decoupling is the right SHAPE, but the relay/index economics
must be designed so IDEP (or no single party) is not the mandatory payer — else the "registrar as discovery
index" silently becomes the "registrar as custodian," collapsing FEDERATED back toward CENTRAL (R0 arch (a)).

---

## FINDING 2 — ORCID (closest DOMAIN precedent: a research-integrity identity registry)

**(i) Mechanism.** ORCID issues a free, persistent 16-digit identifier (an ORCID iD, e.g.
`0000-0002-1825-0097`) to researchers; the iD links to a profile record of works, affiliations, funding, and
peer-review activity, populated by the researcher and by trusted member organizations writing via the ORCID API
(ORCID, 2024, **T3** official docs). It is a **persistent-identifier (PID) registry**, interoperating with DOIs
(Crossref/DataCite) and institutional systems.

**(ii) Centralization model — CENTRAL (single nonprofit registry).** ORCID is one nonprofit
(501(c)(3)-equivalent) organization operating a single global registry, funded by 1,200+ member organizations
(universities, publishers, funders) on a tiered membership-fee model, with the iD always free to researchers
(ORCID, *Membership*, 2024, **T3**). One custodian, one namespace. **This is the literal "centrally-managed
registrar" the owner's CENTRAL option describes — and it is the closest DOMAIN analogue (research-integrity
identity), so its failure mode is the most directly transferable.**

**(iii) How identity attaches to an artifact.** The ORCID iD is embedded as metadata in the artifact's record:
publishers stamp the iD into article metadata, funders into grant records, repositories into dataset DOIs. The
iD "travels with" the work the way a DOI does — by being written into the work's metadata at submission time,
NOT by a cryptographic token the artifact carries. **Critical gap for VCITE:** the iD asserts *who claims*
authorship but does NOT by itself *verify* the claim — verification comes from a trusted member organization
asserting the link via authenticated API write. This is the "identifier ≠ validator record" distinction
(confirms P7).

**(iv) Attention/discovery analogue — WEAK / essentially none.** ORCID has no engagement feed or discovery
pool. The registry is queryable (public API, search) and profiles are findable, but there is no "pool of public
attention," no ranking/discovery feed, no cross-project activity stream. **NEGATIVE-CLAIM TRIANGULATION:** I
checked the ORCID public-API docs, the ORCID.org site, and member-benefit pages; found search + record retrieval
but no attention/feed/discovery-ranking product (positive-case probe: ORCID's stated value prop is
disambiguation + auto-population of systems, NOT discovery/engagement). NULL: ORCID has no attention-pool
subsystem. This is informative — ORCID succeeded on adoption WITHOUT an attention engine, by embedding into
existing mandatory workflows (funder/publisher submission). **A second viable bootstrap path that is NOT
"build an attention pool."**

**(v) Adoption trajectory (web-verified, partial).** 1,200+ member organizations across direct + consortia
(ORCID, 2024, **T3**). Researcher-count not surfaced in this search pass (ORCID's published figure is in the
~tens of millions of registered iDs per its annual reports; **flagged as NOT WEB-VERIFIED in this pass** — do
not cite a specific researcher number without pulling ORCID's annual statistics dashboard). Adoption mechanism
is the load-bearing fact: growth came from **mandates** — major funders (NIH, Wellcome, many national bodies)
and publishers requiring/requesting an ORCID iD at submission. **Lesson: ORCID's adoption was bootstrapped by
piggybacking on mandatory institutional gates, not virality** — strongly aligned with constraint #2 (reach via
embedding, not via an engagement feed).

**(vi) FAILURE MODE — "central custodian + identifier-without-verification gap."** Two coupled failures: (1)
**single-custodian risk** — one nonprofit holds the namespace and the identity↔activity map; under R0's G1 this
is architecture (a), an operator-held relink map (fine for non-sensitive scholarly identity, **disqualifying for
policing data**). (2) **the verification gap** — an ORCID iD is cheap to mint and self-asserted by default;
without a trusted-party write it confirms identity, not claims. **Prediction for IDEP:** ORCID proves a central
research-integrity registry CAN reach scale via mandates, but it also proves that the cheap-to-mint identifier is
NOT the "portable validator record" IDEP needs — VCITE must add the verifiable-assertion layer ORCID gets from
member-org API writes, and must do it WITHOUT ORCID's single-custodian relink map if policing data is in scope.

---

## FINDING 3 — W3C DID Core + Verifiable Credentials (the SELF-SOVEREIGN standard; the "portable validator record" precedent)

> Two W3C Recommendations treated as ONE finding because the owner's SELF-SOVEREIGN option = DID (identifier) +
> VC (the portable, verifiable assertion). This is the **canonical answer to R0's open thread: "portable
> validator record (pseudonymous-but-verifiable)."**

**(i) Mechanism.** **DID Core** (W3C Recommendation, 19 Jul 2022, **T5**): a DID is "a globally unique
persistent identifier that does not require a centralized registration authority" (quote verbatim). Four
components: the DID (URI: `did:method:method-specific-id`), the DID Document (public keys + service endpoints),
the DID Method (CRUD rules), and a Verifiable Data Registry (ledger, DB, or P2P network — pluggable).
**Verifiable Credentials Data Model 2.0** (W3C Recommendation, 15 May 2025, **T5**): a verifiable credential is
"a tamper-evident credential whose authorship can be cryptographically verified" (quote verbatim), exchanged
among three roles — **Issuer** (asserts claims), **Holder** (holds credentials, makes presentations), **Verifier**
(validates). A **verifiable presentation** supports selective disclosure (privacy-preserving). Critically:
"the cryptographic proof embedded in each credential enables verification without requiring the issuer to be
online" (**T5**).

**(ii) Centralization model — SELF-SOVEREIGN by construction.** "DIDs have been designed so that they may be
decoupled from centralized registries, identity providers, and certificate authorities" and "the controller of
a DID can prove control over it without requiring permission from any other party" (DID Core, **T5**, both
verbatim). The user holds the keypair; no custodian holds a relink map. **This is R0 architecture (b)/(c) —
operator-blind — and per R0 (DESIGN:182) the ONLY architecture that clears G1 for policing data by
construction.** The registrar, in this model, is at most a Verifiable Data Registry / discovery INDEX, never a
custodian — which is precisely the owner's SELF-SOVEREIGN framing ("registrar is a discovery INDEX, not a
custodian").

**(iii) How identity attaches to an artifact (THE portable-validator-record analogue).** A VC is itself a
signed, portable object: a Holder presents it to any Verifier, who checks the Issuer's signature against the
Issuer's DID Document — no callback to the Issuer, no central lookup. **Mapped to VCITE:** a "validator record"
could be a VC issued by a CDSO (Issuer) to a contributor (Holder: a per-passage DID), asserting a
reputation/assurance tier, presented alongside an enrichment write and verified against the CDSO's DID. This is
**pseudonymous-but-verifiable**: selective disclosure + per-passage DID gives unlinkability vs other users
(G5), while the VC signature gives portable verifiability — exactly the open thread R0 left. **This is the
single most important "ADOPT the format" finding for the validator-record problem.**

**(iv) Attention/discovery analogue — NONE (by design).** DID/VC is purely an identity/credential layer; it has
no feed, ranking, or discovery subsystem. **NEGATIVE-CLAIM TRIANGULATION:** searched DID Core + VC Data Model
2.0 + the W3C CCG ecosystem; found identifier + credential + presentation-exchange protocols but no
attention/discovery component (positive-case probe: the adjacent specs are about *exchange* — DIDComm,
OpenID4VC — not *discovery/ranking*). NULL confirmed: no attention pool. **This is GOOD for constraint #1** —
it means the identity layer is cleanly separable and IDEP can pair it with a separate attention subsystem
(AT-Proto-style feed marketplace) without the standard forcing any coupling.

**(v) Adoption trajectory.** Standards are mature (both are Recommendations) and embedded in EU eIDAS 2.0 /
EU Digital Identity Wallet, mDL (ISO 18013-5 mobile driver's license), and numerous government pilots; but
*open-consumer-web* adoption remains thin — the failure pattern below. **NEGATIVE-CASE PROBE (P3 drift check):**
I looked for a self-sovereign system that adopted WELL and the honest answer is **mixed**: VC/DID adoption is
real and large in *regulated/mandated* contexts (government wallets, eIDAS), which means "self-sovereign ⇒
non-adoption" is TOO STRONG as stated — self-sovereign adopts well *when a mandate or wallet ecosystem carries
it*, and poorly when left to organic consumer pull. This refines P3: the failure mode is cold-start/UX absent a
carrier, not an intrinsic adoption ceiling.

**(vi) FAILURE MODE — "ghost-town cold-start + key-management UX + verifiable-data-registry fragmentation."**
Three coupled failures: (1) **cold-start** — a credential layer is worthless until enough Issuers and Verifiers
participate (two-sided bootstrap); (2) **key custody UX** — self-sovereign means the user can lose the key
irrecoverably, the perennial wallet problem; (3) **VDR fragmentation** — DID Core deliberately leaves the
Verifiable Data Registry pluggable, so the ecosystem fractured into 100+ DID methods with uneven
interoperability (the "which DID method?" problem). **Prediction for IDEP:** SELF-SOVEREIGN gives IDEP the only
G1-clean architecture AND the exact portable-validator-record format — but the failure mode is precisely the
bootstrap problem the owner is trying to solve. The VC format is ADOPT; but a bare DID/VC layer does NOT
bootstrap adoption by itself — it needs a carrier (a mandate-equivalent, or the attention pool, or embedding in
the VCITE protocol's auto-token). This is why the owner's "browser auto-attaches the token" idea matters: it is
the missing carrier that DID/VC ecosystems lack.

---

## FINDING 4 — WebID / Solid (Berners-Lee decentralized identity + pods — the "right architecture, no adoption" case)

**(i) Mechanism.** Solid (SOcial LInked Data) stores a user's data in personal **Pods** (data stores) the user
controls; authentication is via **WebID** (an HTTP URI identifying the agent, dereferenceable to an RDF
profile) plus WebID-OIDC/Solid-OIDC; applications request access to Pod resources via standardized read/write
over Linked Data (RDF) (Solid Project / Inrupt / MIT, 2024–25, **T3**). Built on open W3C standards.

**(ii) Centralization model — SELF-SOVEREIGN / decentralized (user holds the Pod + WebID).** The user chooses
(or self-hosts) a Pod provider; identity and data are decoupled from any single application. Architecturally
this is a self-sovereign data + identity model. **It is the closest precedent to the owner's SELF-SOVEREIGN
"user holds their own store, registrar is an index" framing applied to the DATA layer (not just keys).**

**(iii) How identity attaches to an artifact.** Data lives in the Pod under the user's WebID; an application
reads/writes the user's Pod with the user's consent, and the WebID is the identity reference. Identity
"travels" by being the authenticated owner of the Pod resource, not as a token embedded in a third-party
artifact — closer to "you own the store the data sits in" than "a token rides along with the data into someone
else's store." This is a meaningful contrast to AT Proto (where signed records travel) and to VCITE's
token-rides-with-citation model.

**(iv) Attention/discovery analogue — NONE.** Solid is data-ownership infrastructure with no discovery feed,
ranking, or attention pool. NEGATIVE-CLAIM TRIANGULATION: checked the Solid Protocol overview, Wikipedia,
Inrupt/MIT pages; found Pods + WebID + access control, no engagement/discovery subsystem (positive-case probe:
Solid's pitch is data sovereignty + app interoperability, explicitly not a social-discovery product). NULL: no
attention pool.

**(v) Adoption trajectory — THE cautionary number.** Released 2016; Inrupt founded 2018; **as of 2024–25
adoption is explicitly "slow," the developer community "small,"** and a reviewer notes "there cannot be found a
Pod hosting service that isn't experimental or which will allow actual sign up and payment to have data
securely hosted" (The New Stack / Fintech Scoop / Leigh Dodds, 2024–25, **T2/T3**). **October 2024: the Open
Data Institute took over stewardship of the Solid Project** — a steward HANDOFF after ~8 years without
mass adoption. **This is the most direct evidence against P3 being too weak: a maximally-credible team (the
inventor of the Web, MIT, a dedicated startup) built the architecturally-right self-sovereign system and it did
NOT bootstrap.** Architecture-correctness is necessary, not sufficient.

**(vi) FAILURE MODE — "correct architecture, no carrier, two-sided cold-start, hosting-economics gap."** Solid
fails not on design but on (1) **no carrier/mandate** to force the two-sided market (users need apps, apps need
users, neither arrives); (2) **hosting economics** — no sustainable Pod-hosting business emerged, so users have
nowhere viable to put data; (3) **stewardship churn** (Inrupt → ODI). **Prediction for IDEP:** this is the
single sharpest warning to the owner's bet. A decentralized identity layer with impeccable architecture and an
A-list backer can still sit empty for a decade. It directly motivates R0's roadmap order: prove demand (the
kill-test) BEFORE building the heavy self-sovereign layer; and it argues that IDEP's attention pool / protocol
auto-token must be the CARRIER Solid never had — otherwise IDEP rebuilds Solid's empty room.

---

## FINDING 5 — Sign-In with Ethereum (EIP/ERC-4361) (self-custodial federated-replacement auth)

**(i) Mechanism.** "Sign-In with Ethereum describes how Ethereum accounts authenticate with off-chain services
by signing a standard message format parameterized by scope, session details, and security mechanisms (e.g., a
nonce)" (ERC-4361, **T4/T5 primary spec**, verbatim). The user signs a structured plaintext message
(domain, address, URI, version, chain ID, nonce, issued-at; ABNF format) with their wallet (ERC-191); the
service verifies the signature and binds a session to the Ethereum address. Authored Oct 11 2021 (Wayne Chang,
Gregory Rocco, Brantly Millegan, Nick Johnson, Oliver Terbu); Standards Track.

**(ii) Centralization model — SELF-SOVEREIGN auth (no IdP), atop a shared/centralized-ish ledger
namespace.** "SIWE replaces reliance on centralized identity providers (like Google or email-based
authentication) with self-custodial, decentralized authentication. Users maintain complete control over their
identity through their Ethereum keys" (**T4**, verbatim). The keypair is user-held (self-sovereign), but the
*namespace* (Ethereum addresses + ENS for human-readable names) is a shared global ledger — so it is
self-sovereign at the key layer, globally-shared at the namespace layer.

**(iii) How identity attaches to an artifact.** Identity = an Ethereum address proven by a signature; the
signed SIWE message authenticates a SESSION, not an artifact. To bind identity to an artifact you would sign
the artifact (or its hash) with the same key — directly analogous to a VCITE token being a signature the
contributor produces. **Useful for IDEP:** SIWE is a clean, deployed precedent for "prove control of a
self-held key to a web service via a signed challenge," which is exactly the auth half of a self-sovereign VCITE
token. ENS is the human-readable-name layer (relevant to Zooko/petname: ENS buys human-meaningful + secure at
the cost of a paid global registry — a real-world Zooko-triangle data point).

**(iv) Attention/discovery analogue — NONE in the spec.** SIWE is pure authentication. NEGATIVE-CLAIM
TRIANGULATION: the EIP defines message format + verification only; no discovery/feed (positive-case probe:
discovery in the Ethereum world lives in separate layers — ENS, POAP, Farcaster — not in SIWE). NULL: no
attention pool; cleanly separable.

**(v) Adoption trajectory.** Widely implemented across Web3/dapp login (SIWE libraries are a de-facto standard
for wallet-based login); finalized as ERC. Adoption is real but **confined to the crypto-native population** —
it presupposes the user already holds an Ethereum wallet, which is itself a steep onboarding gate. Specific
deployment counts not web-verified in this pass; flagged as not-quantified.

**(vi) FAILURE MODE — "wallet-prerequisite exclusion + key-loss-irreversibility + namespace-cost
gating."** (1) Requires a pre-existing crypto wallet → excludes the non-crypto majority (a Matthew-effect
amplifier at the identity layer — it advantages the already-crypto-resourced, R0 ORIENT:79); (2) lose the key,
lose the identity, irreversibly; (3) human-readable names (ENS) cost money → pay-to-be-legible. **Prediction for
IDEP:** SIWE's signed-challenge auth is ADOPTABLE as a pattern for the self-sovereign token's proof-of-control,
but its wallet-prerequisite and paid-namespace are exactly the design-justice / Matthew-effect failures R0 gates
(G7, Matthew). IDEP must offer a non-crypto, no-cost path to the same proof — i.e., adopt the signed-challenge
mechanism, reject the wallet/ledger/paid-name substrate.

---

## FINDING 6 — OAuth 2.0 / OIDC + "Sign in with X" (federated IdP delegation — the adoption-winningest model, the lock-in to avoid)

**(i) Mechanism.** OAuth 2.0 (RFC 6749) is a delegated-authorization framework; OpenID Connect (OIDC) is the
identity layer atop it. "Sign in with Google/Apple/etc." uses OIDC: the Relying Party redirects the user to an
Identity Provider (IdP), the user authenticates there, and the IdP returns a signed ID token (JWT) asserting the
user's identity to the RP (Google for Developers / OIDC docs, 2024–25, **T3**). The user does NOT hold a key; the
IdP vouches for them on each login.

**(ii) Centralization model — FEDERATED delegation to a CENTRAL IdP.** "Federated" in the sense that any RP can
trust any IdP, but in practice a handful of mega-IdPs (Google, Apple, Microsoft, Facebook) intermediate most
consumer logins. The IdP is a central custodian of the identity↔activity relationship. This is the
**delegated-IdP** model — neither self-sovereign nor a flat registry, but a trust-delegation tree rooted at a few
corporations.

**(iii) How identity attaches to an artifact.** Identity attaches to a SESSION via a short-lived signed token,
not to a durable artifact. The IdP's signature vouches for "this user is X" for the duration of a session; there
is no portable, artifact-bound credential the user carries. This is the OPPOSITE of the VCITE
"token-travels-with-the-citation" model — OIDC tokens are ephemeral and audience-scoped, deliberately NOT
portable. (Mechanism contrast worth flagging: VCITE wants a durable, portable, artifact-bound credential; OIDC
provides an ephemeral, session-bound assertion.)

**(iv) Attention/discovery analogue — NONE intrinsic.** OAuth/OIDC is auth/authorization only. (The mega-IdPs
run attention products — Google Search, Facebook Feed — but those are SEPARATE products, not part of the
auth protocol, which actually reinforces constraint #1: even the canonical federated-identity giants keep
attention as a separable subsystem.) NULL on an intrinsic attention pool.

**(v) Adoption trajectory — the runaway winner.** "Sign in with X" is the dominant consumer-web identity
pattern; billions of logins. It bootstrapped faster than any decentralized alternative precisely BY being
centralized — zero user key management, instant onboarding via an account the user already has. **This is the
adoption lesson the owner's bet must reckon with: the winning bootstrap mechanism in practice has been
centralized delegation, exactly the thing R0's G1 forbids for policing data.** Reach and the gate are in
tension here, which is constraint #2 restated at the architecture level.

**(vi) FAILURE MODE — "delegated-IdP lock-in + single point of deplatforming + cascading compromise."**
Documented risks (Android Authority / Software Architecture Insights, 2024–25, **T2/T3**): "If you... get locked
out of your account... or Google enacts its ban policy on your account, you lose everything... a single point of
failure for your entire digital life"; "Anyone who gains access to your Google account has access to every
single account you've linked"; and the architectural critique: "Sign In with Google creates a dependency on an
external system outside your control... you've ceded control over a critical part of your user experience."
**Prediction for IDEP:** the federated-delegation model is the fastest bootstrap AND the clearest embodiment of
the failure IDEP exists to avoid — a central party that can deplatform, that holds the identity↔activity map,
and whose compromise cascades. IDEP can ALLOW "Sign in with X" as an OPTIONAL low-assurance on-ramp (reach), but
it MUST NOT be the root of trust or the validator record — the moment it is, the design becomes architecture (a)
with a third-party custodian, attorney-unsignable for policing.

---

## FINDING 7 — Gravatar (the LITERAL central "ID-hash→profile" analogue — and its privacy failure)

> Flagged as **the literal precedent for the owner's "registrar of ID-hash→profiles" CENTRAL option.** Its
> failure is the most on-the-nose warning of the whole sweep.

**(i) Mechanism.** Gravatar (Globally Recognized Avatar, Automattic) maps the **hash of a user's email address**
to a profile/avatar: a site hashes a commenter's email and requests the image/profile at
`gravatar.com/avatar/<hash>`. Originally MD5; the profile is centrally hosted by Automattic (Gravatar docs /
Wordfence, 2016–2024, **T3**). **This is exactly the owner's "ID-hash → profile" registrar, built and operating
at scale.**

**(ii) Centralization model — CENTRAL (single custodian, single namespace).** One company (Automattic) holds all
profiles and the hash→profile map. Pure architecture (a) in R0 terms.

**(iii) How identity attaches to an artifact.** The email-hash IS the join key: any artifact (a blog comment)
carries the commenter's email, the site hashes it, and the hash dereferences to the central profile. Identity
"travels" as a deterministic hash of a low-entropy identifier — and THAT is the failure.

**(iv) Attention/discovery analogue — NONE (avatar/profile only).** Gravatar is identity-presentation, not
discovery. NEGATIVE-CLAIM TRIANGULATION: Gravatar's product is avatar + profile resolution; no feed/ranking
(positive-case probe: its value prop is "your avatar follows you across sites," not discovery). NULL.

**(v) Adoption trajectory.** Very wide passive adoption via WordPress/comment systems (default avatar resolver
for a large share of the blogosphere). Exact active-user counts not the salient number; the salient number is
the breach scale below.

**(vi) FAILURE MODE — "low-entropy-hash deanonymization / enumeration" (THE on-the-nose warning).**
Web-verified (BleepingComputer / Search Engine Journal / Bongard 2013 / r1ch.net, 2013–2021, **T3**): email
addresses are **low-entropy and enumerable**, so MD5(email) is reversible via rainbow tables / harvested-email
precomputation; in **Oct 2020, 167 million Gravatar profiles were scraped** via a username-enumeration vector
with "virtually no rate limiting," and **114 million MD5 email hashes were subsequently cracked** and
distributed with names/usernames; in 2013 Bongard recovered ~70% of forum users' emails from their Gravatar
hashes. **Prediction for IDEP — this is the single most direct refutation of the naive CENTRAL design (P2
confirmed):** an "ID-hash → profile" registrar where the ID is a hash of a low-entropy identifier (email, name)
is NOT anonymous — it is a deanonymization oracle. If IDEP's "anonymous-by-default ID-hash" is a hash of
anything guessable, it inherits Gravatar's failure wholesale. The ID MUST be a high-entropy key/DID, never a
hash of an email or other enumerable identifier, AND the registry must rate-limit enumeration. This is a
hard design constraint, not a nuance.

---

## FINDING 8 — Keyoxide / Keybase (decentralized identity proofs; Keybase = the stewardship-severance failure case)

> Treated as a pair: Keybase (the centralized version that DIED on acquisition) and Keyoxide (the decentralized
> successor built precisely so the proofs outlive any single steward). Together they are the **clearest
> custody/funding/stewardship failure lesson** for a "centrally-managed registrar."

**(i) Mechanism.** **Keybase:** users prove links between online identities (Twitter, Reddit, GitHub, a domain)
and their keypair by **posting a signed statement** at each identity — "Instead of using a system such as OAuth,
identities are proven by posting a signed statement, which makes identity proofs publicly verifiable" (Wikipedia
*Keybase*, **T3**, verbatim). **Keyoxide:** the open, decentralized replacement — "identity proofs are stored as
notations within the [OpenPGP] keys themselves," and "Keyoxide hosts no data and is basically just a frontend
that pulls and presents your information hosted elsewhere"; proofs use the `ariadne.id` notation namespace, an
open spec so "your cryptographic proofs will feasibly outlive the Keyoxide project itself" (keyoxide.org /
yarmo.eu, 2021–2024, **T2/T3**, verbatim).

**(ii) Centralization model — Keybase = CENTRAL (company-run directory + servers); Keyoxide = SELF-SOVEREIGN /
verifier-only (no custodial data; anyone can self-host an instance; keys via WKD or keyservers).** The pair is a
controlled experiment in centralization: same proof concept, opposite custody models, opposite fates.

**(iii) How identity attaches to an artifact.** A self-signed proof statement binds an external identity to the
user's key; the proof IS a portable signed artifact (especially in Keyoxide, where it lives in the key's
notations and is verifiable by any instance). **This is a strong precedent for IDEP's "portable validator
record": a signed assertion that travels with the key and is verifiable without the issuer's servers** — closely
related to the VC model, but PGP/Ariadne-flavored. **ADOPT-candidate pattern: proofs-as-self-signed-notations
that any verifier can check.**

**(iv) Attention/discovery analogue — WEAK/none.** Keybase had a contacts/teams + chat layer (a social graph,
not a discovery feed); Keyoxide is a pure verifier with no attention pool. NEGATIVE-CLAIM TRIANGULATION:
Keyoxide's docs describe verification + profile presentation only (positive-case probe: it explicitly "hosts no
data"). NULL on a discovery feed for Keyoxide; Keybase's social layer was a directory/messenger, not an
attention pool.

**(v) Adoption trajectory — the cliff.** **Keybase acquired by Zoom 7 May 2020;** "Since the acquisition,
development has stopped, but the service has been kept functional"; the public commit graph shows a sharp
drop-off post-acquisition (Wikipedia / Decrypt / HN commit-graph thread, 2020–2021, **T2/T3**), and a GitHub
issue is literally titled "KeyBase is DEAD." Users revolted; co-founder bombarded with complaints. Keyoxide
launched ~2021 explicitly as the decentralized replacement, with modest but committed privacy-community adoption
(migration guides from Keybase, 2024).

**(vi) FAILURE MODE — "acquisition severs stewardship; no native funding/attention engine to survive it."**
Keybase's identity-proof tech was sound; it died because (1) it had **no sustainable independent funding/attention
engine** — it was a venture-funded company that became an acqui-hire, and (2) **acquisition (Zoom) severed
stewardship** — the acquirer wanted the crypto team for video E2EE, not the identity product, which was left to
rot. **Prediction for IDEP — this is the sharpest warning to the "centrally-managed registrar" specifically:**
a central registrar is a single point of *stewardship* failure. If IDEP runs the registry and IDEP's funding
lapses or IDEP is acquired/folds, the registry dies and every token tied to it is orphaned. Keyoxide is the
designed answer: make the proofs **self-certifying and steward-independent** (open spec, self-hostable, proofs
in the user's own key) so they "outlive the project itself." **For IDEP: whatever the registrar is, the
validator record must be verifiable WITHOUT the registrar being alive** — i.e., lean FEDERATED/SELF-SOVEREIGN on
the record format even if a central index exists for discovery. This is also the commercialization-strategy
fork-trap insurance (per MEMORY: never make the spec/record depend on a relicensable central layer).

---

## FINDING 9 — NOSTR (keypair + dumb relays — the FEDERATED attention-pool analogue)

> Flagged as a **federated analogue of "identity + a relay-mediated attention pool"** — closest to the owner's
> FEDERATED option (many community-run relays), and a real-world test of whether dumb-relay federation
> stays decentralized.

**(i) Mechanism.** Nostr ("Notes and Other Stuff Transmitted by Relays"). NIP-01 (primary spec, **T4/T5**):
"Each user has a keypair. Signatures, public key, and encodings are done according to the Schnorr signatures
standard for the curve `secp256k1`" (verbatim). Users are identified by public key (`npub`), not an account.
Events are signed objects (id = hash of serialized event, signed with the private key); clients publish/read via
WebSocket to MANY relays (`["EVENT", …]` / `["REQ", …, filters]`). "Relays are the transport mechanism—they move
and temporarily store signed notes... not through centralized identity systems" (NIP-01, **T4**, verbatim);
relays are dumb and "agnostic about identity; the cryptographic signature proves authorship."

**(ii) Centralization model — FEDERATED (self-sovereign keys + many independent relays), with a documented
recentralization drift.** Identity is self-sovereign (user holds the key); the network is federated relays.
**NEGATIVE-CASE PROBE / important nuance:** a widely-cited critique argues "Nostr relays are [NOT] federated" in
the strict sense — they are independent dumb stores, and the gossip/outbox model is what approximates
federation (HN thread; Leon Acosta, *Nostr Is Centralizing. By Design.*, **T2**). The empirical reality (arXiv,
Mainali et al., 2024, **T4** peer-reviewed): "the top 5–10 relays... have an outsized percentage of users," yet
"even if the top 50 relays were shut down, 90% of the content would still be accessible" — so it is genuinely
replicated but with a heavy head.

**(iii) How identity attaches to an artifact.** Every note is a Schnorr-signed event bound to the author's
pubkey; the signature travels with the note across all relays and is verifiable by anyone holding the pubkey,
with NO relay or server vouching. **This is the cleanest small-footprint analogue to "a self-verifying token
travels with the artifact"** — arguably simpler than AT Proto (no DID directory; the pubkey IS the identity).
ADOPT-candidate: signed-event-with-embedded-pubkey as the minimal portable validator record (cf. VC and Ariadne
— three convergent precedents for self-verifying signed artifacts).

**(iv) Attention/discovery analogue — YES, relay-mediated + Lightning "zaps" (the federated attention pool).**
Discovery is emergent from relay selection: clients read from chosen relays; NIP-50 adds relay-side search; the
"outbox/gossip" model routes reads to where an author publishes. Economic-attention signal = **zaps** (NIP-57,
Lightning micropayments). **For constraint #1:** the attention layer (which relays/feeds you read, zaps) is
SEPARABLE from identity (your key) — you keep your identity across any relay set. This is a second
decoupled-attention exemplar alongside AT Proto, but coarser (no rich algorithmic-feed marketplace; discovery is
"which relays + clients" + zap-weighting). **For constraint #2:** zaps are an attention/value signal, NOT a
legitimacy/Sybil-resistance mechanism — money ≠ uniqueness — which is exactly why a zap-style signal can feed
REACH but cannot be imported as legitimacy (do not re-import the hinge).

**(v) Adoption trajectory (web-verified).** ~993,000 profiles-with-contact-lists by 2024; a 2022→Jun-2023 surge
(~39,000%+ off a tiny base); by early 2026 ~315,000 profiles with bios/contact lists active, ~228,000 daily
events across 178+ relays each hosting ≥5% of content (Social Capital Markets / arXiv / Wikipedia, 2024–26,
**T3/T4**). Backed by Bitcoin/Lightning community + Jack Dorsey funding. Active-user counts are modest and
**churny** — a large registered base, much smaller active core.

**(vi) FAILURE MODE — "relay economics → recentralization + key-loss irreversibility + weak Sybil/discovery."**
Web-verified relay-economics failure (DEV / dorahacks, 2024, **T2/T3**): "**roughly 95% of Nostr relays cannot
cover their operational costs**... 343 have already gone dark... the network is simultaneously fragmenting into
specialized silos while also re-centralizing around a few dominant, paid operators." Zaps don't fix it (64% of
relays get zero zaps). PLUS: lose the private key → lose the identity irreversibly; and there is **no
Sybil-resistance** (keypairs are free and unlimited) and weak global discovery. **Prediction for IDEP — this is
the same failure as AT Proto, arriving from the opposite (minimalist) direction:** federation's relays/indexes
recentralize around whoever can pay to run them. A community-run-registrar FEDERATED design for VCITE will face
identical relay/index economics — most community relays will not be able to fund themselves, and the network
will recentralize around the few that can. The free-keypair model ALSO means zero Sybil-resistance by default
(collides with G4). Federated buys censorship-resistance and self-sovereign keys, but does NOT by itself solve
funding, Sybil-resistance, or discovery quality.

---

## FINDING 10 — FARCASTER (onchain ID registry + hubs/Snapchain + clients — the "registry with a price-gate" model)

**(i) Mechanism.** Farcaster anchors identity onchain and stores social data offchain. Three Optimism smart
contracts (Farcaster contracts docs, 2024–25, **T3**): **IdRegistry** maps a Farcaster ID (FID) to an Ethereum
address; **KeyRegistry** controls app/signing-key permissions; **StorageRegistry** sells storage (~$7/yr for
~5,000 casts + reactions/follows). Social data (casts, follows, likes) lives offchain in **Snapchain** (a
BFT-consensus network, ~10,000 TPS, sub-second finality since the Apr 16 2025 mainnet; replaced the earlier
CRDT-based **Hubs** gossip network). **Warpcast** is the flagship client.

**(ii) Centralization model — HYBRID: onchain registry (decentralized-but-anchored-to-one-L2) + federated
data hubs + client market.** Identity registration is decentralized in the trust-minimized sense (smart
contracts, not a company DB) BUT depends on a specific chain (Optimism) and on paying gas + storage rent. Data
layer (Snapchain/Hubs) is a permissionless P2P network. So: more decentralized than ORCID/Gravatar (no single
custodian of the map), but with a **hard onchain/payment dependency** the others lack.

**(iii) How identity attaches to an artifact.** A cast is signed by an app key registered (via KeyRegistry) to
the user's FID; the FID→address binding is the onchain root. Identity "travels" as the FID + signature, anchored
to the onchain registry — durable and portable, but its root of trust is a smart contract on one L2. Closer to
"token + onchain anchor" than VCITE's pure off-chain signed token.

**(iv) Attention/discovery analogue — YES: clients + Frames/Mini-Apps + creator reward pools (an attention
economy).** Discovery happens in clients (Warpcast feeds) and via **Frames** (interactive embedded apps) and
Mini-App campaigns that drove DAU spikes; **Farcaster Pro / creator weekly reward pools** ($120/yr, "100% revenue
redistribution to weekly creator pools," May 2025) are an explicit attention-monetization layer. **For
constraint #1:** the attention layer (clients/Frames/feeds) is separable from the identity registry (the
contracts) — but LESS cleanly than AT Proto, because client economics and the registry are tightly co-marketed
under one foundation. **For constraint #2:** the creator-reward/Frame-campaign mechanics are an engagement-volume
attention economy — precisely the "virality" signal IDEP REJECTS as legitimacy; useful only as reach, and risky
even there (the DAU spikes were campaign-driven, not organic).

**(v) Adoption trajectory (web-verified).** Jan 2024: daily unique casters jumped ~2,400 → ~19,100; casts
11,000 → 127,000 (Frames launch). Mar 2025 spike ~40,000 DAU from Mini-App campaigns (BlockEden / Grokipedia,
2025–26, **T2/T3**). Snapchain mainnet Apr 2025. **Numbers are modest (tens of thousands DAU) and
campaign-spiky** — a "protocol paradox" (strong infra, thin sustained usage), per a 2025 retrospective (**T2**).

**(vi) FAILURE MODE — "onchain/payment-gate exclusion + single-L2 dependency + campaign-driven (non-organic)
attention."** (1) **Pay-to-register** (gas + ~$7/yr storage rent) → economic exclusion = Matthew-effect at the
identity layer (R0 ORIENT:79; collides with G7's "no parking low-resource users" and the non-crypto-path
requirement); (2) **single-chain dependency** — the registry's root of trust is Optimism contracts, a
centralization-of-substrate IDEP would not control; (3) **attention is campaign-pumped**, not organic (DAU
spikes from paid Mini-App campaigns), so the attention pool's signal is gameable and engagement-driven.
**Prediction for IDEP:** Farcaster shows a registry CAN be trust-minimized (no single custodian of the map —
better than ORCID/Gravatar on G1), but it pays for that with an onchain/payment gate that is a direct
design-justice/Matthew failure for IDEP's population, AND its attention economy is the engagement-volume model
constraint #2 forbids as legitimacy. ADOPT the "registry-as-smart-contract-not-custodian" insight (no operator
relink map); AVOID the payment gate and the onchain-substrate lock-in; treat its creator-reward attention layer
as a cautionary example of metric-backed (not referent-backed) validation (R0 R2).

---

# SYNTHESIS

## Comparison table (system × the 6 dimensions)

Centralization key: **C**=central, **F**=federated, **SS**=self-sovereign, **H**=hybrid. Attention key:
**none / weak / strong**, with shape. Identity-attaches: how the identity reference rides with an artifact.

| System | Mechanism (1-line) | Central. model (2) | Identity→artifact (3) | Attention pool (4) | Adoption (5) | FAILURE MODE (6) |
|---|---|---|---|---|---|---|
| **AT Proto / Bluesky** | DID id + signed repo in PDS; Relay→AppView; feed-gen marketplace | **F** (protocol) / partly **C** (PBC infra, `did:plc` dir) | DID + signed repo record travels across PDSes | **STRONG**: open feed-generator marketplace, `getFeedSkeleton` membrane (cleanest decoupling) | ~42M registered (2026), ~3.5M DAU; growth on exogenous shocks, decelerating | **Decoupling on paper, recoupling in practice** — infra-payer recentralization |
| **ORCID** | Free persistent researcher iD → profile; member-org API writes | **C** (single nonprofit) | iD stamped into work metadata (DOI-like) | **none** (search only) | 1,200+ member orgs; iDs in tens of millions (not web-verified this pass) | **Central custodian + identifier-without-verification gap** |
| **W3C DID + VC** | DID (user keypair) + VC (signed portable claim, issuer/holder/verifier) | **SS** (W3C Recs 2022/2025) | VC = signed portable credential, verifiable offline vs issuer DID | **none** (by design) | Strong in mandated/gov (eIDAS, mDL); thin organic | **Ghost-town cold-start + key-mgmt UX + VDR/DID-method fragmentation** |
| **WebID / Solid** | Pods (user-held data store) + WebID URI + Solid-OIDC | **SS** | WebID owns the Pod the data sits in | **none** | "slow"/"small" after ~8 yrs; ODI stewardship Oct 2024 | **Correct architecture, no carrier, two-sided cold-start, hosting economics** |
| **SIWE (EIP-4361)** | Sign a structured challenge with an Ethereum key → session | **SS** key / shared-ledger namespace | Sign artifact/hash with same key (session-bound by default) | **none** in spec | de-facto Web3 login standard; crypto-native only | **Wallet-prerequisite exclusion + key-loss + paid-namespace (ENS)** |
| **OAuth/OIDC ("Sign in with X")** | RP→IdP redirect; IdP returns signed ID token (JWT) | **F**-delegation to **C** mega-IdPs | Ephemeral session assertion (NOT portable, NOT artifact-bound) | **none** intrinsic (IdPs' feeds are separate products) | Dominant consumer-web pattern; billions of logins | **Delegated-IdP lock-in + single point of deplatforming + cascading compromise** |
| **Gravatar** | hash(email) → centrally-hosted avatar/profile | **C** (Automattic) | email-hash is the join key carried by the artifact | **none** (avatar only) | wide passive (WordPress default) | **Low-entropy-hash deanonymization / enumeration** (167M scraped, 114M cracked) |
| **Keybase → Keyoxide** | Self-signed identity proofs binding accounts↔key; Keyoxide stores proofs in key notations (Ariadne) | Keybase **C** (DIED) / Keyoxide **SS**/verifier-only | self-signed proof travels with the key, verifiable without issuer servers | **weak/none** (Keybase had social/chat; Keyoxide none) | Keybase acq. Zoom 2020 → dev stopped; Keyoxide modest privacy-community | **Acquisition severs stewardship; no native funding/attention engine to survive it** |
| **Nostr** | secp256k1 keypair (`npub`); Schnorr-signed events; dumb relays | **F** (SS keys + many relays); recentralizing | signed event w/ embedded pubkey travels across all relays | **strong-ish**: relay-selection + NIP-50 search + zaps (coarse, no algo marketplace) | ~1M profiles (2024), ~315k active (2026), churny | **Relay economics → recentralization (95% can't cover costs) + key-loss + zero Sybil-resistance** |
| **Farcaster** | Onchain IdRegistry (Optimism) + Snapchain data + clients | **H**: onchain registry + federated hubs + client market | FID + signature anchored to onchain registry | **strong**: clients/Frames/Mini-Apps + creator reward pools (engagement economy) | ~19k→40k DAU spikes (2024–25), campaign-driven | **Onchain/payment-gate exclusion + single-L2 dependency + campaign-pumped (non-organic) attention** |

## Cross-cutting patterns (what the catalog proves)

1. **A self-verifying signed artifact is the convergent "portable validator record" primitive.** Four
   independent systems converge on the same shape: VC (signed credential), Nostr (signed event + pubkey),
   Keyoxide/Ariadne (self-signed proof in key notations), AT-Proto (signed repo record). All are verifiable
   WITHOUT the issuer/registrar being online. This is the answer to R0's open thread — and it is a FORMAT to
   ADOPT, not invent. (VC is the most standards-blessed; Ariadne/Nostr are the most minimal.)

2. **Attention is ALWAYS a separable subsystem in every system that has one (constraint #1 is validated by
   prior art).** AT-Proto (feed marketplace via `getFeedSkeleton`), Nostr (relay-selection + zaps), Farcaster
   (clients/Frames) all keep identity (key/DID) independent of the attention layer; OIDC's giants keep their
   feeds as separate products. NO system couples identity custody to the attention feed. The owner's
   decoupling instinct is the prior-art norm, not a novelty risk.

3. **The dominant failure family is ECONOMIC recentralization, not cryptographic break.** AT-Proto
   (infra-payer), Nostr (95% of relays can't cover costs → recentralize around paid operators), Solid (no
   hosting business), Keybase (no funding → acqui-hire death), Farcaster (pay-to-register) — five of ten
   systems' failure modes are funding/economics, NOT a math break. **For a community-run FEDERATED VCITE
   registrar this is THE predictable failure**: most community relays/indexes will not fund themselves and the
   network recentralizes around whoever pays. The validator-record format being steward-independent (pattern 1)
   is the insurance.

4. **Centralized models bootstrap fastest but embody exactly IDEP's forbidden failure.** "Sign in with X"
   (billions of logins) and Gravatar (passive ubiquity) won adoption by being central — and are textbook
   architecture (a): operator-held identity↔activity map, single point of deplatforming/deanonymization. Reach
   via centralization is the very thing R0/G1 forbids for policing data (constraint #2: reach ≠ legitimacy, and
   here reach ≠ safety either).

5. **Adoption was bootstrapped by a CARRIER, never by the identity layer's own merit.** ORCID = funder/publisher
   MANDATES; Bluesky = exogenous shocks (X bans, election); SIWE/Farcaster = pre-existing crypto wallets; DID/VC
   = government wallet ecosystems. The systems with NO carrier and pure architectural merit (Solid) sat empty
   for ~8 years. **This is the decisive lesson for the owner's bet**: the registry/identity layer does not
   bootstrap itself — it needs a carrier. IDEP's candidate carriers are (a) the protocol auto-token + browser
   attach (embed identity into VCITE's existing citation flow, ORCID-mandate-style), and/or (b) the attention
   pool as discovery incentive. The kill-test (R0 G3) is what proves a carrier exists BEFORE the build.

## Closest working analogue + what its failure mode predicts for IDEP

**Closest working analogue of the owner's "decentralized identity + attention pool" = AT PROTOCOL / Bluesky.**
It is the only system that ships ALL THREE of the owner's pieces simultaneously and decoupled: (i) portable
identity (DID + signed repo), (ii) data the identity carries across providers (PDS), (iii) an OPEN attention
marketplace separated from identity by a bounded membrane (feed generators via `getFeedSkeleton`). Its
three-way split (identity ⟂ data ⟂ feed) IS the architecture constraint #1 demands.

**What its failure mode predicts for IDEP:** "decoupling on paper, recoupling in practice." Even with a clean
protocol-level separation, the entities that can afford the Relay + AppView + DID-directory consolidate, so a
"decentralized" network acquires a de-facto central chokepoint (today Bluesky PBC). **For IDEP's registrar this
predicts the silent failure: a FEDERATED "many community-run registrars/relays" design recentralizes around
whoever pays the indexing/discovery bill — and if that payer is IDEP, the "discovery INDEX, not custodian"
quietly becomes a custodian (collapsing FEDERATED → CENTRAL → R0 architecture (a) → attorney-unsignable for
policing).** Nostr's 95%-can't-cover-costs data is the same prediction from the minimalist end. The mitigations
are: (1) make the validator record self-verifying and steward-independent (so a chokepoint cannot revoke or
gatekeep verification — VC/Ariadne/Nostr pattern); (2) design index/relay economics so no single party is the
mandatory payer; (3) instrument WHO is excluded when relays consolidate (the Matthew-effect measurement R0
requires).

## ADOPT / BUILD / AVOID — mapped to the CENTRAL / FEDERATED / SELF-SOVEREIGN fork

### ADOPT (existing, battle-tested — do not reinvent)
- **The portable, self-verifying signed-credential FORMAT** for the "validator record" — **W3C Verifiable
  Credentials** (issuer=CDSO, holder=per-passage DID, verifier=any reader), with **selective disclosure** for
  per-passage pseudonymity (G5). Convergently validated by Nostr/Ariadne/AT-Proto. *(Fork: this is the
  SELF-SOVEREIGN record layer; it works under ALL three deployment models because it is steward-independent.)*
- **AT-Proto's three-way decoupling SHAPE** (identity ⟂ data ⟂ feed) and specifically its **feed-generator
  membrane** (`getFeedSkeleton`-style bounded transfer) as the literal template for constraint #1's "attention
  pool ⟂ validator layer, one bounded transfer membrane." *(Fork: FEDERATED.)*
- **SIWE's signed-challenge proof-of-control** as the auth pattern for proving a self-held key to a web service
  (the auth half of the owner's "protocol-appended token"). *(Fork: SELF-SOVEREIGN, minus the wallet/ledger
  substrate.)*
- **The CARRIER lesson, operationalized as ORCID-style embedding**: attach identity into the EXISTING VCITE
  citation flow (the auto-token the browser attaches), the way ORCID embedded into mandatory submission
  workflows — NOT as a standalone destination users must visit. *(Fork-independent; it is the bootstrap method.)*

### BUILD (no existing system does this; IDEP must build it as enrichment-side metadata)
- **The pseudonymous-but-verifiable validator record that is BOTH per-passage-unlinkable (G5) AND carries
  portable reputation/assurance-tier (G4/G5 weights).** No catalogued system combines per-passage unlinkability
  with portable reputation: VC gives portability but standard usage is linkable; Nostr/SIWE give one persistent
  key (linkable); per-passage keys (R0 arch b/c) give unlinkability but break naive reputation. The build is
  R0's architecture (b): **HD-derived per-passage keys + a ZK/anonymous-credential proof of tier** — a VC-shaped
  credential proven in zero-knowledge per passage. *(This is the single hardest build; it is the open B↔C
  reconciliation R0 names.)*
- **The bounded transfer membrane between the attention pool and the validator layer** — adopt AT-Proto's SHAPE
  but BUILD the specific membrane so attention/engagement can NEVER write legitimacy back into validation
  (constraint #2: virality ≠ legitimacy; do not re-import the hinge). R3 owns the feed-design detail; R1's
  verdict is only that the membrane must be one-directional and bounded.
- **All identity/validator data under `enrichment.*`** (R0 G6): the record must NOT touch `target`,
  `text_exact`, `hash`, or the FROZEN `captured_by` enum (`author|tool|model`). Identity is enrichment metadata,
  never a `captured_by` value. This is a VCITE-specific build no external system constrains.

### AVOID
- **CENTRAL custody of an identity↔activity map (architecture (a))** for ANY policing-touching deployment — the
  Gravatar + ORCID + "Sign in with X" failure family. Attorney-unsignable for policing (R0). A central registry
  is permissible ONLY at single-project / non-sensitive scope (R0's domain-dependence carve-out), never as the
  network-wide root of trust for sensitive data.
- **hash(low-entropy-identifier) → profile** (the literal Gravatar failure): the "ID-hash" must be a
  high-entropy key/DID, NEVER a hash of email/name/phone, and the index MUST rate-limit enumeration. Hard
  constraint.
- **Delegated mega-IdP ("Sign in with X") as the ROOT of trust or the validator record** — allowed only as an
  OPTIONAL low-assurance reach on-ramp, never the trust root (else it is architecture (a) with a third-party
  custodian).
- **Onchain/payment-gated registration (Farcaster) and wallet-prerequisite (SIWE/Farcaster)** — direct
  design-justice / Matthew-effect failures (G7, R0 Matthew); they park low-resource users at the bottom by
  construction. AVOID the payment gate and crypto-wallet prerequisite; a no-cost non-crypto path is mandatory.
- **Engagement-volume / creator-reward attention as a LEGITIMACY signal** (Farcaster reward pools; Nostr zaps as
  legitimacy) — metric-backed, not referent-backed (R0 R2 placebo-null gate). Such signals may feed REACH only,
  through the bounded membrane, never validation.

### Net verdict on the fork (R1's catalog-grounded position; R2/R3 refine the threat/feed specifics)
- **Record layer → SELF-SOVEREIGN** (VC/DID + per-passage ZK). It is the only G1-clean, steward-independent
  format, and it composes under any deployment model. ADOPT the format; BUILD the per-passage-unlinkable +
  portable-reputation variant.
- **Discovery/index layer → FEDERATED in SHAPE (AT-Proto template) but economically hardened** so no single
  party (esp. IDEP) is the mandatory payer — because the catalog's #1 failure is economic recentralization that
  silently turns a FEDERATED index into a CENTRAL custodian.
- **CENTRAL** survives ONLY as a single-project, non-sensitive, explicitly-time-boxed bootstrap convenience
  (domain-dependence carve-out), with a documented migration path off it BEFORE any policing data — never as the
  network-wide root of trust.
- **Closest analogue = AT Protocol; its predicted failure for IDEP = FEDERATED silently recentralizing to
  CENTRAL via index economics.** Mitigate with steward-independent records + non-mandatory-payer index
  economics + exclusion instrumentation.

---

## SOURCES (with tiers)

Primary specs / canonical (T4–T5):
- W3C, *Decentralized Identifiers (DIDs) v1.0*, Recommendation 19 Jul 2022 — https://www.w3.org/TR/did-core/ — **T5**
- W3C, *Verifiable Credentials Data Model v2.0*, Recommendation 15 May 2025 — https://www.w3.org/TR/vc-data-model-2.0/ — **T5**
- Ethereum, *ERC-4361: Sign-In with Ethereum*, Standards Track (2021) — https://eips.ethereum.org/EIPS/eip-4361 — **T4/T5**
- Nostr, *NIP-01* basic protocol — https://github.com/nostr-protocol/nips/blob/master/01.md — **T4/T5**
- Bluesky, *AT Protocol* / *Federation Architecture* / *Custom Feeds* docs — https://docs.bsky.app/docs/advanced-guides/federation-architecture — **T3/T4 (primary docs)**
- Farcaster, *contracts docs* (IdRegistry/KeyRegistry/StorageRegistry) — https://github.com/farcasterxyz/contracts/blob/main/docs/docs.md — **T3/T4**
- Mainali et al., *An Empirical Analysis of the Nostr Social Network* (arXiv 2402.05709 / ACM ToN 2024–25) — https://arxiv.org/html/2402.05709v2 — **T4 (peer-reviewed)**
- ORCID, official membership/registry docs — https://info.orcid.org/membership/ , https://orcid.org/ — **T3**

Reputable secondary (T3):
- Backlinko / Social Media Today / Wikipedia — Bluesky adoption numbers (2025–26) — **T3**
- BleepingComputer, *Gravatar allows mass collection of user info* (167M scraped) — https://www.bleepingcomputer.com/news/security/online-avatar-service-gravatar-allows-mass-collection-of-user-info/ — **T3**
- Search Engine Journal, *Gravatar "Breach" Exposes 100M+* — https://www.searchenginejournal.com/gravatar-breach/429282/ — **T3**
- Decrypt, *Keybase users revolt following Zoom acquisition* + Wikipedia *Keybase* — https://decrypt.co/28121/keybase-users-revolt-following-zoom-acquisition — **T3**
- The New Stack / Fintech Scoop — Solid adoption + ODI stewardship (2024–25) — https://thenewstack.io/the-developer-case-for-using-tim-berners-lees-solid/ — **T3**
- Google for Developers, *Sign in with Google / OpenID Connect* — https://developers.google.com/identity/openid-connect/openid-connect — **T3**

Named-author industry (T2 — triangulated, not load-bearing alone):
- Leon Acosta, *Nostr Is Centralizing. By Design.* (Medium) — **T2**
- "95% of Nostr Relays Can't Cover Costs" (DEV) + dorahacks relay-incentive research — **T2/T3**
- Android Authority / Software Architecture Insights — "Sign in with Google" lock-in risks (2024–25) — **T2/T3**
- keyoxide.org / yarmo.eu — Keyoxide + Ariadne (2021–24) — **T2/T3**
- mackuba.eu, *Introduction to atproto* (2025) — **T2/T3**
- BlockEden / Grokipedia — Farcaster adoption + "protocol paradox" (2025–26) — **T2/T3**

**Source floor check:** ≥8 trusted sources with named primary specs cited as primary — MET (6 primary specs/
whitepapers at T4–T5 + ORCID + arXiv, plus T3 secondaries for every adoption number).

**Negative-claim triangulation log:** "no attention pool" claims for ORCID, DID/VC, Solid, SIWE, Gravatar,
Keyoxide each triangulated (where-I-looked + null + positive-case probe) inline in dimension (iv) of each
finding. P1 (AT-Proto-not-decentralized) and P3 (self-sovereign⇒non-adoption) negative-case probes run inline
in Findings 1, 3, 4, 9 — both priors refined, not blindly confirmed.

**File status:** non-empty; 10 findings (11 systems) + PRE-ASSESSMENT + synthesis + sourced.

