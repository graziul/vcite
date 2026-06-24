# Identity + Attention Registry — Adversarial Pre-Mortem (Teacher-Student Red-Team)

**Agent:** Independent adversarial pre-mortem (last line of defense before the owner reads the recommendation).
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NEVER attribute to the University of Chicago.**
**Date:** 2026-06-02.
**Targets under test (4):** the three candidate architectures {CENTRAL, FEDERATED, SELF-SOVEREIGN} AND the
emerging synthesis recommendation (SS-record + FEDERATED-hardened-discovery + CENTRAL-only-low-stakes + decoupled
low-reach attention pool + ~20–35% bootstrap-accelerates probability).

**Method (mirrors `geopulse-participation/review/write-layer-premortem.md`):** (1) STUDENT builds the hardest
steelmanned kill-shot per target per gate (deliberately adversarial; no strawman); (2) web-verify every
load-bearing external claim, confirm/REFUTE + TIER; (3) TEACHER adjudicates each kill **LANDS** (kills) /
**WOUNDS** (forces a caveat/residual) / **SURVIVES** (strawman or over-reach), with the residual stated; (4)
manufactured-agreement audit (echo vs convergent validity); (5) verdict — does any kill force a CHANGE to the
recommendation, or does it survive with documented residuals.

**Citation tiers (ResearchOr):** T5 canonical/statute/seminal · T4 primary spec / peer-reviewed / official
regulator guidance / audited financials · T3 reputable secondary · T2 named blog · T1 anonymous (triangulate
only). Web-verified claims tagged inline. Anything I cannot verify → capped at MODERATE and flagged. Internal
corpus cited via R0 abbreviations + `Rn:` for the axis files.

**The gates (binding yardstick, from R0):** G1 no operator/single-party relink map reachable by
subpoena/breach/bankruptcy, attorney-signable, **domain-dependent force**; G2 Property-2 funded-moderation HARD
ship-block; G3 pre-build empty-room kill-test (null=KILL); G4 Sybil top tier via bridging/costly-issuance NOT
headcount (15×0.10 hole UNBUILT in all three); G5 per-passage pseudonymity vs OTHER USERS (stylometry = disclosed
residual); G6 enrichment-only, hash-inert, PASS-by-construction; G7 design-justice/PVEST/material-sovereignty
floor. CDSO-ladder: R1 DARK-until-board-threshold; R2 placebo-null blocking gate; R3 IRB wall. Matthew-effect =
uniform participation layer amplifies pre-existing advantage (substrate's #1 named risk).

---

## 0. INDEPENDENT PRE-ASSESSMENT (written BEFORE the web-verification pass; my priors, to detect contamination)

_(Recorded so my adjudication can be checked against my priors for confirmation drift. Anti-sycophancy BOTH
directions: I will not manufacture a kill to look rigorous, and I will not bless the recommendation because it is
the team's consensus.)_

**Pre-A1 — The recommendation will SURVIVE on the record/identity layer, because SS is the only G1-clean format
by construction, but the survival is NARROWER than the team's prose implies.** My prior is that the strongest
kills against SS-record are not "is it secure" (it is) but "does it RELOCATE the problem and does it carry the
adoption risk it was meant to escape." I expect the Solid/Keybase precedent (correct architecture, no carrier,
died) to WOUND — not kill — the recommendation, because the recommendation's OWN adoption verdict (R4) already
internalizes it (~20–35%, carrier-needed, SS is adoption-NEUTRAL not accelerant). A kill that the target already
concedes is a WOUND with a disclosed residual, not a LANDS. I will check whether R4 genuinely internalized it or
merely name-checked it.

**Pre-A2 — The single hardest UNBUILT thing is the G4 Sybil-vs-per-passage-pseudonymity reconciliation, and the
recommendation hand-waves it exactly as R0 warned.** R0 says the G4 fix (Sybil-resistant top tier that is ALSO
per-passage-pseudonymous) is UNBUILT in all three options. The SS recommendation's answer is "ZK proof of tier +
costly/bridged issuance" — which is a DESIGN, not a built reference. My prior: this WOUNDS the recommendation
(forces a "this is the load-bearing unbuilt spike, gate the build on it" residual) but does not LAND as a kill,
because the recommendation is a roadmap whose first step is a cheap test, not a commitment to build the ZK layer.
The kill LANDS only if the recommendation claims G4 is solved. I will check the exact language.

**Pre-A3 — FEDERATED "economically hardened so no single party is the mandatory payer" is the weakest link in the
recommendation and may be MAGICAL THINKING.** The catalog's #1 failure (R1 pattern 3) is economic
recentralization; R1/R4 web-confirm AT-Proto recentralized to ~99% on Bluesky PBC and ~95% of Nostr relays
can't cover costs. "Economically hardened" is asserted as a design goal with NO mechanism that has ever survived
the economic gravity in the wild. My prior: this WOUNDS hard, possibly LANDS against the *FEDERATED-as-discovery*
sub-claim — the honest residual is "FEDERATED is a topology, not a funding solution; absent a named non-payer
mechanism, the discovery index recentralizes and IDEP becomes the payer/custodian." Note R2 already says
"federation is a deployment topology, not a G1 solution" — I will check whether R1's "FEDERATED-hardened" and
R2's "topology-not-fix" are a genuine internal DISAGREEMENT the synthesis papered over.

**Pre-A4 — CENTRAL low-stakes carve-out is the scope-creep trap; the relinkage-bridge failure mode from the WLO
cold-domain analysis applies almost verbatim.** R0/R2 permit CENTRAL for "explicitly low-stakes, non-sensitive,
time-boxed." But the WLO write-layer pre-mortem's A-KILL-2 (the relinkage-bridge: the same humans annotate the
cold domain and later the sensitive one; one shared identifier collapses the partition into a 23andMe map for the
protected cohort) is a general mechanism, not specific to the write layer. My prior: this WOUNDS the
recommendation — the carve-out needs a hard "no relinkage bridge to any sensitive domain, fail-closed, and a
documented migration-OFF path BEFORE any sensitive data" residual — but does not LAND, because the recommendation
already says "single-project, time-boxed, migration path off it BEFORE any policing data." Again a question of
whether the residual is loud enough.

**Pre-A5 — The decoupled attention pool's membrane is the standing-temptation failure, and R3's own self-audit
already says it is "one feature-creep step from forbidden."** My prior: the attention pool SURVIVES as specified
(opt-in chronological directory, one-directional membrane) but the survival is conditional on a discipline that
cannot be guaranteed by design — the back-flow temptation (engagement→legitimacy) is real and recurring. This is
a WOUND (the membrane is a standing discipline, not a one-time build; it must be enforced mechanically and
audited) that R3 already disclosed. It LANDS only if some incentive makes the back-flow inevitable rather than
tempting. I will probe whether the funding model (R5) or the adoption pressure (R4) creates such an incentive —
that would be the cross-axis kill the individual agents might each have missed.

**Pre-A6 — The manufactured-agreement risk here is ECHO via shared R0 framing, and it is HIGHER than in the WLO
pre-mortem** because all five agents read the SAME R0 gate-extraction first and several share the SAME external
sources (DID/VC, AT-Proto, ORCID, 23andMe). The WLO pre-mortem found convergence was fact-driven (the gate
framing routed authors to the same primaries). My prior: I expect the SAME verdict here (convergent validity, not
collusion) for the gate-verdicts, but I expect the SHIP/PROBABILITY magnitudes and the "FEDERATED-hardened"
language to show framing-pull, and I expect at least one genuine internal disagreement (R1 "discovery→FEDERATED-
hardened" vs R2 "federation is a topology not a G1 fix") that the synthesis smoothed. I will check explicitly.

**Pre-A7 — Predicted external-fact error hotspots to web-verify hardest:** (i) the ORCID numbers (R1 flagged the
researcher-count as NOT web-verified; R4/R5 cite 14.7M/2022 and $5.7M/10-staff — check for staleness/over-claim);
(ii) the AT-Proto "~99% on PBC" figure (load-bearing for the FEDERATED kill — confirm at source, check it is not
exaggerated); (iii) Nostr "95% of relays can't cover costs" (T2/T3 — is it a real measured figure or a blog
assertion?); (iv) the 23andMe facts (28 AGs, 15M, equity-toggle — high-stakes, must be exact); (v) Gravatar
167M/114M (load-bearing for the CENTRAL/hash kill); (vi) the EDPB "unique identifiers derived from personal data
for tracking across datasets" quote (load-bearing for the auto-append/supercookie kill — confirm it is in
Guidelines 2/2023). I cap any I cannot verify at MODERATE.

_(End pre-assessment. Now: web-verification pass, then STUDENT kills, then TEACHER adjudication.)_

---

## 1. WEB-VERIFICATION LEDGER — confirm / REFUTE the R-team's load-bearing external claims

Each claim verified at source, CONFIRMED / REFUTED / PARTIAL, with tier. The brief flagged Nostr / AT-Proto /
DID especially. Anything I could not verify is capped at MODERATE and flagged.

| # | R-team claim | Verdict | Tier | Source + note |
|---|---|---|---|---|
| V1 | AT-Proto decouples DID ⟂ PDS ⟂ feed-generator via `getFeedSkeleton` (a feed-gen is a separate service identified by DID, declared in repo, called by the PDS at the endpoint in the feed-gen's DID doc) | **CONFIRMED** | T3/T4 | Bluesky docs *Custom Feeds* / `app.bsky.feed.getFeedSkeleton` + `atproto.com/guides/overview` — "PDS sends getFeedSkeleton to the service endpoint declared in the Feed Generator's DID doc … returns a skeleton … PDS hydrates." Decoupling is real and deployed (multiple independent feed-gen starter kits exist). |
| V2 | ~99% of Bluesky users on Bluesky PBC infra (early 2026); `did:plc` is a centralization point / single-writer registry / Swiss-association spin-out planned; IETF AT WG chartered early 2026 | **CONFIRMED** | T3 | Fediverse Report + Wikipedia *AT Protocol* — ">99% … exclusively use infrastructure owned by Bluesky PBC"; PLC.directory "single point of failure … single registry hosted by Bluesky"; "pledged to transfer the directory to … a Swiss association"; IETF AT WG chartered early 2026. R1/R4 EXACT. |
| V3 | ~95% of Nostr relays can't cover operational costs; 343 gone dark; 64% of relays get zero zaps | **CONFIRMED** (figure) | T2/T3 | DEV.to "*95% of Nostr Relays Can't Cover Costs*" + dorahacks relay-incentive research. **Tier caveat:** the 95% headline is a **T2 named-author** synthesis, not a peer-reviewed census; the *direction* (severe relay-economics failure, recentralization to paid operators) is corroborated by the arXiv Nostr study (T4, R1). I cap the **exact 95%** at MODERATE-T2; the **substantive recentralization claim** is HIGH. |
| V4 | Nostr has **zero** Sybil-resistance (free unlimited keypairs) | **PARTIAL / mild over-claim** | T4 | NIP-13 (Nostr primary spec) defines opt-in, per-relay **proof-of-work** that throttles spam. This is NOT personhood-Sybil-resistance (keypairs remain free/unlimited; PoW raises *posting cost*, not *unique-human* cost), so the R-team's substantive point (no personhood Sybil-resistance → collides with G4) is CORRECT, but "**zero** Sybil-resistance" is imprecise — there is a weak PoW spam-throttle. Minor precision wound; changes no verdict. |
| V5 | W3C DID Core: pairwise/per-relationship DIDs to prevent correlation (Privacy Considerations); VC selective disclosure real; VC verifiable WITHOUT issuer online | **CONFIRMED** | T5 | W3C DID Core + VC Data Model 2.0 + VC Overview — pairwise DIDs + unlinkable ZK proofs for correlation defense; `ecdsa-sd-2023` / `bbs-2023` cryptosuites = selective disclosure; offline verification is a stated VC property. R1/R2 EXACT. |
| V6 | VC/DID adoption is mandate-driven (eIDAS / mDL), thin on organic consumer pull | **CONFIRMED** | T4/T5 | eIDAS 2.0 = Reg. (EU) 2024/1183 (in force 20 May 2024) — **mandatory** EUDI wallet, every Member State must issue one by end-2026; mDL/mdoc + SD-JWT VC mandated formats; offline proximity verification. Confirms "SS adopts well WHEN a mandate carries it, poorly on organic pull." **Strengthens** the carrier-needed argument. |
| V7 | 23andMe Ch.11 (2025); ~28-AG objection; ~15M profiles; equity-toggle/Newco sale court-approved; board "we won't sell" non-binding | **CONFIRMED** (one precision) | T3/T4 | NY OAG + Foley Hoag + MedTech Dive + Fortune: filed **23 Mar 2025**; **27 states + DC = 28 jurisdictions** sued (June 2025); 15M customers; court approved **TTAM** (Wojcicki nonprofit, $305M, outbid Regeneron $256M); **"equity toggle"/Newco held NOT a "transfer" triggering consent**; sale closed 14 Jul 2025. **Precision note:** it is "28 jurisdictions (27 states + DC)," which several R-files render as "28 AGs/states" — substantively correct, slightly loose. The load-bearing G1 fact (data moved over 28-AG objection via a structure courts said wasn't even a "transfer") is EXACT. |
| V8 | ORCID ~$5.7M revenue / ~95% membership / 10 staff / ~14.7M iDs | **CONFIRMED w/ staleness flag** | T4 | ProPublica/IRS Form 990: FY2023 revenue **$5,700,522**, expenses $5,145,073, net assets $3,437,600 — EXACT. **BUT** FY2024 revenue rose to **$6,811,163** — so "~$5.7M" is one-year-stale (the model is growing, which only strengthens "registries self-fund on membership"). The **14.7M iDs** figure is **Aug-2022 / Wikipedia (T3)** and was **NOT cleanly web-verifiable** for a current total (annual-report/BigQuery only) — R1 AND R4 both **flagged this honestly** and capped it; I confirm it remains uncited-current. Honesty CREDIT, not error. |
| V9 | Verizon UIDH = auto-injected cross-site account-bound header; FCC forced stop (2016); an ad partner used it to respawn deleted cookies | **CONFIRMED** | T4 | FCC primary + Kelley Drye/Mintz: UIDH injected since **Dec 2012**, undisclosed ~2 years; **FCC consent decree 7 Mar 2016, $1.35M**; "an advertising partner overrode customers' privacy choices by using the UIDH to **restore cookies deleted by the customer**" — directly underwrites BOTH the supercookie AND the evercookie/respawn points in R2-D. EXACT. |
| V10 | EDPB Guidelines 2/2023 + GDPR Recital 30: "unique identifiers derived from personal data for tracking across datasets" in Art 5(3) scope | **CONFIRMED** | T5/T4 | EDPB Guidelines 2/2023 (adopted final **16 Oct 2024**; draft 2023) — verbatim: "the use of unique identifiers derived from personal data for tracking across different datasets is covered by Article 5(3)," and these are "usually derived from persistent personal data (name, email, phone) … **hashed on the user's device**." This SIMULTANEOUSLY underwrites the auto-append/supercookie kill AND the Gravatar hash-of-low-entropy-identifier kill. R2-D EXACT. |
| V11 | Gravatar: ~167M scraped / ~114M cracked (low-entropy email-hash, sequential-ID enumeration) | **CONFIRMED** | T4 | Have I Been Pwned + BleepingComputer: **3 Oct 2020**, 167M names/usernames/MD5-email-hashes scraped via **sequential numeric-ID enumeration** with "virtually no rate limiting"; **114M MD5 hashes cracked** → original emails disclosed. R1 EXACT. (Gravatar disputed the "breach" label — it was scraping of public profiles — which if anything sharpens R1's point: the *design* leaks, no "breach" needed.) |
| V12 | Solid = "correct architecture, no carrier, died"; ODI took stewardship Oct 2024 after ~8 yrs | **CONFIRMED** | T4 | ODI primary + Fast Company + TechTarget: Inrupt handed Solid to ODI **Oct 2024**; "relatively little impact on the mainstream"; the cold-start/two-sided-market diagnosis ("requires buy-in from many parties … tech companies have every incentive to keep hoovering up data") confirmed. R1/R4 EXACT — this is the recommendation's sharpest self-precedent. |
| V13 | Keybase = stewardship-severance death (acquired Zoom, neglected); self-signed publicly-verifiable proofs | **CONFIRMED** | T3 | Wikipedia *Keybase* + Decrypt + GitHub "KeyBase is DEAD" #24577: acquired by Zoom **7 May 2020**; "development has stopped"; identity proofs are publicly self-verifiable. R1/R4 EXACT. |

**Verification summary.** 13 load-bearing claims checked: **10 CONFIRMED clean**, **2 CONFIRMED with a precision/
staleness flag** (V7 "28 jurisdictions = 27 states + DC"; V8 ORCID revenue grew to $6.8M FY2024, iD-count
uncited-current and honestly so), **1 PARTIAL/mild over-claim** (V4 Nostr "zero" Sybil-resistance — there is a
weak opt-in PoW throttle; substance intact). **No load-bearing external claim is materially WRONG, fabricated, or
mis-dated.** The two flags do not move any architecture verdict. Tier discipline was good: the one figure I had
to down-tier is the Nostr 95% (T2 named-author, capped MODERATE-on-the-exact-number, HIGH-on-the-direction). The
R-team's own honesty on the two unverifiable items (ORCID iD count) is a positive manufactured-agreement signal,
not a negative one.

---

## 2. STUDENT — the hardest steelmanned kill-shots (deliberately adversarial; teacher de-escalates in §3)

> Convention: **[NAME] · TARGET · GATE · failure mechanism.** The student inflates; the teacher adjudicates
> LANDS / WOUNDS / SURVIVES in §3. Each kill is steelmanned (strongest fair form), not strawmanned.

### 2A — Kills against CENTRAL (= architecture (a), operator-held relink map)

- **CEN-1 · CENTRAL · G1 · the low-stakes carve-out is a category that does not stay in its box — scope-creep +
  the relinkage-bridge drag it across the sensitivity line.** The recommendation permits CENTRAL for
  "single-project / non-sensitive / time-boxed bootstrap." Steelman the kill from the WLO write-layer pre-mortem's
  A-KILL-2 (the relinkage-bridge / cold-domain trap, `write-layer-premortem.md:66`): a "low-stakes" registry
  accretes the SAME humans who will later touch sensitive material, and the cheap, well-staffed, *larger*
  low-stakes table becomes a deanonymization oracle the moment ANY identifier, key-derivation path, or stable
  behavioral linkage bridges the partitions. R2-B.1 itself concedes the structural version: "a *shared* central
  registry cannot be re-scoped per-project … it inherits the **most-sensitive participant's threat model**"
  (R2:290). So "low-stakes CENTRAL" is stable ONLY under a perfect-in-practice, fail-closed, adversarial-input
  partition that R0/WLO already rated an *open problem* for classifiers — and a single misclassified
  officer-naming passage collapses it into the 23andMe map (V7) for the protected cohort. The carve-out is a
  CONDITIONAL masquerading as a clean PASS.

- **CEN-2 · CENTRAL · G1/legal · even a *genuinely* low-stakes CENTRAL registry is a saleable bankruptcy asset and
  a subpoena target the day its scope is non-trivial.** Steelman from R5-A.4 + V7: the 23andMe equity-toggle holds
  that a database of identifiable persons can be MOVED to new owners over a 28-jurisdiction-AG objection via a
  structure a court ruled was not even a "transfer." A CENTRAL ID-hash→profile map is exactly that asset class.
  "Low-stakes" is a statement about *today's* threat model, not about who can buy/subpoena the map *tomorrow* —
  and IDEP's own commercialization thesis (open-core, license the layer) creates a live acquisition/wind-down
  scenario in which the map changes hands. Board "we won't sell" is non-binding (V7).

- **CEN-3 · CENTRAL · Gravatar/hash · if the "ID-hash" is a hash of anything enumerable, CENTRAL is a
  deanonymization oracle by construction, independent of breach.** Steelman from V11 + V10: Gravatar proves a
  central "hash(low-entropy identifier)→profile" registry leaks 167M profiles via *sequential-ID enumeration*
  with no breach required; EDPB (V10) confirms hashed-personal-data identifiers are precisely the regulated
  tracking class. The owner's literal framing is "registrar of **ID-hashes**→profiles." If that ID-hash derives
  from email/name/phone, CENTRAL inherits Gravatar's failure wholesale — and the failure is in the *design*, not
  the operations.

### 2B — Kills against FEDERATED

- **FED-1 · FEDERATED · #1-failure · "economically hardened so no single party is the mandatory payer" is magical
  thinking against the catalog's most-confirmed failure.** This is the sharpest kill in the whole review and it
  targets the recommendation's OWN discovery-layer pick. The catalog's #1 failure (R1 pattern 3) is economic
  recentralization, and it is now WEB-CONFIRMED at full force from BOTH ends of the design space: AT-Proto
  recentralized to **~99% on Bluesky PBC** within ~3 years despite a clean federated protocol AND a well-funded
  steward (V2); **~95% of Nostr relays cannot cover costs**, 343 dark, recentralizing around the few paid
  operators (V3). "Economically hardened" is asserted as a *design goal* with **no named mechanism that has ever
  survived this gravity in the wild**. The honest read: FEDERATED-as-discovery has a ~99%-confirmed prior of
  collapsing toward CENTRAL via the infra-payer — and if IDEP is the payer (R5-D.1: federated "diffuses and HIDES
  the cost at the relay layer"), the "discovery INDEX, not custodian" silently becomes the custodian = R0
  architecture (a) = attorney-unsignable for policing. The recommendation names the disease and prescribes a
  word ("hardened") as the cure.

- **FED-2 · FEDERATED · G1 · each node is still architecture (a) at community scope; the "clean" variant is not
  FEDERATED at all — it is SELF-SOVEREIGN wearing a topology.** Steelman from R2-B.2 + R0 (WLO:108): a
  single-partner local map "is just as subpoenable as GeoPulse" (relocates, does not remove); threshold/MPC
  custody is "defeated by coordinated same-jurisdiction subpoena" (Chicago-rooted accountability orgs are
  plausibly all in-jurisdiction); the only G1-clean federated variant — no-map issuance — "**is** Option B"
  (collapses into SS). So FEDERATED *clears G1 only by ceasing to be the thing that distinguishes it from SS*. As
  an independent G1 architecture it FAILS by construction; its only non-collapsing residual value is legal blast-
  radius reduction (real but MODERATE) — which is a *deployment* benefit, not a *gate* clearance.

- **FED-3 · FEDERATED · G2/GDPR · federation MULTIPLIES the labor/liability it appears to distribute.** Steelman
  from R5-A.1 + R5-E.4 + D.2: GDPR joint-controllership means "data subjects may exercise their rights against
  EACH of the joint controllers" — federation does NOT reduce per-node erasure duty, it replicates it, plus the
  relay-replication erasure-propagation failure (a delete event is a *request* to relays, not a guarantee). And
  the moderation labor (G2) is diffused onto the under-funded relay operators who are *least* able to fund it —
  the Mastodon-instance failure R0 explicitly rejects (WLO:109). So FEDERATED is the worst of both on the two
  hardest gates: it doesn't clear G1 (FED-2) and it scatters the G2 labor onto exactly the parties who can't pay.

### 2C — Kills against SELF-SOVEREIGN (the recommendation's own pick — attacked hardest, per the brief)

- **SS-1 · SS · adoption/Matthew · the recommendation is repeating Solid/Keybase — correct architecture, no
  carrier, and a key-management UX that INVERTS the Matthew effect at the device.** Steelman, three-pronged:
  (a) **The precedent.** Solid is the maximally-credible self-sovereign data+identity system (Berners-Lee, MIT, a
  funded startup) that sat ~8 years with "relatively little impact" and was handed to ODI in Oct 2024 (V12);
  Keybase's self-verifying proofs were sound and it DIED on acquisition-severed stewardship (V13). The
  recommendation's SS-record is architecturally in the same family — is it about to rebuild Solid's empty room?
  (b) **Key-loss = permanent exclusion + a Matthew INVERSION.** Self-sovereign means lose-the-key-lose-the-
  identity irrecoverably (R1 F3/F5/F9: the perennial wallet problem). The users who can reliably manage keys /
  afford recovery hardware are the already-resourced; key-loss exclusion falls hardest on the prepaid-device,
  intermittent-connectivity, low-digital-literacy users — so the "operator-blind, user-holds-the-key" design,
  marketed as the *equitable* one, *amplifies* pre-existing advantage at the key layer (R0 Matthew, ORIENT:79).
  The G1-clean architecture is a G7/Matthew-inverting architecture for exactly IDEP's population.
  (c) **ZK-on-a-prepaid-≤2GB-Android is UNPROVEN at the device.** The WLO B-track in-browser-ZK feasibility
  GO/NO-GO was never run (`write-layer-premortem.md:78`, B-KILL-3); the headline "~9 ms" is native-C desktop, the
  low-end-phone "~100–600 ms" is the author's stacked estimate, and a build that reaches for a SNARK silently
  moves cost 3–4 orders of magnitude. If per-passage ZK is the inclusion mechanism and it fails on the inclusion-
  target device, *inclusion fails at the device* — the marginalized get the anon-0.01 floor while capable-device
  users get the strong-privacy tier (the design-justice inversion B builds *by construction*,
  `write-layer-premortem.md:82`).

- **SS-2 · SS · G4 · the recommendation hand-waves the single hardest build — Sybil-resistance reconciled with
  per-passage pseudonymity is UNBUILT in all three, and "ZK proof of tier + costly/bridged issuance" is a design,
  not a reference.** Steelman from R0-G4 + the WLO SA-G4-HOLE + B-KILL-1G1: R0 is explicit the G4 fix (a top tier
  gated by diversity/bridging or costly issuance, NOT headcount, closing the live 15×0.10=1.5 hole) is UNBUILT in
  all three options. The SS recommendation needs issuance to be SIMULTANEOUSLY (i) blind/operator-unlinkable (G1)
  and (ii) Sybil-resistant via costly/bridged issuance (G4) and (iii) per-passage-unlinkable (G5) and (iv)
  reputation-PORTABLE across passages — a four-way conjunction with NO built reference for *this* composition on
  policing data. R0 itself names it "the single hardest build … the open B↔C reconciliation." Building a network-
  wide identity layer whose Sybil-resistance rests on an unbuilt cryptographic conjunction is the inverse of
  R0's roadmap (cheapest-decisive-step first): it is the most-expensive-uncertain-step *as the foundation*.

- **SS-3 · SS · the membrane/correlation residual · per-domain DIDs do not stop the correlator the design most
  fears — fingerprinting + stylometry re-link contexts that the pairwise-DID scheme claims to separate.** Steelman
  from R2-D.2 + R0-G5: even with per-domain/per-passage derived keys, EFF Panopticlick shows browser fingerprint
  alone often uniquely re-links contexts (R2-D.2), and cross-passage stylometry is an accepted-UNSOLVABLE residual
  (R0-G5). So the SS "operator-blind, per-context" guarantee is real against the *operator* and against *naive*
  other-users, but the cross-context correlator the threat model actually fears (the GTFO-ICE adversary doing
  fingerprint + stylometry relinkage) is a DISCLOSED-residual, not a solved problem — and a synthesizer skimming
  "SS clears G1 by construction" may read it as "unlinkable," which it is not against that adversary.

### 2D — Kills against the DECOUPLED ATTENTION POOL

- **POOL-1 · attention pool · membrane back-flow · the decoupling is one feature-creep step from forbidden, and
  the incentive structure makes the back-flow not merely tempting but PULLED.** Steelman from R3-D residual #3 +
  cross-axis: R3 itself concedes the design "is one feature-creep step from forbidden" and the membrane back-flow
  (engagement→legitimacy) is "a permanent temptation … a standing discipline, not a one-time build" (R3:428-431).
  The student's *escalation beyond what R3 said*: the back-flow is not just tempting, it is **incentivized by the
  funding and adoption pressure on the other two axes**. R4 wants the pool to be an adoption carrier; R5 has NO
  funder for moderated-feed labor. Under reach-pressure (show the funder/the board that the pool "works") and
  zero moderation budget, the cheapest way to make a low-reach honest directory *look* successful is to let
  "what's getting attention" inform "what's surfaced/validated" — i.e., breach the membrane. So the decoupling is
  stable in the *design doc* but the *incentive gradient* points at the breach. This is the cross-axis kill no
  single agent owned: R3 said "tempting"; the R4+R5 incentives say "pulled."

- **POOL-2 · attention pool · Matthew · even the "non-manipulative" chronological directory amplifies advantage,
  so the pool fails the substrate's #1 gate in its *permitted* form, not just its forbidden one.** Steelman from
  R3-C: reverse-chronological is advantage-neutral only on its face — it still surfaces whoever posts
  most/most-polished, and posting frequency tracks resources (participation inequality, ~1% create most content).
  For contested policing data, "the participants who show up may be the already-resourced — exactly the wrong
  skew" (R0 ORIENT:79). So the *only* pool form that passes the beneficiary test STILL amplifies Matthew unless
  equity-weighted — and equity-weighting has an owned cost to discovery utility and is itself unbuilt. The pool's
  "CONDITIONAL YES" is conditional on an instrument (self-selection-out cohort + concentration index as a HALT
  trigger) that is a *measurement promise*, not a shipped control.

### 2E — Kills against the EMERGING RECOMMENDATION as a whole

- **REC-1 · whole · the recommendation may be solving the wrong problem — it conflates STANDARD ADOPTION with a
  COMMERCIAL PRODUCT, and the cheapest decisive test (R4-D.4) is for the FORMAT, not the identity layer.** Steelman
  from R4-C.4: R4's own category-error finding is that the identity+attention layer is plausibly a good *product*
  / revenue play but a product built ON the standard is downstream of the standard's adoption, not its cause;
  RSS/BibTeX prove the format reference class bootstraps with ZERO registry. If R4 is right, the entire
  architecture fork is premature — the decisive move is the free format-carrier probe (recruit 2–3 third parties
  to EMIT conformant VCITE with NO identity layer), and committing to SS-record + FEDERATED-discovery before that
  probe runs is the Solid mistake (build the layer, hope they come). The recommendation's architecture choices are
  *correct conditional on needing an identity layer at all* — and that antecedent is ~20–35% likely (R4-D.1).

- **REC-2 · whole · the recommendation is a STACK of unbuilt hard things presented as a coherent design, and the
  WLO composability finding says naive stacks multiply risk down, not up.** Steelman from `write-layer-premortem.md`
  §4c: SS-record (unbuilt per-passage-ZK + unbuilt G4 reconciliation, SS-2) + FEDERATED-hardened-discovery
  (unbuilt non-payer economics, FED-1) + CENTRAL-low-stakes (unbuilt fail-closed partition, CEN-1) + decoupled
  pool (unbuilt equity instrument + standing-discipline membrane, POOL-1/2). Each is individually a CONDITIONAL-
  on-unbuilt-work; the *combined* ship probability is the PRODUCT of these uncertain terms. The recommendation
  reads as an architecture; it is actually a *research agenda* with four open problems, and presenting it as a
  settled stack invites completion-bias (the commercialization pre-mortem's named #1 failure — build before the
  cheap test).

- **REC-3 · whole · the CDSO-ladder gates (R1/R2/R3) are barely engaged by the identity-axis files — DARK-until-
  board-threshold + IRB-wall mean NONE of this is reachable yet, which the recommendation's framing underweights.**
  Steelman from R0 R1/R3: the substrate is DARK until a community-led board crosses a seat threshold AND ≥1 real
  CDSO consents to report back (R1), and the IRB wall forbids ANY real-human participation/report-back before IRB
  (R3). The five identity-axis files (R1-R5) analyze architectures as if the decision were "which to build now,"
  but R0's own ladder says no rung — including any identity-bearing write — opens before the board + IRB gates.
  So the recommendation, if read as "build SS-record now," skips the gates that sit upstream of the entire
  identity layer. (This is a framing kill, not an architecture kill — but it is the one most likely to mislead the
  owner into premature build.)

---

## 3. TEACHER — adjudication: LANDS (kills) / WOUNDS (forces a caveat) / SURVIVES (strawman/over-reach)

> Calibration (same as the WLO pre-mortem): the R-team is unusually self-disclosing — most of my hardest kills
> name things an axis file *already conceded*. A kill that lands on a real defect the author DISCLOSED is a
> WOUND-with-a-stated-residual on the recommendation, not a LANDS that kills it; an author's disclosure is a
> point in their favor on the honesty axis even as the defect stands. I separate "is the defect real" from "did
> the recommendation hide it." Severity for residuals: a residual the synthesis MUST carry is named explicitly.

### 3A — CENTRAL

- **CEN-1 (low-stakes carve-out / relinkage-bridge) — WOUNDS the recommendation; does NOT kill CENTRAL-low-stakes
  outright.** The mechanism is real and R2-B.1 concedes the structural core (a shared central registry inherits
  the most-sensitive participant's threat model). But the recommendation already scopes CENTRAL to
  "single-project / non-sensitive / time-boxed, with a documented migration path off it BEFORE any policing data."
  The kill LANDS *against an unscoped or multi-project CENTRAL*; against the *scoped* carve-out it WOUNDS — it
  forces a louder residual than the files currently state. **Residual the synthesis MUST carry:** the carve-out is
  safe ONLY with (i) a hard, fail-closed "no relinkage bridge to any sensitive domain — no shared key, no shared
  derivation path, no stable cross-domain handle," (ii) the migration-OFF path *executed before*, not merely
  *planned before*, any sensitive data, and (iii) explicit acknowledgement that "low-stakes today" is not
  "low-stakes against a future buyer/subpoena" (CEN-2). ORCID (V8) is the existence proof that scoped-central is
  genuinely fine for a low-coercion domain — so this is a WOUND, not a refutation of the carve-out.

- **CEN-2 (saleable bankruptcy asset) — LANDS against CENTRAL as a network root of trust; WOUNDS the low-stakes
  carve-out.** V7 (the 23andMe equity-toggle, web-confirmed) is decisive: a central identifiable-persons map is a
  movable asset over AG objection, board promises non-binding. For ANY sensitive/network use, this LANDS and is
  fatal — which the recommendation already accepts (CENTRAL is rejected as network root of trust). For the
  low-stakes carve-out it WOUNDS: even cold-domain profiles are an asset, so the carve-out's "time-boxed" must be
  real and the data minimal. **Residual:** the carve-out must hold no more identifying payload than the bootstrap
  strictly needs, and the time-box must have a pre-committed wind-down/deletion trigger, because the asset risk is
  present even at low stakes.

- **CEN-3 (Gravatar / hash-of-low-entropy-identifier) — LANDS as a hard design constraint; SURVIVES as a kill of
  the recommendation because the recommendation already forbids it.** V11 + V10 confirm the oracle. But R1
  (Finding 7) already states the constraint explicitly: "the ID MUST be a high-entropy key/DID, NEVER a hash of an
  email or other enumerable identifier, AND the registry must rate-limit enumeration." So the kill LANDS against
  the owner's *literal naive framing* ("registrar of ID-hashes") and is correctly pre-empted by the team.
  **Residual the synthesis MUST carry (loudly):** this is a non-negotiable constraint, not a nuance — if any
  implementer derives the identifier from email/name/phone, the whole thing is a deanonymization oracle regardless
  of architecture. Keep it in the headline constraints, not a footnote.

### 3B — FEDERATED

- **FED-1 ("economically hardened" = magical thinking) — LANDS against the recommendation's discovery-layer
  language; the architecture choice (federated *shape*) SURVIVES but only with a downgraded, honest residual.**
  This is the strongest kill in the review and I uphold it at near-full strength. V2 (~99% PBC, web-confirmed) +
  V3 (~95% Nostr relays can't cover costs) make economic recentralization the single most-empirically-confirmed
  failure in the entire catalog, from both ends of the design space. "Economically hardened so no single party is
  the mandatory payer" is asserted with **no mechanism that has survived this gravity in the wild** — R1 lists it
  as a *mitigation to design*, not a *solved problem*, and names no concrete non-payer economics. **What survives:**
  the federated *shape* (separable feed-generators via a `getFeedSkeleton`-style membrane, V1) is a real, deployed
  decoupling pattern worth adopting for the *attention/discovery* layer — but the claim that federation *prevents*
  recentralization is REFUTED by the evidence. **Residual the synthesis MUST carry:** FEDERATED discovery has a
  documented ~99% prior of recentralizing toward the infra-payer; the recommendation must either (a) name a
  specific non-payer economic mechanism and stress-test it, or (b) DROP "economically hardened" as a claim and
  state plainly that the discovery index will likely recentralize, that IDEP must NOT be the mandatory payer (or
  it becomes the custodian = arch (a)), and that the *only* real insurance is the steward-independent record
  format (which is the SS-record pick, and is correct). The honest framing is: "federation buys censorship-
  resistance and reduced legal blast-radius; it does NOT buy funding-independence — that has never held."

- **FED-2 (each node still arch (a); clean variant = SS) — SURVIVES as a kill because it is exactly what R2 already
  concluded; it WOUNDS only the naming.** R2-B.2 states verbatim that federation "is a deployment topology, not a
  G1 solution; the G1 solution is operator-blindness, which can be deployed centrally OR federated," and that the
  clean no-map variant "**is** Option B." So the kill does not reveal a hidden defect — it reveals a genuine
  **internal disagreement in emphasis** between R2 ("topology, not a fix") and R1 ("discovery → FEDERATED-
  hardened"). See §4 (manufactured-agreement) — this is the one place the agents genuinely DIFFER and the
  synthesis must reconcile it, not paper over it. **Residual:** state clearly that "FEDERATED" in the
  recommendation refers ONLY to the *discovery/index topology*, and that the *G1-clearing identity core is
  operator-blind SS regardless of topology* — never let "federated discovery" imply "federated identity custody
  clears G1," which it does not (FED-2).

- **FED-3 (joint-controller multiplication + scattered G2 labor) — WOUNDS; real and under-weighted.** R5-A.1 and
  E.4 establish both halves (joint-controllership replicates rather than reduces erasure duty; relay moderation
  labor lands on those least able to fund it). This is upheld as a real cost the recommendation under-states.
  **Residual:** federated discovery does not reduce — and may increase — both GDPR per-node duty and the G2
  moderation-funding gap; do not present federation as a cost/liability *reduction*.

### 3C — SELF-SOVEREIGN (the recommendation's pick)

- **SS-1 (Solid/Keybase precedent + key-loss Matthew inversion + ZK-on-device unproven) — WOUNDS hard on all three
  prongs; does NOT LAND as a kill of the SS-record *format* pick, because R4 already internalized the adoption
  half. Adjudicating prong by prong:**
  - **(a) Solid/Keybase precedent — SURVIVES as a kill / WOUNDS the framing.** V12 + V13 confirm the precedent, but
    R4 *already* concludes SS is adoption-NEUTRAL (not an accelerant) and that the standard needs a CARRIER, with
    the explicit warning that building the heavy layer first is "the Solid mistake." The recommendation does NOT
    claim SS-record bootstraps adoption — it claims SS-record is the only G1-clean, steward-independent *format*,
    which is a different and defensible claim (and is exactly Keybase's *designed answer*: self-verifying proofs
    that outlive the steward, V13). So the precedent does not kill the *format* pick; it kills any reading of it as
    an *adoption engine*. **Residual:** the synthesis must keep R4's framing — SS-record is the right format AND is
    not an adoption bootstrap; the carrier question is separate and unresolved (REC-1).
  - **(b) Key-loss = Matthew inversion — LANDS as a real G7/Matthew residual that the identity-axis files
    UNDER-disclose.** This is my strongest original catch on SS. The five files note key-loss as a generic "wallet
    problem" but do NOT foreground that key-loss exclusion is *advantage-amplifying* — it falls hardest on exactly
    IDEP's marginalized population, making the "equitable" operator-blind architecture a Matthew-inverter at the
    key layer. R0 names Matthew the substrate's #1 risk; the SS recommendation must carry this as a first-class
    residual, not a footnote. **Residual the synthesis MUST carry:** SS-record REQUIRES a no-cost, non-crypto,
    Matthew-neutral recovery/vouching path (SVR2-style PIN recovery + org-vouching weighted by org standing, NOT
    floored at 0.01) as a *gating* condition, or it builds the design-justice inversion R0/G7 forbids. Without it,
    SS fails G7/Matthew for the target population.
  - **(c) ZK-on-prepaid-device unproven — LANDS as an unretired feasibility gate.** The WLO B-track GO/NO-GO was
    never run (web-internal, `write-layer-premortem.md:78`). If per-passage ZK is the inclusion mechanism and it
    fails on a ≤2GB Android, inclusion fails at the device. This LANDS as a hard, cheap, MANDATORY pre-build gate.
    **Residual the synthesis MUST carry:** the in-browser-ZK feasibility spike on a worst-case device is a
    GO/NO-GO that gates the SS build; a NO-GO means SS-with-per-passage-ZK is not viable on inclusion-target
    devices and the design must fall back (coarser tiers, server-assisted-but-blind issuance à la IRMA keyshare —
    which itself reintroduces a server seam to keep blind). This is unbuilt and decisive.

- **SS-2 (G4 Sybil-vs-pseudonymity hand-wave) — LANDS against any reading of SS as "G4-solved"; WOUNDS the
  recommendation, which (checked) does NOT claim G4 solved.** I checked the exact language: R1/R2/R4 mark the
  per-passage-unlinkable + portable-reputation record as the **single hardest BUILD** and "the open B↔C
  reconciliation R0 names" — they explicitly do NOT claim it is built. So the kill LANDS against the *owner's
  hope* and against a careless synthesizer, but the team did not oversell it. **Residual the synthesis MUST
  carry (the heaviest one):** the four-way conjunction — blind issuance (G1) ∧ costly/bridged Sybil-resistance
  (G4) ∧ per-passage unlinkability (G5) ∧ portable reputation — is UNBUILT, has no reference implementation on
  policing data, and is the highest-risk single element of the entire recommendation. Per R0's own roadmap, the
  build of this must be GATED behind the cheap decisive tests (format-carrier probe + kill-test), never undertaken
  speculatively. This is the place the recommendation's optimism most needs a brake.

- **SS-3 (fingerprint/stylometry correlation residual) — WOUNDS; correctly a DISCLOSED residual, not a kill.**
  R2-D.2 and R0-G5 already classify fingerprinting and cross-passage stylometry as accepted, disclosed,
  not-solvable residuals. The kill LANDS only against a synthesizer who reads "SS clears G1 by construction" as
  "SS is unlinkable against all adversaries." **Residual:** state plainly that SS clears G1 *against the operator*
  and provides per-passage unlinkability *against naive other-users*, but that a determined GTFO-ICE adversary
  with fingerprint + stylometry capability is a disclosed, unsolved residual — the same epistemic posture G5
  already takes. Do not let "G1-clean by construction" inflate into "anonymous."

### 3D — DECOUPLED ATTENTION POOL

- **POOL-1 (membrane back-flow PULLED by incentives) — LANDS as a cross-axis finding the individual agents did
  NOT fully connect; WOUNDS the recommendation.** R3 disclosed the back-flow as a "permanent temptation / standing
  discipline." My escalation — that R4's adoption-carrier pressure + R5's zero moderation budget convert the
  temptation into an *incentive gradient pointing at the breach* — is a genuine cross-axis observation no single
  file owned (R3 said "tempting," but R3 explicitly handed adoption to R4 and funding to R5, so it could not see
  the combined incentive). This LANDS as a real structural pressure. **Residual the synthesis MUST carry:** the
  one-directional membrane is not self-enforcing under reach-pressure + zero budget; it must be enforced
  MECHANICALLY (R2's coarse-outward-only rule, structurally impossible to reverse) AND the recommendation must
  explicitly forbid using the pool's reach as a success metric to a funder/board — because that is the precise
  incentive that pulls the breach. Name engagement-as-legitimacy back-flow as a HALT-gating violation (R0-R2
  placebo-null), monitored, not merely deprecated.

- **POOL-2 (even the permitted directory amplifies Matthew) — WOUNDS; correctly disclosed by R3, but the residual
  must be elevated.** R3-C upholds this itself (reverse-chron favors the high-frequency poster; only equity-
  weighting counteracts, at a cost). The kill does not reveal a hidden defect; it confirms R3's own finding.
  **Residual:** the pool's "CONDITIONAL YES" rests on an UNBUILT equity instrument (self-selection-out cohort +
  concentration index as a HALT trigger). Until that instrument is built and HALT-wired, the pool is Matthew-
  amplifying even in its permitted form — so the pool must ship WITH the instrument or not as an equity claim at
  all. This also reinforces R3's own verdict that the pool is a *discovery convenience, not an adoption engine*
  (which directly limits REC-1's carrier hope).

### 3E — THE RECOMMENDATION AS A WHOLE

- **REC-1 (conflates standard-adoption with a commercial product; cheapest test is for the FORMAT) — LANDS as the
  single most important finding of the review.** This is R4's own category-error finding, and it is the load-
  bearing one: the architecture fork is *downstream* of a ~20–35%-likely antecedent ("an identity layer is needed
  at all to bootstrap the standard"). The cheapest decisive test (recruit 2–3 third parties to EMIT conformant
  VCITE with NO identity layer) tests the FORMAT's carrier-spread, and it gates everything. **This LANDS not as a
  refutation of the architecture picks but as a re-ordering of the whole engagement:** run the free format-carrier
  probe FIRST; the SS-record/FEDERATED-discovery/CENTRAL-carve-out fork is only reached on a format-probe outcome
  that shows the format needs an identity carrier. **Residual the synthesis MUST carry (top-line):** do NOT build
  any identity architecture before the format-carrier probe AND (for any sensitive path) the policing kill-test;
  the architecture choice is conditional, not committed; SS-record is the right answer to "IF we need a record,
  which one," not to "do we build now."

- **REC-2 (a stack of four unbuilt hard things, presented as a settled design) — LANDS, and it is the completion-
  bias warning the commercialization pre-mortem already flagged.** Verified: SS-record carries two unbuilt items
  (per-passage ZK feasibility SS-1c; the G4 four-way conjunction SS-2); FEDERATED-discovery carries unbuilt
  non-payer economics (FED-1); CENTRAL-carve-out carries an unbuilt fail-closed partition (CEN-1); the pool
  carries an unbuilt equity instrument + a non-self-enforcing membrane (POOL-1/2). The combined ship probability
  is the product of these. **This LANDS as a framing correction:** the recommendation is a *research agenda with
  four open problems*, not a buildable architecture, and must be labeled as such to avoid the "build the layer
  before the cheap test" failure. **Residual:** present each element with its unbuilt-gate attached; rank the
  G4 four-way conjunction (SS-2) and the ZK-device feasibility (SS-1c) as the two highest-risk, gate-everything
  builds; never present the stack as settled.

- **REC-3 (CDSO ladder R1/R3 barely engaged; DARK-until-board + IRB-wall sit upstream) — LANDS as a framing kill;
  WOUNDS only because the identity-axis files were correctly *scoped* to architecture, not ladder-timing.** R0 is
  explicit (R1 DARK-until-board-threshold; R3 IRB wall before any real-human participation). The R1-R5 files
  analyze "which architecture," not "when may a rung open," and a reader could mistake the recommendation for
  "build SS now." The kill LANDS against that misreading. **Residual the synthesis MUST carry:** any identity-
  bearing write rung is downstream of (a) the board crossing its seat threshold + ≥1 consenting real CDSO (R1),
  (b) IRB approval (R3), and (c) the format-carrier probe + kill-test (REC-1). The architecture work is design-
  ahead-of-gate; it must be explicitly labeled as not authorizing any build/deploy before those gates.

---

## 4. MANUFACTURED-AGREEMENT AUDIT — ECHO (shared R0 framing) or CONVERGENT VALIDITY (independent evidence)?

**Setup.** R1/R2/R5 converged on SS-record + FEDERATED-hardened-discovery + CENTRAL-only-low-stakes; R3/R4
converged on low-reach-pool + low-bootstrap-probability. All five read the SAME R0 gate-extraction first and
several share the SAME external sources (DID/VC, AT-Proto, ORCID, 23andMe). High echo risk a priori (Pre-A6).

**Verdict: CONVERGENT VALIDITY on the gate-verdicts and the architecture ranking; ECHO-with-framing-pull on
(i) the "FEDERATED-hardened" language and (ii) the probability magnitudes. One genuine internal DISAGREEMENT was
papered over. No prohibited backslide. No manufactured DISagreement.** Detail:

- **The convergence is fact-driven, not collusive — verified the same way the WLO pre-mortem verified it.** Each
  shared conclusion is independently anchored to a primary I web-verified: SS clears G1 by construction (W3C DID
  Core, V5); CENTRAL = saleable map (23andMe equity-toggle, V7); FEDERATED recentralizes (AT-Proto 99% + Nostr
  95%, V2/V3); CENTRAL-low-stakes-OK (ORCID self-funding, V8); pool low-reach (feed field-experiments + Civic
  Signals, R3 T4s). The agents reached the same place because the EVIDENCE points there and the gate framing
  routed them to the same primaries — that is the framing working as intended, not agreement manufactured. The
  approach axes (R1 catalog, R2 threat, R3 feed, R4 adoption, R5 legal) are genuinely different lenses, and they
  CONVERGED on SS-record from five independent directions (R1 format-stewardship, R2 G1-construction, R3 N/A,
  R4 P4-preservation, R5 GDPR/bankruptcy-minimization) — convergent validity in the strong sense.

- **Did any agent mark a PASS the primaries call FAIL? NO.** I checked the forced-PASS risk hard (the WLO
  failure mode). The closest is R1's "FEDERATED-hardened-discovery" reading, which R2 effectively calls a
  topology-not-a-fix (see disagreement below) — but R1 did not label FEDERATED a G1-PASS; it labeled it a
  discovery-*shape* with a hardening *caveat*. G6 is correctly PASS-by-construction (R2-F, schema-inspection
  proof, matches the WLO finding). No agent claimed G1 cleared for CENTRAL/sensitive, none claimed the G4 fix
  built, none claimed stylometry solved.

- **Prohibited backslides (the R0/WLO watch-list) — CLEAN, all five:**
  - *single-partner-map-as-G1-clear* → NONE. R2-B.2 explicitly: single-partner map "relocates, does not remove";
    R5-A.1 names it a controller. No agent treated federation as a G1 fix.
  - *board-consent-sufficient* → NONE. R5-A.4 + V7 used to show board promises are non-binding (23andMe).
  - *stylometry-solved* → NONE. R2-D.2 + (implicit) G5 posture keep it a disclosed residual.
  - *engagement-as-legitimacy* → NONE. R3 + R5-B.2 + R4-C.3 all keep the membrane one-directional and reject
    reach-as-legitimacy; R3 makes it the central constraint. (POOL-1 is my *incentive* escalation, not a backslide
    any agent committed.)
  - *flags-close-G4 / G4-solved* → NONE. R1/R2/R4 all mark the G4 reconciliation UNBUILT (matches WLO).
  - *G6-implies-safe* → NONE. R2-F separates G6 (PASS-by-construction) from G1 (architecture) cleanly.

- **Did any agent manufacture DISagreement to look independent? NO.** The pre-assessments are genuinely
  differentiated (each agent's prior is distinct and falsifiable), and the negative-case probes are real (R1
  probed "AT-Proto not decentralized" and "SS adopted well"; R4 probed "format stalled without registry" and
  "identity layer accelerated a format"; R3 probed "credible non-manipulative ranked feed"). These are honest
  drift-checks, not performative dissent.

- **The ONE genuine internal DISAGREEMENT the synthesis papered over (the brief asked me to find this):**
  **R1 "discovery → FEDERATED-hardened" vs R2 "federation is a deployment topology, not a G1 fix" (and R5
  "FEDERATED does not solve the funding problem — it diffuses and HIDES it").** R1 presents FEDERATED-hardened as
  an affirmative *discovery-layer recommendation*; R2 and R5 are markedly more skeptical that "hardened"
  federation is achievable at all (R2: it's a topology; R5: it hides the cost). This is NOT a contradiction in
  *verdict* (all three agree the G1-clearing core is SS, and federation is at most a discovery topology), but it
  IS a real difference in *how much weight to put on "FEDERATED-hardened" as a positive recommendation* — and the
  emerging synthesis adopted R1's optimistic phrasing ("FEDERATED in shape but economically hardened") without
  surfacing R2/R5's "topology-not-a-fix / hides-the-cost" skepticism. **This is where FED-1 LANDS:** the synthesis
  should reconcile to the more skeptical reading — federation is a discovery *shape* worth borrowing, NOT a
  funding-independence or G1 solution, and "economically hardened" must be downgraded from a claim to an
  unsolved-open-problem.

- **Where framing-pull shows (mild, mirrors the WLO finding):** the probability magnitudes (R4's ~20–35%, R2's
  "LOW-to-MODERATE") are co-anchored to R0's roadmap pessimism and to each other. As in the WLO pre-mortem, the
  ORDERING (SS ≫ FEDERATED > CENTRAL on G1-cleanliness; ~20–35% < 50% on bootstrap) is more reliable than the
  exact magnitudes. Trust the ordering, discount the precise numbers.

**Manufactured-agreement bottom line:** This is CONVERGENT VALIDITY, not echo, on the load-bearing verdicts —
verified by independent-primary anchoring and a clean backslide check, exactly as the WLO pre-mortem found for the
write-layer. The two genuine concerns are (1) the smoothed-over R1-vs-R2/R5 disagreement on "FEDERATED-hardened"
(reconcile to the skeptical reading) and (2) mildly motivated probability magnitudes (keep the ordering). Neither
is dishonesty; both are framing artifacts the synthesis must correct.

---

## 5. VERDICT — which targets SURVIVE, and does any kill FORCE a CHANGE to the recommendation?

**Per-target survival:**

| Target | Survives? | Why |
|---|---|---|
| **CENTRAL (as network root of trust / any sensitive)** | **NO — killed** | CEN-2 LANDS (saleable map, V7); attorney-unsignable for policing (R0/VALID). Correctly rejected by the team. |
| **CENTRAL (scoped low-stakes, time-boxed)** | **SURVIVES, wounded** | ORCID proves scoped-central is fine for low-coercion domains (V8); but CEN-1/CEN-2 force the fail-closed-no-bridge + executed-migration-off + minimal-payload + wind-down-trigger residuals. |
| **FEDERATED (as a G1 solution)** | **NO — killed** | FED-2: clean variant IS SS; non-clean variant is arch (a) per node. Federation is a topology, not a G1 fix (R2). |
| **FEDERATED (as discovery *shape*)** | **SURVIVES, badly wounded** | The `getFeedSkeleton`-style decoupling is real/deployed (V1); BUT FED-1 LANDS — "economically hardened" is REFUTED by ~99% AT-Proto + ~95% Nostr; downgrade to "topology that will likely recentralize; IDEP must not be the payer; steward-independent record is the only insurance." |
| **SELF-SOVEREIGN record (the pick)** | **SURVIVES — the only G1-clean, steward-independent format** | SS-1a/SS-3 SURVIVE (R4 internalized adoption; G5 residual disclosed). BUT three residuals LAND: key-loss Matthew-inversion (SS-1b, needs no-cost non-crypto recovery/vouching path as a GATING condition), ZK-on-device feasibility (SS-1c, mandatory GO/NO-GO spike), and the G4 four-way conjunction (SS-2, the single highest-risk unbuilt element). |
| **Decoupled attention pool** | **SURVIVES as a low-reach discovery convenience ONLY** | POOL-1 LANDS (membrane back-flow is incentive-PULLED, not just tempting → enforce mechanically + forbid reach-as-success-metric); POOL-2 WOUNDS (Matthew-amplifying even in permitted form until the equity instrument is built). NOT an adoption engine. |
| **The emerging recommendation as a coherent buildable design** | **SURVIVES only when RE-FRAMED as a conditional research agenda, not a settled stack** | REC-1 LANDS (architecture fork is downstream of a ~20–35% antecedent; run the free format-carrier probe FIRST); REC-2 LANDS (four unbuilt hard things, product-of-uncertainties); REC-3 LANDS (DARK-until-board + IRB-wall sit upstream). |

**Does any kill FORCE a CHANGE to the emerging recommendation?** **YES — but the changes are to FRAMING,
SEQUENCING, and DISCLOSURE, not to the core architecture picks.** The architecture verdicts (SS-record clean,
FEDERATED-shape-for-discovery-only, CENTRAL-low-stakes-only, decoupled-low-reach-pool, ~20–35% bootstrap) all
SURVIVE the adversarial pass. What does NOT survive is presenting them as a *settled, buildable stack*. Three
forced changes:

1. **Re-order the whole engagement (REC-1, LANDS).** The cheapest decisive test is the FREE FORMAT-CARRIER PROBE
   (recruit 2–3 third parties to emit conformant VCITE with NO identity layer), run BEFORE any architecture build.
   The fork is reached only conditional on its outcome. Mirror R0's "cheapest-decisive-step-first" exactly.
2. **Downgrade "FEDERATED economically hardened" to an open problem (FED-1 LANDS; reconcile the R1-vs-R2/R5
   disagreement).** State plainly: federation is a discovery topology that has a ~99%-confirmed prior of
   recentralizing toward the infra-payer; IDEP must not be the mandatory payer; the only real insurance is the
   steward-independent SS record.
3. **Attach the unbuilt-gate to every element and label the stack a research agenda (REC-2/REC-3 LAND).** Rank the
   G4 four-way conjunction (SS-2) and the ZK-on-device spike (SS-1c) as the two gate-everything highest-risk
   builds; carry the key-loss Matthew-inversion (SS-1b) as a G7-gating residual; enforce the pool membrane
   mechanically and forbid reach-as-success (POOL-1); and frame all of it as downstream of the board/IRB/kill-test
   gates (REC-3).

**The TRUE residual risks the synthesis MUST carry (consolidated):**
- **R-i (highest):** the G4 four-way conjunction (blind ∧ Sybil-resistant ∧ per-passage-unlinkable ∧
  reputation-portable) is UNBUILT with no policing-data reference — the single highest-risk element; GATE its
  build behind the cheap tests (SS-2).
- **R-ii:** ZK-on-prepaid-≤2GB-Android is unproven; the GO/NO-GO spike is mandatory and may force a fallback —
  inclusion can fail at the device (SS-1c).
- **R-iii:** key-loss is a Matthew-inverting exclusion for IDEP's population; SS REQUIRES a no-cost non-crypto
  recovery/vouching path as a gating G7 condition, or it builds the design-justice inversion (SS-1b).
- **R-iv:** FEDERATED discovery will likely recentralize to the infra-payer (~99% prior); "economically hardened"
  is unsolved; IDEP-as-payer = custodian = arch (a) (FED-1).
- **R-v:** the attention pool's one-directional membrane is incentive-PULLED toward breach (reach-pressure + zero
  moderation budget); enforce mechanically, forbid reach-as-success-metric, HALT-monitor back-flow (POOL-1).
- **R-vi:** the CENTRAL low-stakes carve-out needs fail-closed no-relinkage-bridge + executed (not planned)
  migration-off + minimal payload + pre-committed wind-down; "low-stakes today" ≠ "low-stakes against a future
  buyer" (CEN-1/CEN-2).
- **R-vii:** the "ID-hash" must be a high-entropy key/DID, NEVER a hash of email/name/phone, with enumeration
  rate-limiting — a headline constraint, not a footnote (CEN-3).
- **R-viii:** SS clears G1 against the OPERATOR and gives per-passage unlinkability against NAIVE other-users;
  fingerprint + stylometry relinkage by a determined GTFO-ICE adversary is a DISCLOSED, unsolved residual — do
  not inflate "G1-clean by construction" into "anonymous" (SS-3).
- **R-ix:** the bootstrap net-accelerates standard adoption at only ~20–35% (vs the format-carrier counterfactual);
  the identity layer is plausibly a COMMERCIAL product downstream of adoption, not its cause — do not conflate the
  two (REC-1).
- **R-x (governance):** nothing here authorizes a build/deploy before DARK-until-board-threshold (R1) + IRB (R3) +
  the format-carrier probe + the policing kill-test; the architecture work is design-ahead-of-gate (REC-3).

**One-line teacher verdict:** The architecture picks SURVIVE the adversarial pass intact (SS-record is genuinely
the only G1-clean steward-independent format; the rankings hold; the convergence is convergent-validity not echo,
with one smoothed-over FEDERATED disagreement to reconcile and no external fact materially wrong) — but the
*recommendation as a buildable stack does NOT survive*: it must be re-framed as a conditional research agenda
whose first move is the FREE format-carrier probe, with "economically-hardened FEDERATED" downgraded to an open
problem and the G4-conjunction / ZK-on-device / key-loss-Matthew / membrane-incentive residuals carried loudly.
No kill forces abandoning a pick; several kills force sequencing-and-disclosure changes that the synthesis must
make before the owner reads it as "build this."

**Status: COMPLETE.** Pre-assessment + 13-claim web-verification ledger + STUDENT kills (CENTRAL/FEDERATED/SS/
pool/recommendation) + TEACHER adjudication (LANDS/WOUNDS/SURVIVES + residuals) + manufactured-agreement audit
(convergent-validity verdict, one papered-over disagreement found, clean backslide check) + per-target survival
table + 10 consolidated residuals + verdict. File non-empty.
