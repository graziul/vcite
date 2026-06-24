# R5 — Legal / Funding / Sustainability Analysis

**Agent:** R5 (Legal / Funding / Sustainability) for the VCITE-network-wide identity+attention layer.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**IDEP:** real 501(c)(3), EIN 39-4158620.
**Date:** 2026-06-02.
**Scope:** legal-exposure, funding-line, and sustainability analysis for three identity architectures
(CENTRAL / FEDERATED / SELF-SOVEREIGN), with the attention feed analyzed as a SEPARATE subsystem from the
identity registry. **This is a LEGAL/FUNDING analysis, NOT legal advice.** Where a controller/immunity
determination is genuinely fact-specific, that is flagged.

**Two binding constraints (from the prompt):**
1. The **attention feed is a SEPARATE subsystem** from the identity registry — their legal exposure is
   analyzed separately (a profile registry and an activity feed trigger different regimes).
2. **"virality = legitimacy" is REJECTED** — engagement is not assumed to fund the thing. (Reinforced by
   R0's R2 placebo-null gate: "success is coordination-change, never engagement volume" — ORIENT:83.)

**Tier key (ResearchOr standard).**
T5 = statute / canonical primary text; T4 = official regulator guidance / audited financials / peer-reviewed;
T3 = reputable legal or press secondary; T2 = named blog; T1 = anonymous (triangulate-only).

---

## PRE-ASSESSMENT

**What I know going in (priors, to be verified, not trusted):**
- A CENTRAL ID-hash→profile registry is a textbook GDPR **data controller** with the full Art. 17 erasure duty
  and Art. 20 portability duty. This is the highest-exposure profile-registry posture.
- A SELF-SOVEREIGN model (user holds keypair/DID; registrar = discovery index only) plausibly minimizes
  controller scope — but "discovery index" is not automatically outside controllership; an index of
  pointers to persons can itself be personal data. Must verify against EDPB controller guidance, not assume.
- The **23andMe Chapter 11 / bankruptcy-asset-sale** episode (filed March 2025) is the concrete instantiation
  of R0's G1 "bankruptcy" branch — a genetic-data controller's database treated as a saleable asset, with a
  large multistate-AG objection. Numbers (state count, sale price, buyer) MUST be web-verified, not recalled.
- The attention feed is a **hosting / recommender** service → EU DSA (recommender-system transparency,
  notice-and-action, VLOP thresholds at 45M EU monthly users) + US Section 230 immunity (with the
  Moody v. NetChoice / algorithmic-curation wrinkle). Scale determines which DSA tier bites.
- **G2 is the hard gate.** Someone must pay for (i) running the service and (ii) moderating the attention
  feed. A volunteer-moderated cross-project feed hits the SAME Property-2 wall as the write layer
  (FRAMEWORK:152 "a domain may not ship if its minimum socioemotional/safety floor requires unfunded human
  labor"). I will NOT assume goodwill funds moderation.
- Funding-model comparators: ORCID (member-fee), Crossref, DOI/IDF, Internet Archive, Let's Encrypt/ISRG,
  Signal Foundation, Mastodon gGmbH. ORCID/23andMe/DSA numbers will be web-verified.

**Anti-sycophancy commitment.** I will name the funding line honestly. If an architecture has no obvious
funder, I will say so rather than invent one. A "plausible funding LINE" for the recommended path is a
HYPOTHESIS, flagged as such — not a secured commitment.

**Method.** Negative/absence claims triangulated. Primary text (GDPR/DSA/§230) preferred for the regime
analysis; audited financials / annual reports preferred for the funding comparators; established press for
the 23andMe facts. Each finding tagged with tier.

**Non-duplication.** R1/R2/R3 run in parallel (R0 names them as the CDSO-ladder gates). I do NOT re-derive
the gates; I consume R0 as the gate source of truth and add the legal/funding/sustainability layer only.

---

## Findings

---

### A. GDPR / data-controller exposure for a PROFILE REGISTRY

**A.1 — Who is the controller? (the determinative question per architecture).**
The GDPR controller is "the entity deciding ... the purposes and means ('the why and how') of the
processing" (EDPB, *Guidelines 07/2020 on the concepts of controller and processor*, adopted 2021) **[T4]**.
There is "in principle ... no limitation as to the type of entity that may assume the role of a controller"
(EDPB Guidelines 07/2020) **[T4]**. Controllership is a *functional* determination based on factual
influence over purposes/means — NOT on what a contract calls you, and NOT escaped by labelling yourself a
mere "index." Mapped onto the three architectures:

| Architecture | Controller? | Why |
|---|---|---|
| **CENTRAL** (single registry of ID-hash→profile) | **Yes — sole controller, full duty.** | IDEP/operator decides why profiles exist and how they are stored/linked. Holds the ID-hash→profile map. Textbook Art. 4(7) controller. Highest exposure. |
| **FEDERATED** (community-run registrars/relays) | **Likely JOINT controllers** among registrars + the protocol steward, OR a chain of separate controllers. | EDPB: joint control arises from "converging decisions" on purposes/means (Guidelines 07/2020) **[T4]**. A shared protocol + shared profile schema across registrars is a converging-decision pattern. **The trap:** "data subjects may exercise their rights ... against EACH of the joint controllers" (EDPB) **[T4]** — so a federation does NOT reduce per-node duty; each node can be hit with the FULL erasure request. |
| **SELF-SOVEREIGN** (user holds keypair/DID; registrar = discovery index of pointers) | **Minimized — but NOT zero.** The user is effectively the data "source"; the registrar's controller scope shrinks to whatever PERSONAL DATA the discovery index itself contains. | If the index holds only opaque hashes/DIDs with no profile payload, the controller's erasure surface is tiny. BUT an index of pointers that, combined, identify a person is still personal data → the registrar remains a controller *of the index*. The minimization is real but partial; do not over-claim "we hold nothing." |

**A.2 — Right to erasure (Art. 17).** Art. 17 is "both an independent right for data subjects and an
independent obligation for the controller" — the subject "has the right to obtain" erasure and the
controller "has the obligation to erase" when an Art. 17(1) ground applies (EDPB, *one-stop-shop case digest
on the right to object and right to erasure*, 2023) **[T4]**.
- **CENTRAL:** must be able to delete the profile AND break the ID-hash↔profile link on request. This is
  ALSO the G1 exposure: the same map that satisfies an erasure request is the map reachable by subpoena /
  breach / bankruptcy (R0 G1; WLO:36). Erasure-capability and relink-map-existence are the SAME object.
- **FEDERATED:** erasure must propagate across registrars/relays. Relays that have already cached/replicated
  a profile are a known erasure-propagation failure (cf. the Nostr/ActivityPub deletion problem — a delete
  event is a *request* to relays, not a guarantee). High practical-compliance risk.
- **SELF-SOVEREIGN:** strongest erasure story — the user can destroy their own keys/profile; the registrar
  erases only its index entry. Closest to "erasure by design." This is the architecture GDPR rewards.

**A.3 — Portability (Art. 20).** Art. 20 applies to data the subject "provided to" a controller, processed
by consent or contract, by automated means. **SELF-SOVEREIGN is portability-native** — the user already
holds the keypair/DID and can move it; a DID is itself a portable identifier. CENTRAL must build an
export endpoint; FEDERATED must build cross-registrar export AND agree a common format (a standards problem,
not just an engineering one). Portability pressure pushes the SAME direction as erasure: toward
user-held, operator-blind.

**A.4 — The 23andMe Chapter 11 / bankruptcy-asset precedent (grounds R0's G1 "bankruptcy" branch). [T3/T4]**
23andMe filed Chapter 11 in **March 2025**. NY AG Letitia James + **a coalition of 28 attorneys general**
(NY + 27 others) sued, arguing the company "cannot auction **15 million** customers' highly sensitive
personal genetic information without their consent or knowledge" (NY OAG press release, 2025) **[T4]**.
The Eastern District of Missouri bankruptcy court **approved the sale** to **TTAM Research Institute** (a
nonprofit founded by former CEO **Anne Wojcicki**), which outbid **Regeneron**; sale closing filed
**July 14, 2025** (Foley Hoag LLP alert, July 2025; Courthouse News, 2025) **[T3]**.
- **The chilling holding for G1:** the court accepted an **"equity toggle" / Newco** structure — data placed
  in a wholly-owned subsidiary, then *equity* in that subsidiary sold — and held this did **NOT** constitute
  a "transfer" triggering state-genetic-privacy opt-in consent requirements (Foley Hoag, 2025) **[T3]**. The
  court noted privacy concerns "could be addressed to Congress and state legislatures" — i.e. existing law
  did **not** stop the database from changing hands.
- **Why this is the load-bearing G1 fact:** a database of identifiable persons, accumulated under one
  privacy policy, was MOVED to new owners over the objection of 28 state AGs, via a structure courts found
  *did not even count as a transfer requiring fresh consent*. **A CENTRAL registry's ID-hash→profile map is
  exactly this kind of asset.** Board consent / a "we won't sell" policy is not a defense — R0 G1 says
  precisely this ("Board consent is *not* sufficient ... subpoena/bankruptcy bypass — 23andMe", WLO:36, :59).
  **SELF-SOVEREIGN has no equivalent saleable asset** — there is no central profile map to put in a Newco.
  This is the single strongest legal argument for the operator-blind architecture.

**A.5 — Disclaimer.** Controller/joint-controller status is fact-specific and ultimately a matter for a
data-protection lawyer on the concrete design (EDPB Guidelines 07/2020 is guidance, not a ruling on THIS
system). This is analysis, not legal advice.

---

### B. DSA / Section 230 exposure for the ACTIVITY FEED (separate subsystem)

**Binding-constraint reminder:** the attention feed is analyzed SEPARATELY from the profile registry. A
discovery/activity feed is a *hosting + recommender* service; the registry is a *controller of personal
data*. Different regimes, different triggers.

**B.1 — EU DSA. [T4/T5]** A cross-project discovery feed that *orders/suggests* content is a "recommender
system" under the DSA.
- **Art. 27 (all platforms with recommenders):** providers "shall set out in their terms and conditions, in
  plain and intelligible language, the main parameters used in their recommender systems, as well as any
  options ... to modify or influence those main parameters," including "the criteria which are most
  significant" (DSA Art. 27, Reg. (EU) 2022/2065) **[T5]**. This obligation applies **regardless of size** —
  even a small IDEP feed owes recommender-parameter transparency + notice-and-action for illegal content.
- **VLOP threshold:** the heavy tier (systemic-risk assessment, audits, Art. 38 non-profiling option) bites
  only at **≥45 million average monthly EU users** — "very large online platforms ... with at least 45
  million average EU users per month" (Mozilla Foundation explainer of the DSA, 2023; DSA text) **[T3/T5]**.
- **Art. 38 (VLOP-only):** must offer "at least one [recommender] option ... not based on profiling"
  (DSA Art. 38) **[T5]**.
- **Scale verdict:** an IDEP-scale research feed is essentially **certain to be below the 45M VLOP line** —
  so the audit/systemic-risk machinery does **not** trigger. What DOES trigger at any scale: Art. 27
  recommender transparency, the notice-and-action / illegal-content takedown duty, and a point of contact.
  These are modest but **non-zero** obligations that require *someone to action notices* → feeds into G2.

**B.2 — US Section 230. [T5/T3]** §230(c)(1) immunizes an "interactive computer service" from being
"treated as the publisher or speaker" of third-party content. A discovery feed of others' VCITE activity is
prototypically third-party content → broad immunity for hosting/recommending it.
- **The limit / moderation paradox:** §230's value is well-settled, but **algorithmic curation is contested
  post-*Moody v. NetChoice*, 603 U.S. 707 (2024)** **[T5]**. The Third Circuit (*Anderson v. TikTok*) reasons
  that a platform's *own* algorithmic "editorial judgment" can be the platform's "own expressive product" —
  i.e. **not** shielded by §230 (TeachPrivacy; Lexology, 2024) **[T3]**; while the NY Appellate Division
  (*Patterson v. Meta*) held recommendation algorithms ARE §230-immunized publishing activity (Lexology,
  2024) **[T3]**. Courts are SPLIT. **Implication:** the more the feed *actively curates/ranks* (vs. a neutral
  reverse-chron stream), the more it risks being characterized as the platform's own speech and losing §230
  cover. A plain, transparent, user-controllable feed is the lower-exposure design — which *also* satisfies
  DSA Art. 27 and R0's R2 ("referent-backed, not metric-backed; success is coordination-change, never
  engagement volume", ORIENT:83). The legal and the values-gate point the same way: do NOT build an
  engagement-optimizing ranker.

**B.3 — Disclaimer.** §230 doctrine is in active flux (Moody remand + circuit split); this is the legal
landscape as of 2026-06, not a prediction of how a future suit resolves. Analysis, not legal advice.

---

### C. KYC-like exposure if "identifying information" is STRONG

**C.1 — The compliance surface that STRONG identity opens.** If sign-up collects *real-identity*
information (government ID, verified legal name, etc.), the system acquires the obligations of an
identity-holder even though it is not a bank:
- **Identity-verification / retention duties:** storing strong identifiers creates a high-value
  re-identification target and pulls in sectoral retention rules; under GDPR this is likely "data revealing"
  category data depending on what is collected, raising the Art. 9 / DPIA bar.
- **Law-enforcement-request handling:** a registry that *can* map a pseudonym to a real identity WILL receive
  subpoenas/production requests for that mapping. This is the 23andMe/G1 exposure imported into the identity
  layer — the existence of the strong-identity map is itself the liability (R0 G1, WLO:36).
- **Breach magnitude:** a breach of strong identifiers is categorically worse (identity theft, deanonymization
  of contributors to *policing* content — the GTFO-ICE threat model, R0 G1 / FRAMEWORK:41).

**C.2 — Argue the privacy-minimizing version OUT of this exposure.** The prompt asks me to argue the
**pseudonymous-but-verifiable** ("no strong identifying info") design out of the KYC surface — and it is the
correct call:
- A token minted from "identifying information of *some* kind" need NOT be a *strong legal* identifier. A
  **pseudonymous-but-verifiable** credential (e.g. proof-of-personhood / a one-per-person attestation, or an
  anonymous credential / ZK proof per R0's architecture (b) and the petname model) gives Sybil-resistance
  WITHOUT storing a deanonymizing map. The registrar verifies a *property* (is-a-distinct-human, holds-a-tier)
  without learning *which* human.
- **This collapses the KYC surface:** if the operator never holds a pseudonym↔legal-identity map, there is
  nothing to subpoena, nothing to breach into legal identities, and no "transfer of identity data" to sell in
  bankruptcy. It directly satisfies G1 (no operator-held relink map) and G5 (per-passage pseudonymity).
- **Cost honestly named:** pseudonymous-but-verifiable does NOT give you law-enforcement "unmasking" or
  account recovery via legal ID. For a research-integrity / policing-data context, that LOSS is a FEATURE
  (it is the GTFO-ICE protection), not a gap. **Recommendation: do NOT collect strong identifying
  information.** Collect the minimum that proves the property you need (distinctness / tier), held as a
  verifiable credential the user controls.

**C.3 — Disclaimer.** Whether a given identifier triggers a specific KYC/AML or sectoral regime depends on
the jurisdiction and the use; flagged as analysis, not legal advice.

---

### D. G2 funded-moderation SHIP-BLOCK (who pays for service + moderation)

**This is the HARD ship-gate (G2 / Property-2).** R0 is explicit: "a domain may not ship if its minimum
socioemotional/safety floor requires *unfunded* human labor" (FRAMEWORK:152). The prompt's binding
constraint #2 forbids assuming engagement funds it. I name the labor and who must fund it — without
assuming goodwill.

**D.1 — (i) Running the service — the infrastructure bill (per architecture).**
| Architecture | Recurring infra cost | Who bears it |
|---|---|---|
| **CENTRAL** | Highest predictable: a profile DB, the ID-hash→profile map, an export/erasure pipeline, the feed backend. | The operator (IDEP) — single funder, single point of cost AND single point of G1 liability. |
| **FEDERATED** | Distributed across registrars/relays, but **someone must run each relay**; "free" relays are a known sustainability failure (Nostr relay churn; Mastodon instance shutdowns). | Each registrar operator — diffuse, unreliable, no central guarantee of persistence. |
| **SELF-SOVEREIGN** | Lowest *central* cost: users hold keys; the registrar runs only a discovery index + (optionally) DID resolution. | Operator funds a thin index; the heavy state lives client-side. **Cheapest to sustain.** |

DID resolution / relay availability is a real recurring cost even in SELF-SOVEREIGN, but it is a thin,
cacheable index — orders of magnitude below hosting a full profile DB + curated feed.

**D.2 — (ii) Moderating the attention feed + abuse — the labor that hits the Property-2 wall.**
A cross-project discovery feed surfacing activity around VCITE citations — *including citations on policing
content* — recreates the EXACT write-layer failure mode R0 names: the News Genius case, "targeted abusive
annotation on a passage naming a real officer/community member, live before any human sees it"
(PREMORTEM:34). The feed AMPLIFIES reach of any single abusive item. The required human labor:
- **Notice-and-action triage** (DSA Art. 16/Art. 27 duty — see B.1): a human must review and action illegal-
  content notices. This is a *legal* obligation, not optional goodwill.
- **Abuse / harassment response** on surfaced items (the safety floor).
- **Crisis response** if surfaced policing content endangers a named person.

R0 is categorical that this labor, if unfunded, is a **ship-block**: human-labor mechanisms (co-review,
crisis/abuse response) are "best-effort" and "may not ship until they can be staffed" (FRAMEWORK:178;
WLO:37). A **volunteer-moderated** cross-project feed is the **Mastodon failure mode** R0 explicitly rejects
("volunteer goodwill — Mastodon failure mode", WLO:109) and is structurally identical to the rejected
B-option write layer ("the safety judgment ... is unfunded human labor, which Property-2 forbids",
PREMORTEM:126).

**D.3 — Named G2 verdict for the feed.** **The attention feed cannot ship on goodwill.** Its minimum safety
floor over policing-adjacent content requires funded human moderation labor + funded notice-and-action
triage. There are exactly two ways past G2 (R0): **(a)** make the feed's guaranteed floor *code-enforced /
zero-labor* (no curation, no amplification ranker; caps; one-click opt-out; honest neutral status; no
immediately-visible-before-review surface over named-person content) so NO unfunded human labor is required;
or **(b)** name a **funded, mission-aligned partner** who staffs the moderation/triage labor (the Option-C
G2 unlock, FRAMEWORK:178 "staffed"; WLO:109). **Do not assume goodwill.** If neither (a) nor (b) is
achievable for the curated/cross-project feed, the feed **does not ship** — ship the registry without the
amplifying feed, or ship only a neutral, code-floored, opt-in stream.

---

### E. Nonprofit-registry funding models (comparators with REAL numbers) + recommendation

All figures web-verified, not recalled. The point: identify which model could fund an IDEP-stewarded
registry, and which architecture is cheapest to sustain.

**E.1 — ORCID — the closest analogue (researcher-identity registry, member-fee model). [T4 — Form 990]**
From ORCID, Inc.'s **2023 IRS Form 990 public-disclosure copy** (501(c)(3), Delaware, formed 2010):
- **Total revenue FY2023: $5,700,522.** Of which **program-service revenue (membership): $5,428,598 (~95%)**;
  **contributions/grants: $127,477** (down sharply from $837,571 the prior year); investment income $132,080.
- **Total expenses: $5,145,073** (salaries/compensation **$2,851,181**; fundraising **$424,328**).
- **Net assets EOY: $3,437,600; total assets $6,044,436.** **Employees: 10; ~100 volunteers; 14-member board.**
- Membership: **>1,200 member organizations** (direct + via consortia), with **equity-based tiered fees**
  (rising ≤3%/yr; **75% discount** for orgs under **US$200,000** annual revenue) (ORCID membership page;
  ORCID US Community/Lyrasis) **[T4/T3]**.
- **Lesson for IDEP:** ORCID is an existence proof that an **identity registry can be ~95% self-funded by
  institutional membership fees** at a **modest ~$5.7M/yr, 10-staff scale** — and that it does NOT depend on
  grants (grants fell 85% YoY without breaking the model). It is also a *registry, not a feed* — its
  sustainability story is exactly the registry half, NOT an attention-feed half.

**E.2 — ISRG / Let's Encrypt — pure-philanthropy public-good infrastructure. [T3/T4 — annual report]**
ISRG runs **three projects (Let's Encrypt, Prossimo, Divvi Up) for ~$7M/yr**, **100% funded by charitable
contributions**; **>$17M donated since 2015**; **~70 sponsors provide ~60% of the operating budget**
(ISRG 2023/2024 Annual Reports) **[T4]**. **Lesson:** a thin, high-leverage public-good *protocol/service*
(certificates ≈ a thin index) can be funded entirely by corporate-sponsor philanthropy + foundation
grants WITHOUT a per-user fee — the model that best fits a **SELF-SOVEREIGN discovery index** (low central
cost, public-good framing).

**E.3 — Signal Foundation — endowment + optional donations (high-cost E2E service). [T3]**
~**$35–50M/yr** operating cost, seeded by a **$50M endowment from Brian Acton (2018)** + investment income;
**Signal Sustainer** optional donations estimated **$8–12M/yr** by 2025; plus Knight/Ford/Shuttleworth and
~$3M Open Technology Fund grants (Signal Foundation/Wikipedia; aboutsignal; ProPublica Nonprofit Explorer)
**[T3]**. **Lesson:** running a full *service* (vs. a thin index) is an order of magnitude more expensive and
realistically needs a large endowment IDEP does not have. **This is an argument AGAINST a CENTRAL
service-heavy registry** for an org of IDEP's size.

**E.4 — Mastodon gGmbH — the volunteer-instance model R0 explicitly rejects. [T3/T4 — annual report]**
Mastodon gGmbH + Mastodon Inc. (US 501(c)(3)): **~€669k** core operating (personnel €585k + hosting €84k),
**10 FTEs**, donation-funded ($100k each from Mozilla and Jeff Atwood in 2024) (Mastodon Annual Report 2024;
joinmastodon.org) **[T4]**. **The central node is funded — but the federated INSTANCES are run by unpaid
volunteers, and instance shutdowns + unmoderated instances are the documented failure mode.** This is the
**exact "volunteer goodwill / Mastodon failure mode" R0 names as a G2 FAIL** (WLO:109). **Lesson: FEDERATED
does not solve the funding problem — it diffuses and HIDES it at the relay/instance layer**, where the
moderation labor is most likely to be unfunded → straight into the Property-2 wall.

**E.5 — Crossref & DOI/IDF (member-fee scholarly infrastructure, brief).** Crossref and the International
DOI Foundation are member/registration-fee-funded scholarly-infrastructure nonprofits — same family as ORCID
(membership + per-DOI registration fees). Internet Archive is donation + library-services + grant funded.
These reinforce the ORCID pattern: **registries of scholarly metadata sustain on institutional membership
fees, not on user engagement.** (Triangulated from the registry-comparator family; treat specific Crossref
dollar figures as unverified here — ORCID's audited 990 is the load-bearing number.) **[T3, partial]**

**E.6 — Which model funds an IDEP-stewarded registry, and which architecture is cheapest?**
- **Cheapest to sustain = SELF-SOVEREIGN** (D.1): central cost is a thin discovery index + DID resolution;
  the heavy state (keys, profiles) is client-side, so per-user marginal cost is near-zero and there is no
  expensive profile-DB/feed backend to fund. This is the **ISRG/Let's Encrypt cost shape** (a thin
  public-good index) rather than the Signal cost shape (a full service).
- **CENTRAL** is the most expensive (full profile DB + the G1-liable map) AND imports the 23andMe
  bankruptcy-asset risk — a bad combination of high cost + high legal exposure.
- **FEDERATED** does not reduce cost or moderation labor; it diffuses both onto under-funded relay operators
  (the Mastodon-instance failure), and creates joint-controller GDPR exposure (A.1).

**E.7 — A plausible funding LINE for the recommended path (HYPOTHESIS, flagged — not a secured commitment).**
For a **SELF-SOVEREIGN registry + a code-floored / minimal (or deferred) attention feed**, the most credible
funding line, ranked:
1. **Philanthropy / foundation grants for public-good identity infrastructure** — the ISRG model. A thin,
   operator-blind, privacy-preserving research-identity index is a clean "digital public infrastructure"
   grant target (cf. Ford/Knight/Sloan/Mellon digital-infrastructure portfolios; OTF for the privacy-tech
   angle). **Best fit for the index itself.** *Hypothesis: no specific grant is secured; this is a
   plausible category, not a commitment.*
2. **Institutional membership (the ORCID model)** — once there is a network of using institutions, equity-
   tiered membership fees can carry recurring operating cost (~$5.7M-scale is achievable at 10 staff). This is
   the **only comparator that reached self-sufficiency without a large endowment**, and it is the closest
   structural analogue (an identity registry for researchers). **Best long-run sustainability fit; requires
   an institutional adopter base that does not yet exist.**
3. **In-kind / IDEP-stewarded thin index** — because SELF-SOVEREIGN's central cost is low, IDEP could carry a
   minimal index on modest grant/in-kind funding while the membership base builds.
- **The honest gap (anti-sycophancy):** **the FUNDED-MODERATION line for the attention feed (G2) has NO
  obvious funder.** Membership fees fund the *registry* (ORCID proves this); they do **not** obviously fund
  *cross-project feed moderation*. None of the comparators funds an engagement feed from engagement —
  consistent with the rejected "virality=legitimacy." **So the recommended funding posture is: fund the
  registry (philanthropy → membership); do NOT commit to a moderated feed until a named funded partner
  staffs G2, or ship the feed only in its code-enforced zero-labor form.** If no funder exists for a moderated
  feed, R0's directed outcome applies: ship the registry honestly without the amplifying feed (this is the
  framework's own outcome, not failure — cf. WLO:150).

---

## CONCLUSION (synthesis across A–E)

**Lowest-legal-exposure architecture: SELF-SOVEREIGN** (user holds keypair/DID; registrar = thin discovery
index). It wins on every axis analyzed:
- **GDPR (A):** minimizes controller scope; erasure-by-design (user destroys own keys); portability-native
  (DID is portable). CENTRAL is a full controller with the maximal Art. 17/20 duty AND is the saleable
  bankruptcy asset; FEDERATED creates joint-controller liability that does NOT reduce per-node duty.
- **23andMe / G1 (A.4):** SELF-SOVEREIGN has **no central profile map to subpoena, breach, or sell in a
  Newco**. The 28-AG-objected, court-approved equity-toggle sale of 15M genetic profiles is the concrete
  proof that a CENTRAL map is a movable asset — board "we won't sell" promises did not bind. This is the
  single strongest legal argument for operator-blind.
- **KYC (C):** the privacy-minimizing **pseudonymous-but-verifiable** credential (anonymous-credential / ZK,
  no strong identifying info) collapses the KYC/subpoena/breach surface to near-zero and is the recommended
  identity posture regardless of architecture.
- **Cost / sustainability (D.1, E.6):** cheapest central footprint (ISRG-shaped thin index, not Signal-shaped
  full service).

**The named G2 funding problem for the attention feed:** a cross-project discovery/activity feed surfacing
activity around policing-adjacent VCITE citations recreates the News-Genius/Property-2 failure mode — its
minimum safety floor requires **funded human moderation + DSA notice-and-action triage**, which is **NOT**
fundable by engagement and has **no obvious funder**. A volunteer-moderated feed is the Mastodon-instance
failure R0 rejects. **G2 verdict: the feed does not ship on goodwill** — it ships only if (a) its floor is
code-enforced/zero-labor, or (b) a named funded mission-aligned partner staffs moderation.

**Plausible funding LINE for the recommended path (HYPOTHESIS):** fund the **SELF-SOVEREIGN registry** via
**public-good philanthropy/foundation grants** (ISRG model) transitioning to **institutional membership
fees** (ORCID model — the only comparator self-sufficient without a large endowment); carry the thin index
in-kind in the interim. **Do NOT fund or commit to a moderated cross-project feed** until G2's funded-
moderation labor is named and paid — otherwise defer the feed or ship its zero-labor form only.

**Disclaimer.** This is a legal/funding/sustainability ANALYSIS, not legal advice. Controller status,
§230 outcomes (Moody remand + circuit split), and DSA/KYC applicability are fact- and jurisdiction-specific
and should be confirmed by qualified counsel on the concrete design before any third-party participation
on policing data (per FRAMEWORK §8 item 4b, the digital-rights-attorney sign-off R0/G1 already requires).

---

## SOURCES (≥8 trusted; tier-tagged)

**Primary statute / canonical text (T5):**
1. Regulation (EU) 2022/2065 (Digital Services Act), **Art. 27** (recommender transparency) — https://www.eu-digital-services-act.com/Digital_Services_Act_Article_27.html ; full text index https://www.eu-digital-services-act.com/Digital_Services_Act_Articles.html
2. DSA **Art. 38** (VLOP non-profiling recommender option) — same source.
3. US **Communications Decency Act §230**; **Moody v. NetChoice, LLC, 603 U.S. 707 (2024)** — https://en.wikipedia.org/wiki/Moody_v._NetChoice,_LLC (case overview) and §230 overview https://en.wikipedia.org/wiki/Section_230

**Official regulator guidance / audited financials (T4):**
4. EDPB, **Guidelines 07/2020 on the concepts of controller and processor in the GDPR** — https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-072020-concepts-controller-and-processor-gdpr_en (PDF: https://www.edpb.europa.eu/sites/default/files/consultation/edpb_guidelines_202007_controllerprocessor_en.pdf)
5. EDPB, **Case digest on the right to object and right to erasure (Art. 17/21)**, 2023 — https://www.edpb.europa.eu/system/files/2023-02/one-stop-shop_case_digest_on_the_right_to_object_and_right_to_erasure_en.pdf
6. **ORCID, Inc. — 2023 IRS Form 990 (public disclosure copy)** — https://info.orcid.org/wp-content/uploads/2025/02/ORCID-2023-Form-990-Public-Disclosure-Copy.pdf (total revenue $5,700,522; membership $5,428,598; 10 employees; net assets $3,437,600)
7. **ORCID Membership Benefits and Fees** — https://info.orcid.org/membership/ ; ORCID member organizations https://orcid.org/members
8. **ISRG / Let's Encrypt — 2023 & 2024 Annual Reports** — https://www.abetterinternet.org/documents/2023-ISRG-Annual-Report.pdf ; https://www.isrg.org/documents/2024-ISRG-Annual-Report.pdf ; annual reports index https://www.abetterinternet.org/annual-reports/
9. **Mastodon Annual Report 2024** (Mastodon gGmbH financials) — https://joinmastodon.org/reports/Mastodon%20Annual%20Report%202024.pdf
10. **NY Attorney General — "AG James Sues 23andMe to Protect ... Genetic Data"** (28-AG coalition; 15M customers) — https://ag.ny.gov/press-release/2025/attorney-general-james-sues-23andme-protect-new-yorkers-genetic-data

**Reputable legal / press secondary (T3):**
11. **Foley Hoag LLP — "23andMe Bankruptcy Update ..."** (July 2025; equity-toggle/Newco; TTAM; lessons for data-as-asset) — https://foleyhoag.com/news-and-insights/publications/alerts-and-updates/2025/july/23andme-bankruptcy-update-how-the-proceedings-highlight-best-practices-for-handling-and-transferring/
12. **Courthouse News — "States sue to block 23andMe from auctioning genetic data"** — https://www.courthousenews.com/states-sue-to-block-23andme-from-auctioning-genetic-data-in-bankruptcy-plan/
13. **TeachPrivacy — "The Limits of Section 230: Accountability for Algorithmic Decisions"** (Anderson v. TikTok / 3d Cir.) — https://teachprivacy.com/the-limits-of-section-230-accountability-for-algorithmic-decisions/
14. **Lexology — NY App. Div. (Patterson v. Meta): §230 + 1A protect algorithmic recommendation** — https://www.lexology.com/library/detail.aspx?g=24bab73d-a86c-4969-ace3-98303e0a56c1
15. **Mozilla Foundation — "How the DSA Addresses Platform Recommender Systems"** (45M VLOP threshold) — https://www.mozillafoundation.org/en/blog/action-recommended-how-the-digital-services-act-addresses-platform-recommender-systems/
16. **Signal Foundation financials** — https://en.wikipedia.org/wiki/Signal_Foundation ; ProPublica Nonprofit Explorer https://projects.propublica.org/nonprofits/organizations/824506840

**Source-floor check:** 16 sources, 11 of them T4/T5 (statute / official EDPB guidance / audited Form 990 /
annual reports / state-AG primary). Exceeds the ≥8 floor; T4/5 preferred per the prompt.


