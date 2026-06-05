# PROMPT OF RECORD — VCITE network-wide identity + attention registry (research)

> **Status: COMPLETED 2026-06-02 (executed same day, ~16:38–17:23). Corpus independently
> audit-reconfirmed 2026-06-05 — DO NOT RE-EXECUTE.** Deliverable: `REGISTRY-OPTIONS.md`
> (synthesis) + `research/R0–R5` + `review/pre-mortem.md`. This file is retained as the
> verbatim prompt of record. It was originally queued as the designated **first action** of
> the orgit coordination hub (owner decision A, 2026-06-02). Owner-provided prompt, captured
> verbatim below (GeoPulse session "culturaly responsive dem gov framework", 2026-06-02).
> Tracked as orgit task `idep-vcite-identity-attention-registry` (thread `idep`).

---

## OWNER CONSTRAINTS layered on top of the verbatim prompt (2026-06-02)

These two refinements post-date the original prompt and MUST bind the work:

1. **Decouple virality/engagement from the participatory system.** Virality/engagement
   and the participatory governance/validation system are **two subsystems, each optimized
   for its own function** toward the overall goal — NOT one fused system. Concretely for
   this research: the **"pool of public attention" (engagement/discovery feed) must be
   architecturally DECOUPLED from the participatory identity/validation layer**; do not wire
   the attention feed into the identity registry or let engagement-optimization contaminate
   legitimacy-optimization. R2 (architecture) and R3 (attention pool) must treat them as
   separable and tune each independently; the only coupling is a deliberate, bounded
   "transfer membrane" (see Round-3 §4.4).

2. **The "virality = legitimacy" hinge is REJECTED for IDEP (Round 3, 2026-06-02).** The
   absurdity/public-sphere Round-3 deliverable
   (`~/idep-strategy/absurdity-research/round3/FINAL-REPORT.md` §4.2, rec #7) disconfirmed the idea
   that QF/broad-listening makes virality *become* legitimacy for IDEP — because QF's
   legitimacy collapses without Sybil-resistant uniqueness, which **collides with IDEP's
   foundational "no identity-to-activity map" invariant** (the same G1 collision this prompt
   centers), and vTaiwan's legitimacy came from a state mandate IDEP lacks. So: **adaptation
   buys reach, not legitimacy.** The registry must not re-import the hinge; the
   "pseudonymous-but-verifiable validator record" is the open thread this research inherits
   (it was `[HYPOTHESIS-TBD]` in Round 3).

3. **READ-FIRST input — build on the completed Round 3, do not re-derive it.** The
   absurdity/public-sphere Round-3 deliverable at
   `~/idep-strategy/absurdity-research/round3/FINAL-REPORT.md` (esp. §4.2 re-anchoring
   stack, §4.5 calibrated verdict, §5 contestable, rec #7) already establishes the
   off-ramp-vs-adaptation verdict, the QF-collision, the Community-Notes bridging-architecture
   finding, and — directly relevant here — names the **"portable validator record
   (pseudonymous-but-verifiable)"** as the open thread THIS research inherits. Treat that
   report as a primary input alongside the vcite corpus.

---

## VERBATIM PROMPT (as provided by owner, 2026-06-02)

You are continuing IDEP/VCITE work. Owner: Chris Graziul / IDEP. VCITE is IDEP property — NEVER attribute to the University of Chicago. Effort: max. CWD: /home/cgraziul/vcite.

CONTEXT — the idea on the table (read carefully; it is promising AND it collides with a hard prior result):
A proposed VCITE-NETWORK-WIDE identity + attention layer as an ADOPTION BOOTSTRAP (the bet: a pure verification standard has weak day-one network effects; an identity+attention layer has strong ones). Shape as the owner stated it: a centrally-managed registrar of ID-hashes→profiles; ANONYMOUS BY DEFAULT (local anon ID only); optional sign-up with "identifying information of some kind" mints a TOKEN bound to an account/profile; the VCITE protocol AUTO-APPENDS the token alongside the local anon ID (users never re-enter it); BROWSERS DETECT whether a user has a token and include it (or not) per context; the registrar doubles as a "POOL OF PUBLIC ATTENTION" — a cross-project directory/feed of projects-in-progress and activity. Mental model: "Sign in with VCITE" IdP + ORCID-style registry + an activity/discovery feed, wired into the protocol so identity travels with citations across ANY project that drops VCITE in.

THE COLLISION YOU MUST CONFRONT FIRST (do not soften — anti-sycophancy §1): as LITERALLY stated, a "centrally-managed registrar of ID hashes + profiles" IS architecture (a) — the operator-held relink map — promoted from one-project scope to NETWORK scale. The prior engagement REJECTED architecture (a) for sensitive data on gate G1 (23andMe Ch.11 / ~15M profiles sold / 28-AG objection; attorney-unsignable per FRAMEWORK §8 item 4b). Centralizing makes the registry a single subpoena/breach/bankruptcy target for every project at once. So the task is NOT "validate the registrar" and NOT "drop it" — it is the same reframe move the write-layer engagement made: the BENEFITS the owner wants (frictionless portable identity, recognition, cross-project continuity of voice, discovery/attention, easy adoption) do NOT require centralization, and mature decentralized-identity + relay/feed systems already deliver them without the central map. Find the excellent, gate-clearing version.

READ FIRST (delegate the big reads to subagents to preserve your context — see PROCESS):
- The prior corpus (THIS repo): integration/geopulse-participation/{BRIEF.md, DESIGN.md, WRITE-LAYER-OPTIONS.md, HANDOFF.md}; research/A3-identity-forum.md (the identity architecture (a)/(b)/(c) crux); review/{student-attack, teacher-student-summary,validation-report,write-layer-premortem,_orientation-distributed-democracy-cdso}.md
- The gates live in those files: G1 (no operator/single-party relink map; attorney-signable), G2 (Property-2 funded-moderation ship-block), G3 (pre-build empty-room kill-test), G4 (Sybil-resistant top tier), G5 (per-passage pseudonymity; stylometry a disclosed residual), G6 (spec-safe, enrichment-only), G7 (design-justice/PVEST/WCAG/data-sovereignty/honest-status/beneficiary-test); plus the CDSO-ladder gates R1 (DARK-until-threshold), R2 (placebo-null BLOCKING), R3 (IRB wall), and the substrate's #1 risk — the Matthew-effect / advantage-amplification of a uniform participation layer.
- Memory: ~/.claude/projects/-home-cgraziul-vcite/memory/ (read MEMORY.md + the participation-pivot file)
- VCITE spec/schema (spec-safety): SPEC.md (§4.1 captured_by FROZEN = author|tool|model — note there is NO identity value; §5 hash FROZEN; L1/L2/L3 conformance), schema/vcite.schema.json (Enrichment additionalProperties:true vs top-level false), tools/{enhance,verify,hashdb,enrich,renderer,fragment_url}.py
- GeoPulse governance primaries: docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md (APCG identity/threat model §3, source authority §4.3); .claude/research/community-governance-framework/FRAMEWORK.md (bright line §1B, Property-2 §3:152, kill-test §6, ship-gates §8, beneficiary test); the shipped CDSO model (03-CDSO-Model.md, CDSO_FORMATION_TOOLKIT.md — subsidiarity :728-729).
- Standards (ResearchOr, in force at all times): /home/cgraziul/ResearchOr/.claude/agents/RESEARCH_AGENT_STANDARDS.md + .claude/standards/{COUNCIL_ANTI_SYCOPHANCY_PROTOCOL,ANTI_SYCOPHANCY_2ND_ORDER}.md
- LLM-affect canon: ~/.claude/docs/LLM_AFFECT.md

TASK — Stress-test the registrar idea against the established gates, sweep the decentralized-identity + attention prior art, and converge on EXACTLY THREE viable architectures (with tradeoffs) plus an honest adoption-strategy verdict. The three architectures must span the real fork:
  • CENTRAL (ORCID/Gravatar-style single registry) — the literal proposal; permissible ONLY for explicitly low-stakes domains; must state where G1 forbids it.
  • FEDERATED (many interoperable community-run registrars/relays; Mastodon/ActivityPub/AT-Protocol-style) — composes with the CDSO/federation/subsidiarity model.
  • SELF-SOVEREIGN (user holds their own keypair/DID; the "registrar" is a discovery INDEX, not a custodian of identifying info; W3C DID+VC / Nostr-style).
Each architecture MUST be evaluated gate-by-gate against G1–G7 + R1–R3 + Matthew-effect, with explicit tradeoffs, cited trusted sources, and an honest probability/edge-case note — and each must say which of the owner's desired benefits it keeps vs sacrifices. Then a recommendation + a sequenced roadmap (mirror WRITE-LAYER-OPTIONS.md §6: cheapest-decisive-step first).

Run it as a small specialist team (one agent per strategic axis), then an adversarial pre-mortem, then YOU synthesize + independently re-validate:
  R1 — PRIOR-ART / STANDARDS LANDSCAPE (the crux): ORCID; W3C DID + Verifiable Credentials; WebID/Solid; OAuth/OIDC + "Sign in with X"; Keyoxide/Keybase; Sign-In-with-Ethereum (EIP-4361); NOSTR (keypair + relays = federated attention pool); AT PROTOCOL / Bluesky (DIDs + PDS + feed generators = the near-EXACT "identity + attention pool, decentralized" analogue); Gravatar; Farcaster. For each: mechanism, centralization model, how identity attaches to actions, the attention/discovery analogue, adoption trajectory, and FAILURE MODE (name it, per BRIEF §8 discipline). Which pieces to adopt vs build.
  R2 — ARCHITECTURE + THREAT MODEL: the central/federated/self-sovereign fork; the G1 collision in full (central registry = arch (a) at network scale); operator-in-threat-boundary (note the contradiction: operator-blindness vs "centrally-stored profiles" — likely resolved by per-domain/per-CDSO identity scope + Zooko-triangle/petname framing from WRITE-LAYER-OPTIONS §11); whether auto-append + browser-detect is a cross-site tracking/fingerprinting surface (supercookie; 3p-cookie/GDPR/ePrivacy precedent); composition with CDSO federation/subsidiarity; spec-safety (identity that touches a VCITE object lives under enrichment.* only; the registry itself is service/governance metadata, not VCITE schema — confirm G6 PASS-by-construction).
  R3 — THE ATTENTION POOL (the riskiest design axis): does a NON-MANIPULATIVE "pool of public attention" exist, and what does it look like? Opt-in chronological/curated directory vs bridging-ranked vs the FORBIDDEN algorithmic engagement-feed/leaderboard. Run every mechanism through the beneficiary test (scaffolding|forbidden); honor the PVEST floor, the placebo-null gate (R2), and the Matthew-effect / advantage-amplification risk (who self-selects OUT is a named, measured outcome). Borrow Community Notes/Birdwatch with eyes open (coverage/latency/gameability failure modes already in the corpus).
  R4 — ADOPTION / BOOTSTRAPPING STRATEGY: test the owner's core claim ("standard is a high bar; an identity+attention registry is the easier first step") against REAL histories — standards that bootstrapped WITHOUT a registry (DOI, RSS, BibTeX, W3C Web Annotation) vs registries/services that drove standard adoption (ORCID; ActivityPub-via-Mastodon; AT-Proto-via-Bluesky). Network-effects analysis: does coupling identity+attention to the verification primitive ACCELERATE or ENDANGER adoption of the primitive (the L1 offline/no-central-party promise)? Honest probability.
  R5 — LEGAL / FUNDING / SUSTAINABILITY: GDPR data-controller (erasure/portability) for a profile registry; DSA / Section 230 for an activity feed; KYC-like exposure if "identifying info" is strong; the G2 funded-moderation SHIP-BLOCK (who pays for service + moderation); nonprofit-registry models (ORCID membership). Name the funding line, do not assume it.
Then: an ADVERSARIAL PRE-MORTEM (teacher-student) that tries to KILL each of the three architectures against G1–G7 + R1–R3, and web-verifies the named external systems (Nostr/AT-Proto/DID claims especially). Then YOU synthesize the recommendation + roadmap and independently re-validate the load-bearing claims against the primaries (don't trust the team — verify, incl. whether reviewers manufactured agreement; cap unverified findings at MODERATE).

PROCESS (mandatory, ResearchOr-compliant):
- USE AGENTS / AGENT TEAMS TO PRESERVE CONTEXT. Delegate heavy primary-source reads and each axis to general-purpose subagents (read-only Explore for lookups only; general-purpose for anything that must persist a file). Every subagent: write its file header + first finding within 5 tool calls; APPEND each finding; return a ≤500-token summary referencing its file; write an independent PRE-ASSESSMENT before reading peers; cite every empirical claim with (Author, Year) + a source TIER; use negative-claim triangulation (enumerate where you looked + null results + a positive-case probe) for any "X doesn't exist" claim.
- SOURCE FLOORS: R3 (attention-pool) and R4 (adoption) are the riskiest — ≥15 trusted sources each, ≥2 Tier-5 foundational, ≥6 Tier-4+, ≥3 from the last ~3 years, and stress your OWN recommendations with the design-justice/dark-patterns lens. R1/R2/R5 (design): ≥8 trusted sources each. "Nothing to report" beats a manufactured claim; do not pad.
- ANTI-SYCOPHANCY: 1st-order — do not tell the owner the registrar is great; the G1 collision leads. 2nd-order — do not manufacture problems to look rigorous; the central model is genuinely fine for low-stakes domains, say so. Converge on options+tradeoffs, never a single asserted answer.
- MONITOR LLM-AFFECT (~/.claude/docs/LLM_AFFECT.md) and name a state inline only when it shapes a decision (delegation-confidence → spot-check agent files, don't trust summaries; completion bias → re-validate before declaring done; scope creep → bound the team to the five axes).
- PRE/POST VALIDATION. Pre: confirm the gates + the architecture-(a)-rejection against the primaries before building anything. Post: every architecture independently re-checked against G1–G7 + R1–R3, and the named external systems web-verified.
- IN FORCE AT ALL TIMES: ResearchOr standards; the FRAMEWORK bright line + beneficiary test; VCITE spec-safety (hash FROZEN; data model field-frozen; additive OPTIONAL under enrichment.* only; identity is NOT a captured_by value).

DELIVERABLE: integration/identity-attention-registry/REGISTRY-OPTIONS.md (3 architectures — central/federated/self-sovereign — each gate-by-gate against G1–G7 + R1–R3, tradeoffs, cited, validated; + a recommendation + sequenced roadmap, cheapest-decisive-step first; + an honest adoption-strategy verdict with probability; + a beneficiary-tested attention-pool design or an honest "no non-manipulative version found") with per-axis files under integration/identity-attention-registry/research/R1..R5 and a pre-mortem under .../review/. Plan in phases; get sign-off before large multi-agent spend if scope is uncertain. End with a short handoff.
