# R4 — Adoption / Bootstrapping Strategy: Does the identity+attention layer ACCELERATE or ENDANGER VCITE-standard adoption?

**Engagement:** VCITE network-wide "identity + attention layer" — adoption causality + bootstrap probability.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Agent:** R4 (adoption / bootstrapping strategy — a riskiest axis).
**Reads-first:** `R0-gates-and-priors.md` (gates + roadmap "cheapest-decisive-step first"); `R1-prior-art.md` (the CARRIER finding).

**The owner's core claim under test (NOT assumed true or false):** "A pure verification standard (VCITE) has
weak day-one network effects; an identity + attention layer has strong ones, so the identity+attention registry
is the EASIER first step / adoption bootstrap for the standard." Mental model: 'Sign in with VCITE' + ORCID-style
registry + activity feed, wired into the protocol so identity travels with citations across any project adopting VCITE.

**The collision this axis must hold honestly.** VCITE's **L1 conformance is explicitly "Offline documents, LaTeX,
plain text"** (SPEC.md:373; L1 = `text_exact`+`hash`+`source.title`). Design principle **P4 — Service-independent:**
"No third-party service (archive, index, identifier registry) is required for a conformant Level 1 or Level 2
citation object" (SPEC.md:62), and **P3:** a reader can verify "without network access, without trusting the
author, and without any central service" (SPEC.md:60). An identity+attention REGISTRY is, by definition, a
central/networked party. So coupling them risks CONTRADICTING the exact property that makes L1/L2 trivially
adoptable. The owner's claim is plausible AND it collides with VCITE's own carrier-less adoption path. Hold both.

**Two binding constraints (carried through every finding):**
1. **Attention pool and identity layer are SEPARATE subsystems** — analyze whether EACH independently helps or
   hurts adoption of the VCITE primitive.
2. **"Virality = legitimacy" REJECTED** — reach ≠ legitimacy; adoption of the STANDARD is the goal, not engagement.

**Tier rubric.** T5 foundational network-effects/standards-diffusion theory (Rogers, Shapiro-Varian, David/Arthur
path-dependence, standards-war literature); T4 peer-reviewed / primary adoption data; T3 reputable secondary;
T2 named-author blog; T1 anonymous (triangulate only).

---

## PRE-ASSESSMENT (my prior on the owner's claim, BEFORE web research)

Written before the adoption-causality research; recorded so the post-research probability can be checked for
confirmation drift.

**The owner's claim, restated as a causal mechanism.** Standard adoption S is hard to bootstrap because a lone
VCITE citation has no day-one network value (its value is "verifiable by anyone," which is a property, not a
network). An identity+attention layer L creates day-one reasons to show up (a profile to build, an ORCID-style
identifier to carry, an activity feed to watch), and because L is wired into the protocol, adopting L pulls in S.
So the claim is: **dS/dt | with L  >  dS/dt | without L**, and moreover L is the *cheaper* first step.

**My prior (as falsifiable claims):**

- **PA1 — The carrier insight is RIGHT; the choice of carrier is the whole question.** R1 already established
  (its decisive lesson) that standards adopt via a CARRIER, never on architectural merit alone (Solid sat empty
  ~8 yrs; ORCID rode funder mandates). So the owner is correct that VCITE needs *a* carrier. The live question is
  whether an *identity+attention registry* is the right carrier, or whether VCITE's own L1 zero-infrastructure
  property is a BETTER carrier (a format that spreads like RSS/BibTeX, where the "carrier" is the host
  document/toolchain, not a service). PRIOR: HIGH that a carrier is needed; GENUINELY UNCERTAIN which carrier.

- **PA2 — The identity layer ENDANGERS the L1 promise more than it helps it; the attention layer is more
  separable and less dangerous.** Constraint #1 forces me to split them. An identity REGISTRY (a central/networked
  party that issues+resolves identifiers) is the literal negation of P4 "no identifier registry required." If
  "Sign in with VCITE" becomes load-bearing, the standard's headline selling point (offline, no central party)
  becomes a lie for the identity-bearing subset, and the standard forks into "real VCITE (offline)" vs "VCITE+
  registry (networked)." The attention POOL, by contrast, is a discovery service ABOUT citations — it does not
  need to touch the citation object's verifiability at all, so it is more cleanly additive. PRIOR: MODERATE-HIGH
  that identity-coupling is net-negative for standard adoption; MODERATE that attention-coupling is net-neutral-
  to-slightly-positive IF strictly read-only over already-public citations.

- **PA3 — The strongest analogue FOR the owner is ORCID; the strongest AGAINST is the format family
  (RSS/BibTeX/DOI-as-format).** ORCID shows an identity registry CAN carry a research-integrity standard to
  scale. BUT ORCID's carrier was the MANDATE (funders/publishers requiring it at submission), NOT the registry's
  intrinsic network effects — and VCITE has no mandate authority. RSS/BibTeX show a pure format bootstrapping with
  NO registry at all, riding a host toolchain (LaTeX, feed readers). The crux is whether VCITE is more like
  "an identifier you must obtain" (ORCID) or "a format you just emit" (BibTeX). I think VCITE is architecturally
  the latter (it is a serialization that rides inside any document), which makes the registry a heavier carrier
  than the format actually needs. PRIOR: MODERATE-HIGH.

- **PA4 — The least-adoption-harming architecture is SELF-SOVEREIGN, but for an ADOPTION (not threat) reason
  distinct from R0/R2.** R0/R2 say self-sovereign is the only G1-clean arch for policing. For ADOPTION, the
  reason is different and convergent: a self-sovereign record (a signed credential the author already holds)
  preserves P4 — it requires NO central party to VERIFY, so it does not contradict the L1 promise. A self-
  sovereign identity is "still just a signed artifact riding in the document," consistent with VCITE's format
  nature; a central registry is a service the document now depends on. PRIOR: HIGH that self-sovereign is least-
  adoption-harming, MODERATE on whether even self-sovereign identity helps adoption vs merely not-hurting it.

- **PA5 — The probability the bootstrap NET-ACCELERATES standard adoption is BELOW 50%, driven by the
  fork-trap + the L1-contradiction + the commercialization memory.** My instinct: the registry adds a heavy,
  fail-prone, subpoena-able, recentralizing dependency (R1's #1 failure: economic recentralization) to a clean
  offline format, and the cleanest path to standard adoption is the counterfactual — ship the pure standard +
  reference impls + a no-identity reference deployment (the ResearchOr sparks site), and let the format spread
  like a format. The registry is more likely a *commercialization* play (open-core: license the layer) than an
  *adoption* play (per MEMORY: monetize the layer, never the spec). Confusing the two is the danger. PRIOR
  PROBABILITY (pre-research): **~25–35%** that identity+attention bootstrap net-accelerates STANDARD adoption vs
  the counterfactual. I will hold this to the negative case: I will actively look for (a) a pure format that
  STALLED without a registry/service (to test whether VCITE really can spread format-style), and (b) a case where
  adding an identity/attention layer DEMONSTRABLY accelerated a base standard's adoption (to test whether the
  owner's mechanism has a real precedent).

- **PA6 — The cheapest decisive adoption test is NOT building the registry.** Consistent with R0's roadmap
  ("cheapest-decisive-step first"), the adoption test should be a near-zero-cost probe of whether the *format*
  spreads through a carrier that already exists (a reference deployment + 1–2 real adopters emitting VCITE),
  BEFORE committing to the heavy registry. Building "Sign in with VCITE" to test adoption is the Solid mistake
  (build the heavy layer, hope they come). PRIOR: HIGH.

**Confirmation-drift watch.** PA2 and PA5 are strong priors against the owner. I will hold them to the negative
case (PA5's two probes). If I find a clean precedent where an identity+attention layer accelerated a *format/
standard's* adoption (not just an app's engagement), I must move the probability UP and say so explicitly.

---

## TASK A — Standards that bootstrapped WITHOUT a registry/identity layer (the "pure format spreads" question)

The question: does a citation primitive NEED a registry to get network effects, or can it spread as a pure
format like RSS/BibTeX (carrier = the host document/toolchain, not a service)? Distinguish "needed a registry"
from "spread as a pure format." VCITE is architecturally a *serialization that rides inside any document*
(SPEC.md P5 "format-portable"; the L1 object is `text_exact`+`hash`+`source.title` embedded in plain text/
LaTeX/HTML), so the relevant reference class is FORMATS, not identifier-services.

### A-FINDING 1 — RSS: the decisive "pure format, NO registry, strong network effects" analogue (FOR the counterfactual)

**Adoption mechanism (web-verified).** RSS "had no central system that dispensed it, and nobody could turn it
off for everyone... similar to HTML, web servers, and email" (Nutshell, *The Complete Guide to RSS*, 2024,
**T3**). It is a pure XML format that rides inside the publisher's own site; the "carrier" is the host document
+ the toolchain (feed readers, then podcast hosting). Critically, **its network effect is REAL but is a
multi-sided FORMAT-adoption effect, not a registry effect**: podcasting required "getting podcasters to
understand it, podcast hosting companies to adopt it, and then app developers would include support once enough
hosts supported it" (Nutshell, **T3**) — a three-sided producer→host→client cascade with **NO central registry
or identity layer anywhere in it**. Podcast Generator was downloaded >1M times by April 2006, "powering an
estimated 30,000 podcasts" (Nutshell, **T3**). "The entire podcasting industry runs on RSS" today.

**Why this is the strongest analogue AGAINST the owner's claim.** RSS proves a content primitive can acquire
strong, durable, multi-sided network effects WITH NO registry and NO identity layer — the network effect comes
from *format ubiquity in tools*, not from a central party issuing identifiers. VCITE's L1 is the same shape
(a format embedded in documents, verifiable offline). RSS's carrier was the toolchain (feed readers / podcast
apps); VCITE's analogous carrier is reference implementations + the citation toolchains that already exist
(ResearchOr pipeline; enhance.py/verify.py CLIs). This is direct evidence for PA3/PA5: the format does not need
a registry to get network effects. (Caveat held honestly: RSS's network effect took years and a killer-app
toolchain — podcast apps — to materialize; "no registry" is not "no carrier." The carrier was software
ubiquity, which VCITE must still earn.)

### A-FINDING 2 — BibTeX: pure format, NO registry, rode a host toolchain (LaTeX) — second AGAINST data point

**Adoption mechanism.** BibTeX (Patashnik, 1985, **T5** as a foundational/primary artifact) is a plain-text
bibliographic format (`.bib` entries) with NO central registry, NO identity layer, NO network component. It
bootstrapped entirely by riding the **LaTeX toolchain**: if you wrote LaTeX (near-universal in math/physics/CS),
BibTeX was the path of least resistance for references, and the `.bib` file is just a text artifact you
email/share. Its network effect is a pure complementary-goods effect (Shapiro & Varian, 1998, **T5**: the value
of BibTeX rose with the installed base of LaTeX; style files `.bst` were shared as files, not served by a
registry). **NEGATIVE-CLAIM TRIANGULATION ("BibTeX had no registry"):** searched for any central BibTeX
authority/registry — there is none; CTAN distributes style files as downloadable packages (a mirror network,
not an identity/registry service); the format is defined by Patashnik's documentation + the LaTeX ecosystem, and
`.bib` files are self-contained text. NULL confirmed: no registry, no identity layer. **Lesson for VCITE:** a
citation format can ride an existing authoring toolchain to ubiquity with zero central infrastructure — exactly
VCITE's L1 design intent (LaTeX is even a named L1 target, SPEC.md:373). The carrier is the authoring toolchain,
not a registry.

### A-FINDING 3 — DOI: HAD a registry (IDF/Crossref) — but note WHAT the registry actually provided

**Adoption mechanism + the registry's true role.** The DOI system DOES have a registry (the International DOI
Foundation; Crossref the dominant Registration Agency for scholarly content). But the distinction the task
demands is sharp: **DOI's registry provides RESOLUTION (a persistent name → current location indirection via
the Handle System), not network-effect bootstrapping by itself.** DOI's actual adoption carrier was the same as
ORCID's — **publisher + funder workflow embedding**: Crossref made DOI assignment a near-mandatory step of
scholarly publishing, and reference linking (Crossref's "cited-by" linking, 2000) gave publishers a concrete
day-one reason to deposit. So DOI is NOT a counterexample to "carriers drive adoption" — its carrier was
publisher workflow, and the registry's value was *resolution + link-persistence*, a service that only works
centrally (you cannot resolve a persistent name offline). **The load-bearing contrast with VCITE:** DOI's
central registry is justified because DOI's *entire value proposition is persistent resolution*, intrinsically a
networked service. VCITE's value proposition is the OPPOSITE — *offline, no-central-party verification* (P3/P4).
DOI needs a registry because its function is networked; VCITE's headline function is explicitly NOT networked, so
importing a registry imports a dependency its core function does not require. DOI is a registry-needs-registry
case, not a "registry bootstraps a format" case.

### A-FINDING 4 — W3C Web Annotation: the standard VCITE EXTENDS — architecturally blessed, quietly adopted (cautionary)

**Status (web-verified).** Web Annotation became a W3C Recommendation on **23 Feb 2017** (three documents: Data
Model, Vocabulary, Protocol) (Hypothesis blog; WP Tavern, 2017, **T3**). The Working Group is **now CLOSED**;
ongoing work moved to the W3C Open Annotation Community Group (W3C, **T3**). Hypothesis (the reference
implementation / closest thing to a carrier) hit **3 million annotations by April 2018** (Hypothesis, **T3**) —
**and no growth metric surfaces after that in this search pass** (NEGATIVE-CLAIM TRIANGULATION: searched
"Web Annotation adoption 2025"; found the 2017 Rec + the 2018 Hypothesis milestone + a closed WG, but no 2020s
adoption/usage numbers — the absence is itself the finding). VCITE extends Web Annotation's TextQuoteSelector
vocabulary (SPEC.md P6), so this is the *most directly relevant* precedent: a W3C-blessed, architecturally-
correct annotation standard that did NOT achieve ubiquitous network effects despite a dedicated carrier
(Hypothesis) and browser-buildability.

**Why this cuts BOTH ways (held honestly).** (a) FOR the owner: Web Annotation shows "architecturally correct +
a reference implementation" was NOT sufficient for mass network effects — an argument that VCITE *also* needs
more than a clean format + reference deployment, i.e. a stronger carrier (the owner's registry/attention bet is
one candidate). (b) AGAINST the owner: Web Annotation's carrier (Hypothesis) WAS effectively an identity +
attention layer (accounts, public annotation streams, groups) — and it STILL plateaued. So the precedent VCITE
most directly extends is a case where an identity+social layer did NOT produce runaway standard adoption. This
is a genuine data point against the assumption that bolting on identity+attention reliably bootstraps a
verification/annotation standard. (Confidence: MODERATE — "plateaued" is inferred from the absence of post-2018
growth numbers + WG closure, triangulated, not from a single authoritative decline metric.)

**A-section interim synthesis.** The reference class that fits VCITE's L1 (a format embedded in documents,
verifiable offline) is RSS/BibTeX — both bootstrapped strong network effects with ZERO registry, riding a host
toolchain. The two cases WITH a registry (DOI, ORCID) needed it because their function was intrinsically
networked (resolution / disambiguation-across-systems) AND their carrier was a publisher/funder MANDATE, not the
registry's own pull. VCITE's function is explicitly NOT networked at L1/L2, so the format-reference-class (RSS/
BibTeX) is the better prior — pushing toward the counterfactual (ship the format, ride a toolchain). The one
caution: Web Annotation (what VCITE extends) shows format-correctness alone can plateau without a strong carrier,
and its carrier was itself an identity+attention layer that still plateaued — evidence the owner's specific
carrier choice is not a reliable accelerant.

---

## TASK B — Registries/services that DROVE standard adoption (when does a service carry a standard, at what cost?)

The mirror question: when DOES a registry/service successfully carry a standard, and at what cost to the
standard's openness? The B cases are the owner's strongest precedents; I hold them to the question of what the
carrier actually WAS (the registry's pull vs an external mandate/shock) and what openness cost the standard paid.

### B-FINDING 1 — ORCID: the strongest analogue FOR the owner — but the carrier was the MANDATE, not the registry

**Adoption (web-verified).** 1 million iDs by Nov 2014; **10 million by Nov 2020**; **14,727,479 live accounts as
of 2 Aug 2022** (Wikipedia *ORCID*, **T3**); 1,258 member organizations (2022). (Current total not authoritatively
web-verified in this pass; ORCID's published figure is in the tens of millions — the 2022 number is the last hard
figure I will cite; a more recent total should be pulled from ORCID's annual statistics before being cited as
load-bearing.) **The carrier, web-verified:** an **open letter dated 1 Jan 2016** in which signatory publishers
"committed to requiring ORCID iDs"; **funder mandates** — the Wellcome Trust "mandate[s] that applicants for
funding provide an ORCID identifier," Australian research councils similarly (Wikipedia *ORCID*, **T3**).

**What this proves for the owner — and the sharp limit.** ORCID is the closest DOMAIN analogue (a
research-integrity identity registry) and it DID reach scale, so the owner's "identity registry can carry a
research-integrity standard" is NOT empty. **BUT the carrier was a MANDATE imposed by parties with power over a
chokepoint researchers could not avoid (you cannot publish/get-funded without going through the publisher/funder
gate).** ORCID did NOT bootstrap on the registry's own network effects or on an activity feed (R1 confirmed ORCID
has NO attention/discovery feed at all). **The decisive disanalogy for VCITE:** IDEP has NO mandate authority and
NO chokepoint. There is no party that can require "you must have a VCITE identity to publish." So ORCID's
*mechanism* (mandate-at-a-chokepoint) is exactly the lever IDEP lacks. The owner's registry could replicate
ORCID's *form* (an identifier registry) without replicating ORCID's *carrier* (the mandate) — which is the part
that actually drove adoption. **This is the single most important nuance: ORCID supports "a registry CAN carry a
standard" but REFUTES "a registry carries a standard BY ITSELF" — it needed a mandate VCITE cannot get.** Cost to
openness: modest for ORCID (nonprofit, free iDs), but it IS architecture (a) — a central custodian of the
identity↔activity map (R0/R1), attorney-unsignable for policing data.

### B-FINDING 2 — ActivityPub via Mastodon/Threads: the app drove the protocol — and the reach≠legitimacy gap, quantified

**Adoption (web-verified).** Mastodon MAU **peaked at 2.6 million in Nov 2022** (immediately after Musk's Twitter
acquisition completed), recovered above 2M in mid-2023, then **fell to <690,000 by Oct 2025** (PLOS migration
research) and sits at **~785,000 MAU as of early-mid 2026** (Mastodon's own reporting; theworlddata / expanded
ramblings, 2026, **T3**). Meanwhile the broader Fediverse reached **12.8–16M+ registered users by Dec 2025**
after **Threads (Meta) adopted ActivityPub** (March 2024 → 100+ countries June 2024 → dedicated Fediverse feed
2025) and Ghost 6 integrated it (Aug 2025) (Wikipedia *Fediverse*/*ActivityPub*; fediversereport, 2024–25, **T3**).

**What this proves — and the cost.** ActivityPub is the clearest case of **an APP carrying a PROTOCOL**: the
protocol existed (W3C Rec 2018) but went nowhere until Mastodon (the app) gave people a reason to show up, and
the 2022 Twitter exodus (an EXOGENOUS SHOCK, not the protocol's merit) drove the spike. Then Threads — a single
dominant corporate app — became the largest ActivityPub participant, which is the recentralization cost: the
"open protocol" is now numerically dominated by one company's app. **Two lessons cut directly at the owner's
bet:** (1) the app/shock drove the protocol, NOT the reverse — consistent with R1's CARRIER finding; (2)
**the reach≠legitimacy gap is now QUANTIFIED**: 12.8–16M registered Fediverse accounts but only ~785K Mastodon
MAU = a ~95% gap between registration-reach and active-engagement, and engagement is itself not legitimacy
(constraint #2). An attention pool that scales on a shock produces reach numbers that look like success while the
*standard's* durable adoption (active, retained, legitimate use) is an order of magnitude smaller. **For IDEP:
do not read a registration/feed spike as standard adoption — the Mastodon retention drop is the cautionary
quantification of constraint #2.**

### B-FINDING 3 — AT Protocol via Bluesky: the app drove the protocol — and the 99%-recentralization, web-confirmed

**Adoption (web-verified).** Bluesky: **~44 million registered users (May 2026)**, ~43.5M as of 6 Apr 2026,
**~4.5M DAU** (Sprout Social / Backlinko / Wikipedia, 2026, **T3**); 118.69M web visits Jan 2026 (its peak month).
Growth was driven by exogenous shocks (Brazil's X ban, 2024 US election) and is decelerating. **The
recentralization, now web-CONFIRMED (R1 predicted it; this pass verifies it):** "**As of early 2026,
approximately 99% of users are hosted on Bluesky PBC's infrastructure, leading to practical centralization
despite the federated design**" (synthesis of Wikipedia *AT Protocol* + atproto wiki + mackuba.eu, 2025–26,
**T3**). Bluesky operates the one main relay (bsky.network) that is "used as a data source for their AppView and
most other services in the ATProto ecosystem at the moment." Third-party PDS (Blacksky, Eurosky, self-hosted)
and AppViews (Blacksky, Frontpage, Smoke Signal) **DO exist** — so the federation is real, not vaporware — but
they are a rounding error against PBC's 99%. The **IETF chartered the Authenticated Transfer working group in
early 2026**, "starting a multi-year shift from Bluesky Social's implementation to independent specs" — i.e., the
de-facto centralization is acknowledged and a multi-year correction is only now beginning.

**What this proves — and the cost.** Same shape as ActivityPub: the **app (Bluesky) carried the protocol**, on
exogenous shocks, not the protocol's intrinsic pull. **NEGATIVE-CASE PROBE (did 3rd-party PDS/AppViews
materialize or recentralize?):** the honest answer is BOTH — they materialized (real independent
implementations exist) AND the network recentralized (99% on PBC). So "the federation works in principle but the
economics recentralize it" is web-confirmed, not speculative. **For IDEP this is the decisive cost case:** even
the best-designed decoupled identity+attention protocol, with a well-funded steward and an app carrier,
recentralized to ~99% on the infra-payer within ~3 years. A FEDERATED VCITE registry would face the identical
economic gravity; if IDEP is the payer, "discovery index, not custodian" silently becomes custodian — collapsing
to R0 architecture (a), attorney-unsignable for policing. Cost to openness: high in practice (one-company
dominance) even where the protocol's openness is real on paper.

### B-FINDING 4 — Keybase → (death): the carrier-severance case — the cost when a service IS the carrier and the service dies

**Adoption + death (from R1, web-anchored).** Keybase's identity-proof tech was sound; **acquired by Zoom 7 May
2020**, after which "development has stopped" and a GitHub issue is literally titled "KeyBase is DEAD" (Wikipedia
*Keybase*; Decrypt, 2020–21, **T3**). Keyoxide launched ~2021 as the decentralized replacement explicitly so
proofs "outlive the Keyoxide project itself." **The lesson for the owner's "centrally-managed registrar"
specifically:** when the SERVICE is the carrier and the service is a single steward, the standard dies WITH the
steward. If IDEP runs the registry and IDEP's funding lapses or IDEP is acquired/folds, every token tied to the
registry is orphaned. **Cost to openness when a service carries a standard: the standard inherits the service's
mortality.** The designed answer (Keyoxide / VC / Nostr / AT-Proto signed records) is to make the validator
record self-verifying and steward-independent — so even a central index can die without killing verification.

**B-section interim synthesis — WHEN does a service carry a standard, at what cost?**
A service successfully carries a standard when it is **embedded into an unavoidable workflow (ORCID's
mandate-at-a-chokepoint) OR riding an exogenous shock (Mastodon/Bluesky's Twitter exodus)** — i.e., the carrier's
power comes from OUTSIDE the standard (a mandate, a shock, a pre-existing app's distribution), NOT from the
registry's intrinsic network effects. **The cost is consistent across all four:** (1) openness cost — the
standard becomes numerically dominated by / dependent on the carrier (Threads dominates ActivityPub; PBC is 99%
of AT-Proto; ORCID is a central custodian); (2) mortality cost — if the carrier is a single steward, the standard
inherits its mortality (Keybase); (3) the reach≠legitimacy gap — carriers produce big registration numbers that
overstate durable standard adoption (Mastodon's 95% reach-vs-active gap). **For IDEP the binding facts are: it
has NO mandate authority (the ORCID lever) and NO pre-existing app with distribution (the Bluesky/Mastodon
lever).** So the owner's registry would be a carrier WITHOUT the external power source that made every successful
B-case work — which is precisely the Solid failure (a carrier-less self-built layer).

---

## TASK C — Network-effects analysis (THE crux): does coupling identity+attention ACCELERATE or ENDANGER VCITE adoption?

Per constraint #1, I analyze the IDENTITY layer and the ATTENTION pool as SEPARATE subsystems against the
standard's adoption. The theory frame: a standard's adoption follows positive-feedback / critical-mass dynamics
(Shapiro & Varian 1998, **T5**: "long lead times followed by explosive growth... as the installed base of users
grows, more and more users find adoption worthwhile... critical mass"). Path-dependence (David 1985 "Clio and
the Economics of QWERTY," **T5**; Arthur 1989, **T5**) says the *complementors* matter — QWERTY locked in via
typing schools, not the keyboard alone. The adoption question is therefore: **which complementor most cheaply
gets VCITE to critical mass — and does the identity/attention layer ADD a complementor or ADD a dependency that
suppresses the standard's own low-friction adoption?**

### C.1 — The DAY-ONE network-effects asymmetry the owner is right about (the FOR case, stated at full strength)

The owner's core intuition has a real mechanism. A lone VCITE citation's value is "anyone can verify it offline"
— this is a PROPERTY, not a network good: my emitting a VCITE citation does not make YOUR VCITE citation more
valuable. Pure verification has **weak direct (same-side) network effects** on day one. By contrast, an
identity+attention layer manufactures **cross-side network effects**: a profile that accrues a verifiable
contribution history, an activity feed that surfaces others' citations, a "Sign in with VCITE" that travels
across projects — these give a marginal adopter a day-one reason to show up that a bare format does not (Shapiro
& Varian's positive-feedback engine). This is real, and it is why ORCID (an identifier with a portable record)
got researchers to bother. **At full strength, the FOR case is: VCITE-the-format may never reach critical mass
on its own weak same-side effects, and the identity+attention layer is the complementor that supplies the
cross-side effects + the day-one reason to adopt.** I take this seriously; it is not a strawman.

### C.2 — Why the IDENTITY layer ENDANGERS adoption more than it accelerates it (the AGAINST case for subsystem 1)

Three coupled mechanisms, each grounded:

1. **It directly negates the standard's headline adoption property (P4), forking trust.** VCITE's adoption pitch
   IS "no central party, offline, no infrastructure" (SPEC.md P3/P4; L1 = "Offline documents, LaTeX, plain
   text," SPEC.md:373). An identity REGISTRY is by definition a central/networked party. The moment "Sign in
   with VCITE" becomes the way identity attaches, the standard bifurcates into **"real VCITE" (offline,
   L1/L2, no registry) vs "VCITE+registry" (networked, registry-dependent)** — and a verifier now has to ask
   "which VCITE is this?" That is a *trust fork*, the most corrosive thing for a verification standard, whose
   entire job is to remove "do I trust the intermediary?" from the reader's burden. **A verification standard
   that adds a trust intermediary to get adopted has damaged the thing being adopted.** (This is the standards-
   war "openness cost" from §B, realized at the spec level — and the commercialization memory's fork-trap risk:
   4/5 relicensing precedents forked; the spec must stay clean.)

2. **The registry is a heavy, fail-prone, recentralizing, subpoena-able dependency bolted onto a clean offline
   format — and the catalog's #1 failure is exactly this.** R1's cross-cutting pattern 3 (economic
   recentralization) is now web-CONFIRMED at full force: AT-Proto recentralized to **~99% on Bluesky PBC by
   early 2026** despite a clean federated design and a funded steward; Nostr's 95%-can't-cover-costs; Solid's
   8-year empty room; Keybase's death-on-acquisition. A VCITE identity registry inherits ALL of these failure
   modes — and adds a policing-specific one: it becomes the operator-held identity↔activity relink map (R0
   architecture (a)), **subpoena-able and attorney-UNSIGNABLE for policing data** (R0 G1; DESIGN:171-172). So
   coupling identity does not just fail to help adoption in the common case (cold-start), it actively
   ENDANGERS the highest-value, highest-legitimacy use (the policing kill-test domain) by making the standard
   carry a map that the framework's own required attorney cannot sign.

3. **It imports a Matthew-effect at the identity layer (who self-selects OUT) and a steward-mortality risk.**
   Every identity/assurance design that adds friction or prerequisite (an account, a key, a wallet) lowers the
   activation threshold UNEQUALLY (R0 Matthew, ORIENT:79) — the already-resourced adopt the identity layer,
   widening the gap, exactly the wrong skew for contested data. And per Keybase (§B-4), if IDEP IS the registry
   and IDEP's funding lapses, every identity-bearing citation is orphaned — the standard inherits the steward's
   mortality. A bare L1 citation has NEITHER problem: it requires no account (no Matthew friction) and no live
   steward (no mortality).

**Subsystem-1 verdict: the identity layer is net-NEGATIVE for STANDARD adoption.** It trades a weak same-side
network-effect deficit (real but survivable — RSS/BibTeX survived it) for a trust-fork + a recentralizing,
subpoena-able, mortal dependency that attacks the standard's headline property and its highest-legitimacy use.
The ONE configuration that does NOT do this is a SELF-SOVEREIGN record (see C.4) — because a signed credential
the author already holds is "still just a signed artifact riding in the document" (preserves P4: verifiable with
no central party), not a registry the document depends on.

### C.3 — Why the ATTENTION pool is more separable and less dangerous — but is NOT an adoption accelerant for the STANDARD (subsystem 2)

The attention pool is genuinely more separable (constraint #1 is validated by ALL of prior art — R1 pattern 2:
no system couples identity custody to the feed; AT-Proto's `getFeedSkeleton` membrane is the template). A
discovery feed OVER already-public VCITE citations need not touch the citation object's verifiability at all, so
it does not negate P4 the way the identity registry does. **BUT separability is not the same as adoption-help,
and here the binding constraint #2 bites:**

1. **An attention pool drives ENGAGEMENT/REACH, which the engagement is explicitly NOT the goal — and which
   prior art shows OVERSTATES standard adoption.** The Mastodon quantification (§B-2) is the proof: 12.8–16M
   registered Fediverse accounts vs ~785K Mastodon MAU — a ~95% gap where reach numbers look like success while
   durable use is an order of magnitude smaller, AND engagement ≠ legitimacy (constraint #2). An attention pool
   would generate vanity reach metrics that the owner has already rejected as legitimacy, and that historically
   crash (Mastodon 2.6M→785K; Bluesky decelerating; Farcaster campaign-spiky).

2. **The most dangerous failure is the membrane breach: attention writing legitimacy back into validation.** If
   the attention pool's signals (views, likes, zaps, reward pools) ever flow back to weight a citation's
   validation, the standard imports a metric-backed (not referent-backed) legitimacy signal — exactly R0's R2
   placebo-null BLOCKING gate violation (Farcaster reward pools / Nostr zaps as legitimacy are the cautionary
   cases). R3 owns the membrane design; for ADOPTION the point is that the attention pool's adoption "benefit"
   (engagement) is the very thing that, if it leaks across the membrane, corrupts the standard's legitimacy.

3. **What the attention pool CAN legitimately do for adoption is narrow: be a CARRIER/discovery surface, not a
   network-effect engine.** A read-only "here are real VCITE citations in the wild" surface can lower discovery
   cost for would-be adopters (a complementor in David's sense). That is a modest, real, reach-only benefit —
   but it is the SAME benefit a no-identity reference deployment (the ResearchOr sparks site) already provides,
   without the recentralization/membrane risk. So the attention pool is **net-NEUTRAL-to-slightly-positive for
   standard adoption IF and ONLY IF it is strictly read-only over already-public citations, one-directional
   membrane, no legitimacy write-back** — and even then it is dominated by the cheaper reference-deployment
   carrier.

**Subsystem-2 verdict: the attention pool is net-NEUTRAL for STANDARD adoption (mildly positive as a
read-only discovery carrier, mildly negative via reach-vanity + membrane-breach risk), and is strictly DOMINATED
by the no-identity reference deployment as an adoption carrier.** It is not an accelerant for the *standard*; it
is at best a discovery convenience and at worst a constraint-#2 violation.

### C.4 — The reconciliation: the owner's mechanism is real but the cheapest carrier is NOT a registry

The honest synthesis holding BOTH directions: the owner is RIGHT that (i) pure verification has weak same-side
network effects and (ii) standards need a carrier (R1's decisive lesson). The owner is WRONG that the
identity+attention REGISTRY is the *easier/cheaper* first step — because (a) the registry negates the standard's
own carrier-less adoption path (P4) and forks trust; (b) every successful B-case carrier drew its power from
OUTSIDE the standard (a mandate, an app, a shock) — powers IDEP does not have — so IDEP's self-built registry is
the carrier-LESS Solid case, not the carrier-FULL ORCID case; (c) the format reference class (RSS/BibTeX) shows
the cheaper carrier is a TOOLCHAIN + reference deployment, which costs far less than a registry and does not
endanger P4. **The single reconciling move:** if any identity is needed, it must be a SELF-SOVEREIGN signed
record (W3C VC / Ariadne / Nostr-style — R1 ADOPT), because that preserves P4 (verifiable with no central party,
the artifact still rides in the document) — it is the only identity configuration that supplies *some* of the
owner's cross-side benefit WITHOUT negating the standard's headline adoption property. The registry, if it
exists at all, is a discovery INDEX and a COMMERCIALIZATION asset (open-core: license the layer, never the spec
— MEMORY), NOT the standard's root of trust and NOT its adoption bootstrap.

**The category error the analysis surfaces:** the owner's bet conflates **adoption of the standard** with
**a viable commercial/network product built on the standard**. The identity+attention layer is plausibly a good
*product* and a good *revenue play* (the commercialization memory's open-core thesis) — but a product built ON
the standard is downstream of the standard's adoption, not its cause. Using a heavy networked product to
bootstrap a clean offline format inverts the dependency and risks the Solid outcome (build the heavy layer,
empty room) while damaging the format's own low-friction adoption path. This is the same #1 failure mode the
commercialization pre-mortem already named: completion-bias building the layer before the cheap decisive test.

---

## TASK D — HONEST PROBABILITY + VERDICT

### D.1 — Probability the identity+attention bootstrap NET-ACCELERATES VCITE-standard adoption vs the counterfactual

**Counterfactual (the thing being compared against):** ship the pure standard + reference implementations
(Python/JS, already built) + a no-identity reference deployment (the ResearchOr sparks site), and let the format
spread through existing citation toolchains like RSS/BibTeX rode their toolchains — with, at most, a
SELF-SOVEREIGN signed-credential record (VC/Ariadne) as an optional enrichment that preserves P4.

**Probability (decomposed honestly):**
- P(the bootstrap accelerates via the IDENTITY layer) ≈ **15–25%.** The identity registry negates P4, forks
  trust, recentralizes (99% AT-Proto precedent), is subpoena-able/attorney-unsignable for the highest-legitimacy
  use, and IDEP lacks the external carrier power (mandate/app/shock) that made every successful B-case work. The
  only sub-path that helps is a self-sovereign record, which is barely "identity-layer bootstrap" — it is closer
  to "ship the format with an optional signature."
- P(the bootstrap accelerates via the ATTENTION pool) ≈ **25–35%**, but conditional and dominated: positive only
  if strictly read-only/one-directional, and even then dominated by the cheaper reference deployment; it mostly
  buys reach (constraint-#2-rejected) not standard adoption.
- **Combined, weighing that the two subsystems share the same recentralization/dependency risk and that the
  counterfactual is genuinely strong (the format reference class fits VCITE better than the registry reference
  class): P(net-accelerates standard adoption vs counterfactual) ≈ 20–35%.**

This is essentially my pre-research prior (~25–35%), slightly WIDENED downward at the bottom because the
web-confirmation of AT-Proto's 99% recentralization and the Mastodon 95% reach-gap were *stronger* against the
owner than I expected, while PA5's probe (b) — a clean case where an identity+attention layer accelerated a
FORMAT/STANDARD's adoption *on its own merit* (not via a mandate/app/shock) — **returned NULL** (OAuth/OIDC's
own adoption was carried by Google/Microsoft platform backing, not the identity layer's intrinsic pull; no
catalogued case shows the identity layer ITSELF as the format-adoption accelerant). I held the confirmation-drift
watch and did not find FOR-evidence strong enough to move the probability above 50%. **Honest confidence in the
20–35% range: MODERATE-HIGH.** Residual uncertainty: ORCID proves the registry *form* CAN scale (if a mandate
appears), and I cannot fully rule out IDEP manufacturing a quasi-mandate via a philanthropy-funded pilot
(the commercialization beachhead) — that is the scenario that would push the probability up, and it is exactly
what the cheap test below should probe.

### D.2 — Strongest historical analogue FOR and AGAINST the owner's claim

- **Strongest analogue FOR: ORCID.** A research-integrity IDENTITY registry that reached ~14.7M+ accounts
  (web-verified, 2022) and became near-ubiquitous in scholarly workflows. It is the closest *domain* analogue
  and proves a registry CAN carry a research-integrity standard to scale. **Its sharp limit (why it is only
  partial FOR-evidence):** the carrier was a MANDATE at a chokepoint (funders/publishers requiring the iD), NOT
  the registry's own network effects — and IDEP has no mandate authority. ORCID supports "a registry CAN carry a
  standard"; it refutes "a registry carries a standard BY ITSELF."
- **Strongest analogue AGAINST: RSS (with BibTeX as corroboration).** A pure content FORMAT with NO registry and
  NO identity layer that acquired strong, durable, multi-sided network effects by riding a host toolchain
  ("no central system that dispensed it, and nobody could turn it off for everyone"). It is the same
  architectural shape as VCITE's L1 (a format embedded in documents, verifiable offline) and proves the format
  can bootstrap network effects with ZERO central infrastructure — directly contradicting "the registry is the
  easier first step." (Honest caveat: RSS still needed a TOOLCHAIN carrier — podcast apps — which took years;
  "no registry" is not "no work.")
- **Most-directly-relevant cautionary analogue (cuts both ways): W3C Web Annotation** — the standard VCITE
  literally extends — became a W3C Rec (2017), its WG is now closed, and its carrier (Hypothesis) WAS an
  identity+attention layer that still plateaued (~3M annotations 2018, no growth metric since). Evidence that
  the owner's specific carrier choice (identity+attention) is not a reliable accelerant for a verification/
  annotation standard.

### D.3 — Least-adoption-harming architecture

**SELF-SOVEREIGN** is the least-adoption-harming architecture — and for an ADOPTION reason that converges with
R0/R2's threat reason but is independent of it. R0/R2: self-sovereign (arch b/c) is the only G1-clean arch for
policing. ADOPTION reason: a self-sovereign signed record (W3C VC / Ariadne / Nostr-style signed artifact)
**preserves P4** — it is verifiable with NO central party, so it is "still just a signed artifact riding in the
document," consistent with VCITE's format nature; it adds NO registry the document depends on, NO subpoena-able
relink map, NO steward-mortality (the record outlives any index — the Keyoxide insurance), and NO Matthew-effect
account-prerequisite if a no-cost non-crypto path is offered (R0 G7). CENTRAL is the MOST adoption-harming
(negates P4, forks trust, architecture (a), Gravatar/ORCID-custodian failure family); FEDERATED is intermediate
but the catalog's #1 failure (economic recentralization to ~99%, AT-Proto-confirmed) collapses it toward CENTRAL
in practice. **Ranking, least-harming → most-harming: SELF-SOVEREIGN ≫ FEDERATED > CENTRAL.** Caveat: even
SELF-SOVEREIGN identity is at best adoption-NEUTRAL (it does not negate P4, but it does not strongly accelerate
the *standard* either); its value is that it is the only identity config that does not actively harm adoption.

### D.4 — The CHEAPEST DECISIVE adoption test (the "cheapest-decisive-step-first" answer)

Mirroring R0's roadmap pattern (run the cheap decisive gate BEFORE committing to the heavy build), the cheapest
decisive ADOPTION test is **NOT building the registry** — building "Sign in with VCITE" to test adoption is the
Solid mistake (build the heavy layer, hope they come). The cheapest decisive test is a **format-carrier
adoption probe:**

> **Ship the pure standard + reference impls + the no-identity ResearchOr sparks reference deployment, then run
> a time-boxed (e.g., 60–90 day), pre-registered probe of whether the FORMAT spreads through carriers that
> already exist: recruit 2–3 real third parties (a journalist/newsroom, a researcher/lab, an AI-output pipeline)
> to EMIT conformant VCITE citations in their own documents, with NO identity layer offered.
> PASS = ≥1 unaffiliated third party independently emits/retains VCITE citations without IDEP hand-holding
> (the format found a toolchain carrier). NULL = the format does not spread even when free and frictionless →
> THEN, and only then, is there a case that a stronger carrier (identity+attention, or a philanthropy-funded
> quasi-mandate pilot à la ORCID) is needed — and that carrier should be tested as its own cheap probe (does a
> single funded pilot partner mandate VCITE in its workflow?), NOT built speculatively.**

This test is near-zero-cost (reference impls + sparks site already exist), is decisive (it directly measures the
same-side-network-effect question the owner's whole bet rests on — can the format spread without a registry?),
and is correctly ordered (it gates the expensive registry build on format-adoption failure, exactly as R0 gates
the write layer on the kill-test). It also dovetails with the commercialization beachhead: the "stronger carrier"
fallback is the philanthropy-funded research-integrity pilot (MacArthur/Chicago; the Hypothesis funder set), which
is the closest IDEP can get to an ORCID-style mandate — and that is a partner-recruitment probe, not a build.

**Net verdict (one line):** The owner's premise (pure verification has weak day-one network effects; standards
need a carrier) is CORRECT; the conclusion (the identity+attention registry is the easier first step) is most
likely WRONG (~20–35% it net-accelerates standard adoption vs the counterfactual) because the registry negates
VCITE's own carrier-less L1 adoption property, forks trust, recentralizes/subpoenas, and IDEP lacks the external
carrier power every successful precedent required — while VCITE's format reference class (RSS/BibTeX) shows the
cheaper carrier is a toolchain + reference deployment. If identity is needed at all, make it self-sovereign
(preserves P4); treat the registry/attention layer as a downstream COMMERCIAL product (open-core), not the
standard's adoption bootstrap; and run the free format-carrier probe BEFORE building anything.

---

## SOURCES (with tiers)

**T5 — foundational network-effects / standards-diffusion / path-dependence theory:**
- Shapiro, C. & Varian, H. R. (1998), *Information Rules: A Strategic Guide to the Network Economy*, Harvard
  Business School Press — network externalities, positive feedback, critical mass, lock-in, standards wars.
  https://www.barnesandnoble.com/w/information-rules-carl-shapiro/1111953031 — **T5**
- David, P. A. (1985), "Clio and the Economics of QWERTY," *American Economic Review* 75(2) — path dependence,
  increasing returns, complementors (typing schools) as the lock-in mechanism (4,831 cites by Feb 2012).
  https://en.wikipedia.org/wiki/Path_dependence — **T5**
- Arthur, W. B. (1989), "Competing Technologies, Increasing Returns, and Lock-In by Historical Events,"
  *Economic Journal* — increasing-returns lock-in (co-foundational with David). (via Path dependence, Wikipedia) — **T5**
- Patashnik, O. (1985), *BibTeX* (format + documentation) — primary artifact for the "pure format, no registry,
  rode the LaTeX toolchain" reference case. — **T5 (foundational primary artifact)**
- (Diffusion frame) Rogers, E. M., *Diffusion of Innovations* — critical-mass / S-curve adoption (invoked as the
  diffusion frame; not separately web-verified this pass) — **T5**

**T4 — peer-reviewed / primary specs / primary adoption data:**
- W3C, *Decentralized Identifiers (DIDs) v1.0*, Rec 19 Jul 2022 — https://www.w3.org/TR/did-core/ — **T5/T4**
- W3C, *Verifiable Credentials Data Model v2.0*, Rec 15 May 2025 — https://www.w3.org/TR/vc-data-model-2.0/ — **T5/T4**
- W3C, *Web Annotation Data Model*, Rec 23 Feb 2017 — https://www.w3.org/TR/annotation-model/ — **T4/T5** (the standard VCITE extends)
- Ethereum, *ERC-4361: Sign-In with Ethereum* (2021) — https://eips.ethereum.org/EIPS/eip-4361 — **T4**
- Nostr, *NIP-01* — https://github.com/nostr-protocol/nips/blob/master/01.md — **T4**
- *Fediverse Sharing: Cross-Platform Interaction Dynamics between Threads and Mastodon Users* (arXiv 2502.17926,
  2025) — https://arxiv.org/abs/2502.17926 — **T4 (peer-reviewed preprint)**
- PLOS migration research (via theworlddata, Mastodon MAU <690K Oct 2025) — **T4 (cited research)**
- ORCID 2024 Annual Report (DOI 10.23640/07243.28633913) — https://info.orcid.org/now-available-orcids-2024-annual-report/ — **T4 (primary)** (exact current iD total NOT cleanly web-verified this pass; hard figures cited are 10M Nov 2020 / 14.7M Aug 2022)

**T3 — reputable secondary (all adoption numbers triangulated to ≥1 T3):**
- Wikipedia, *ORCID* — 1M (2014) / 10M (Nov 2020) / 14,727,479 live accounts (2 Aug 2022); mandate carrier (Wellcome, 2016 open letter) — https://en.wikipedia.org/wiki/ORCID — **T3**
- Wikipedia, *AT Protocol* + atproto.wiki + mackuba.eu — ~99% of users on Bluesky PBC (early 2026); IETF AT WG chartered early 2026 — https://en.wikipedia.org/wiki/AT_Protocol — **T3**
- Sprout Social / Backlinko / Wikipedia — Bluesky ~44M users / ~4.5M DAU (2026) — https://sproutsocial.com/insights/bluesky-statistics/ — **T3**
- theworlddata / Expanded Ramblings — Mastodon MAU 2.6M peak (Nov 2022) → ~785K (2026) — https://expandedramblings.com/index.php/mastodon-statistics-facts/ — **T3**
- Wikipedia, *Fediverse* / *ActivityPub* + fediversereport — Threads adopted ActivityPub (Mar 2024); Fediverse 12.8–16M+ registered (Dec 2025) — https://en.wikipedia.org/wiki/Fediverse — **T3**
- Wikipedia, *Solid* + The ODI + TechCrunch — ODI stewardship Oct 2024; adoption "slow"/"limited"; ~60K dev pods — https://en.wikipedia.org/wiki/Solid_(web_decentralization_project) — **T3**
- Nutshell, *The Complete Guide to RSS Feeds* — "no central system... nobody could turn it off"; podcasting 3-sided cascade — https://www.nutshellnewsletter.com/blog/what-is-rss-and-why-it-still-matters — **T3**
- Hypothesis blog / WP Tavern — Web Annotation Rec (2017); 3M annotations (Apr 2018); WG closed — https://web.hypothes.is/blog/annotation-is-now-a-web-standard/ — **T3**
- Wikipedia *Keybase* / Decrypt — Zoom acquisition 7 May 2020, development stopped — https://decrypt.co/28121/keybase-users-revolt-following-zoom-acquisition — **T3**
- Okta / Arcade.dev (OAuth adoption) + PoPETs 2023 (3.96% of sites use Google OAuth) — OAuth/OIDC carried by Google/Microsoft platform backing, not identity-layer intrinsic pull — https://www.arcade.dev/blog/oauth-authentication-statistics/ — **T3**

**Internal (primary, file:line):** SPEC.md (P3 §:60, P4 §:62, L1 §:373, conformance §8 FROZEN); CLAUDE.md
(conformance table); R0-gates-and-priors.md (G1/Matthew/architecture a/b/c/roadmap); R1-prior-art.md (CARRIER
finding, cross-cutting patterns 1–5); MEMORY vcite-commercialization-strategy (open-core fork-trap; kill-test gate).

**Source-floor check (riskiest axis, STRICT):** ≥15 trusted sources — MET (5 T5 + 8 T4 + 11 T3 + internal
primaries). ≥2 T5 foundational — MET (Shapiro-Varian, David/QWERTY, Arthur, Patashnik/BibTeX, Rogers = 5).
≥6 T4+ — MET (8). ≥3 from last ~3 years — MET (Bluesky 2026, Mastodon 2026, Solid/ODI 2024, Threads/ActivityPub
2024–25, IETF AT WG 2026, VC Data Model 2025, arXiv 2025). All adoption numbers web-verified this session.

**Negative-claim triangulation log:**
- "BibTeX had no registry" — searched for a central BibTeX authority; none exists (CTAN = mirror network, not a
  registry); format is self-contained text. NULL confirmed.
- "Web Annotation plateaued / no post-2018 growth metric" — searched "Web Annotation adoption 2025"; found 2017
  Rec + 2018 Hypothesis milestone + closed WG, no 2020s usage numbers. Absence triangulated (MODERATE confidence).
- "no clean case where an identity+attention layer accelerated a FORMAT/STANDARD's adoption on its own merit"
  (PA5 probe b) — searched OAuth/OIDC + "Sign in with X" adoption case studies; every successful case's carrier
  was an external mandate/platform/shock (ORCID mandate; Mastodon/Bluesky shock+app; OAuth Google/Microsoft
  backing), NOT the identity layer's intrinsic network-effect pull. NULL on FOR-evidence above 50%.
- AT-Proto recentralization (99% PBC) — web-CONFIRMED (R1 had predicted; this pass verified at source).

**File status:** non-empty; PRE-ASSESSMENT + Tasks A/B/C/D + sources + triangulation log. Probability converged,
not asserted; both directions held.
