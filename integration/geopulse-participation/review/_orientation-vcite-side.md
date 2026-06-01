# Orientation Briefing — VCITE Side of the GeoPulse Participation Write-Layer

**Purpose:** Let the orchestrator design "write-layer viability" options WITHOUT re-reading ~4000 lines.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Scope:** Extract CURRENT STATE + FAILURE FINDINGS precisely. NOT designing solutions.
**Convention:** Every claim cited `file §section` or `file:line`. Each finding tagged [QUOTE] (verbatim/near-verbatim) or [INFERENCE]. Confidence capped MODERATE for anything not directly supported.

**Gates the orchestrator must clear (context only — not evaluated here):**
G1 no operator-held usable pseudonym↔key relink map for policing data; G2 moderation floor without unfunded human labor; G3 pre-build Wizard-of-Oz/empty-room kill-test passes first; G4 Sybil-resistant top tier (diversity/bridging or costly issuance, not headcount); G5 per-passage pseudonymity preserved; G6 spec-safe (participatory data additive under `enrichment.*` only; no FROZEN change; accepted revisions mint NEW VCITE objects); G7 design-justice/PVEST/WCAG 2.1 AA/data-sovereignty/anti-reification/honest-status.

---

## 0. INDEPENDENT PRE-ASSESSMENT (written BEFORE reading the design trail; ~150 words)

Given the gates, my prior on what makes a pseudonymous community-write layer for POLICING data viable: (1) The operator must hold **no usable relink map** — keys/derivation must be client-side (HD-derived per-passage keys; reputation as a portable ZK credential), so a subpoena/breach/bankruptcy yields nothing. Operator-trust is the whole ballgame on policing data. (2) Sybil resistance must come from **cost-of-identity or cross-viewpoint bridging**, never headcount — free keypairs make any per-key weight a flood vector. (3) Demand must be **proven cheaply first** (paper/concierge window) before any code is sunk, or sunk-cost will reframe a null as a "recruitment problem." (4) Moderation of immediately-visible annotations on named officers/incidents needs **funded** humans — best-effort volunteer labor is a non-starter. (5) Spec-safety is the easy part: keep everything additive under `enrichment.*`, mint new objects on revision.

**Where the docs land relative to this:** Strong confirmation on all five — the pre-mortem reaches (1)/(2)/(3)/(4) independently and harder (operator-map rejection via 23andMe; the 15×0.10 Sybil arithmetic; the circular kill-test; Property-2 unfunded-labor ship-block). My instinct that operator-trust is decisive matches their single best kill-shot (KS-2+KS-5). I under-weighted **stylometry** — the docs show the reward gradient actively *worsens* cross-passage relinkage for prolific reviewers, a residual no architecture fixes. (5) confirmed PASS by construction.

---

## 1. DECIDED DESIGN STATE

### The four orchestrator decisions (D1–D4), authoritative, all dated 2026-06-01 (`BRIEF.md §9`)

**D1 — schema key split (resolves A2↔A5 collision).** [QUOTE, `BRIEF.md §9:170-182`]
- Verbatim decision: "The participatory assurance model does **not** go under `enrichment.verification` (this overrides §1/§4's literal wording). `enrichment.verification` is **RESERVED** for VCITE's existing *machine hash-integrity* axis ... leave it untouched." `enrichment.validation` = NEW participatory axis; `enrichment.discussion` + `enrichment.revisions` = NEW keys.
- 1-line rationale: the standard V&V split — "**verification = 'built right' (byte-exact); validation = 'right thing' (community-assured)**" (`BRIEF.md §9:181-182`). `verification` is read by `renderer.py:387` + 41 frozen tests; overloading it would collide.

**D2 — canonical enrichment schema is FLAT siblings (reconciles A2/A3/A5).** [QUOTE, `BRIEF.md §9:184-198`]
- Verbatim: participatory keys are "flat siblings too — **not** nested under a `participation` namespace (A3's instinct is folded in here)." Existing `verification`+`strain` UNTOUCHED. `validation` = `{source_of_validation[], depth, depth_normalized, depth_tier{...}, contributions:[{tier, weight, at, by_passage_pseudonym}], last_validated}`. "**AI signals are NOT here** ... so *AI-at-0 is structural* (no field for an AI vote to land in `contributions[]`)."
- Verbatim revision rule: "An accepted **text** edit mints a NEW VCITE object (new hash); it NEVER mutates the FROZEN `target.text_exact`/`hash`" via `supersedes_vcite_id → result_vcite_id` (`BRIEF.md §9:193-195`).
- Verbatim pseudonym locality: "Per-passage display pseudonyms appear ONLY as labels ... the private pseudonym↔key map lives in the **APCG service write-model, never in VCITE enrichment**" (`BRIEF.md §9:196-198`).

**D3 — depth ≠ confidence (two distinct scores).** [QUOTE, `BRIEF.md §9:200-205`]
- Verbatim: "Our assurance-weighted **depth** (Σ human weights, AI=0; A2) is NOT APCG's composite **confidence/ContentScore** (5 signals incl. AI source-quality + age-decay → Draft/Under-Review/Verified). Keep both ... **Synthesis MUST align the two tier vocabularies**." Rationale: the badge shows human-validation depth+tier; APCG status stays the overall content-trust label.

**D4 — GeoPulse already SHIPS a VCITE React layer; honor anti-automation-bias sequencing.** [QUOTE, `BRIEF.md §9:211-228`]
- Verbatim EXISTING/shipped: `client/src/components/curriculum/VCiteBadge.tsx` (`VCiteVerificationBadge`=hash→`enrichment.verification`; `VCiteRelationBadge`; `VCiteConformanceBadge`), `VCiteEvidence.tsx`, `VCiteMetadata.tsx`, `utils/vciteHash.ts`, `types/vcite.ts`. "Pillar B is a NEW sibling `VCiteValidationBadge` reading `enrichment.validation`."
- Verbatim HARD CONSTRAINT: "the AI per-claim verdict/confidence MUST be hidden until a reviewer submits their own (`403 REVIEWER_ASSESSMENT_REQUIRED`)." (APCG §7.3 / design §6.1.)

### The assurance/depth model — what it is, where it lives
[QUOTE, `DESIGN.md §3:133-138` + `A5 F3.1:254-296`] Depth starts at 0; `depth = Σ weight(human contribution)`; AI=0 structurally. Ladder: **anon 0.01 · pseudonymous 0.10 · reputation-bearing ≤1.0** (≈10× geometric, Douceur 2002). Tiered labels Unreviewed/Emerging/Reviewed/Well-validated + normalized 0–1 (drives overlay). Overlay intensity `= 1 − exp(−depth/D*)`, `D*=1.0` (`DESIGN.md §3:153`). **Phase 1: the tier reflects editorial + AI-derived status ONLY** — no pseudonymous depth-write (`DESIGN.md §0:107-108`).
- **WHERE it lives (D1-authoritative):** in the NEW `enrichment.validation` key — a flat sibling of `enrichment.verification`/`strain`, hash-inert, additive (`A5 F3.1`, `F3.4:376`). A2 owns depth math/calibration; A3 owns tier→weight map + `by_passage_pseudonym` derivation; **A5 owns the canonical field names** (`A5 F3.1:293-296`). [QUOTE]

### The "15×0.10 hole" (the Sybil hole) — `DESIGN.md §3:139-151`
[QUOTE] "pseudonymous keypairs are **free, client-side, identity-checkless** (APCG §3.2), and APCG's anti-Sybil token budget covers only the *vouching* path (§3.4), while §4.5 rate-limits *flags*, not *validations*. So **15 self-minted pseudonyms × 0.10 = 1.5 = 'Well-validated'** with no reputation and no cost — which contradicts the design's own Douceur citation." Why it is a hole: it makes a top-tier label reachable by one actor with 15 browser tabs; the system "cannot tell the difference between 'substantial multi-pseudonym consensus' and 'one person with 15 tabs'" (`student-attack.md KS-4:55`). **Status: a known defect with a chosen-but-unlanded fix.** `DESIGN.md §3:145-151` lists 3 fix options (recommend #1: gate top tier on ≥1 reputation-bearing review OR Pol.is cross-cluster bridging; #2 costly issuance; #3 raise threshold). Gate **G4** = this fix landed. Until fixed, "**no depth-write tier above 'Emerging' is trustworthy**" (`DESIGN.md §3:151`). [QUOTE]

### Status of per-passage keys / HD-derivation / ZK-reputation
- **Per-passage display pseudonymity (G5): DECIDED + REQUIRED.** [QUOTE, `DESIGN.md §4:159-160`] "Hard requirement: a *different* display pseudonym per passage, non-relinkable across passages **by other users**." Mechanism is per-passage display names + a tier LABEL (never a cross-passage id) in the public payload (`A3 Finding 3:224`, `A5 F4.4`).
- **HD-derived per-passage keys (architecture (b)): PROPOSED, now REQUIRED-for-write, NOT YET on a timeline.** [QUOTE] A3 originally recommended (a) for Phase 1 with (b) as a documented seam (`A3 Finding 3:222-226`). The pre-mortem **REVERSED this for policing data**: `DESIGN.md §4:171-176` (v2) now states "for **policing data, architecture (a) is rejected for any write path** ... **Any pseudonymous write path requires (b)** ... or (c)." (b)'s in-browser ZK feasibility on low-end/prepaid devices is "**unverified and must be benchmarked**" before any timeline (`DESIGN.md §4:176`, `A3 open-Q #2:492-495`).
- **ZK-reputation (Camenisch-Lysyanskaya/Idemix/AnonCreds/BBS+): PROPOSED as (b)'s portability mechanism, deferred, UNVERIFIED-capped.** [QUOTE, `A3 Finding 2 (b):148-183`] Anonymous-credential proof that "the holder of some reputation ≥ tier-T threshold is signing this passage **without revealing which reputation account**." A3's own verdict: "almost certainly over-engineered" for Phase 1, "the right *eventual* target if the operator is in the threat model" (`A3:180-183`). NOT decided to build; feasibility flagged MODERATE/unverified.
- **Whose decision:** D1–D4 = orchestrator (authoritative). The architecture reversal = the teacher-student pre-mortem, **validated against primary sources by the orchestrator** (`validation-report.md:21,47` — "CONFIRMED"). The (a)-vs-(b)/read-only-permanent posture is flagged as an **owner/ED-accountable** strategic call (`DESIGN.md §10.1-10.2:277-281`).

---

## 2. PRE-MORTEM FAILURE FINDINGS (WRITE half — each gate failed, killer line)

**Frame:** the pre-mortem (`review/student-attack.md` 9 kill-shots; `review/teacher-student-summary.md` adjudication) found the WRITE half "**dies three independent deaths, any one sufficient**" on policing data (`student-attack.md Verdict:123`). The orchestrator independently re-checked every load-bearing claim against primaries: "**Every load-bearing claim in the pre-mortem validates against the original sources**" (`validation-report.md:47`). All severities below are the **teacher-adjudicated** ones (student inflation de-escalated on KS-3/KS-7). Mapping to the orchestrator's gates: KS-2→G1, KS-6→G2, KS-1→G3, KS-4→G4, KS-3→G5, KS-8→G6-adjacent.

### G1 — Operator-relink rejection (the 23andMe / "GTFO-ICE" reasoning). KS-2. **FATAL-as-written → SEVERE only if (a)→(b).**
[QUOTE — killer line, `teacher-student-summary.md §2 KS-2:44`] "Board consent is a *governance* control; subpoena/breach/insider/bankruptcy bypass it; (a) *physically holds* the map (DESIGN §4 table: 'vs operator: None'). An honest digital-rights attorney (§8 item 4b) cannot sign (a) for policing data."
- 23andMe precedent [QUOTE, `student-attack.md KS-2:31`]: "23andMe is the proof that 'we'd never sell it' is not durable… in 2025 it entered Chapter 11, 27+ state AGs sued to block the auction of ~15M people's genetic data, and the assets were sold." Web-confirmed: Ch.11 2025-03-23; **28-state-AG** objection 2025-06-09; sold to TTAM for **$305M** (`teacher-student-summary.md §6:176`).
- The consensus blind spot [QUOTE, `student-attack.md KS-2:35`]: "The team converged on 'gate the map' when the framework's evidence says 'don't hold the map.' ... A6's lens-6 ... listed the board-consent gate as part of the *cure*. **It is part of the disease.**"
- De-escalation note [QUOTE, `teacher-student-summary.md §3 KS-2:78-79`]: a board-solely-keyed cryptographic split "is, by construction, **no longer architecture (a)** ... So the only legal theory under which an honest attorney could sign ... **is one that has already abandoned (a)**." → "**no pseudonymous write path on policing data until (b)**" (or (c) for one-off input).

### G2 — Property-2 unfunded-moderation ship-block. KS-6. **SEVERE (upheld).**
[QUOTE — killer line, `student-attack.md KS-6:83`] "FRAMEWORK Property-2 (§2.5:152, verified): '*a domain may not ship if its minimum socioemotional/safety floor requires unfunded human labor*' ... Harassment response on a no-queue, immediately-visible annotation surface over **policing data** is squarely a minimum safety-floor function that requires funded human stewards. IDEP has no funding ... Therefore, by the framework's own ship-gate, **the write/annotate surface cannot ship until harassment response is funded**."
- Why APCG §4.5 doesn't cover it [QUOTE, `student-attack.md KS-6:81`]: "§4.5 rate-limits **flags (3/week)**, not comments/validations, and its **behavioral-diversity monitor detects homogeneity (astroturf), not a single targeted abusive annotation**. One harassing comment from one pseudonym trips nothing."
- The concrete attack = the News Genius failure mode: coordinated annotation of passages naming a real officer/incident/community member with doxxing or threats, **live before any human sees it** (G1 no-queue, APCG visible <5s) (`student-attack.md KS-6:78,82`).
- This is "a **second independent route to KS-5's conclusion**" (`teacher-student-summary.md §2 KS-6:48`). [QUOTE]

### G3 — The pre-build kill-test gap (the empty-room / Wizard-of-Oz test). KS-1. **FATAL-as-written → SEVERE with the WoZ fix.**
[QUOTE — killer line, `student-attack.md KS-1:21`] "to run the test that decides *whether the write path should exist*, you must **first build and ship the write path**. The kill-test has been silently converted from 'build-gate' (cheap, early, can decline to build) to 'post-launch validation' (expensive, late, sunk cost already spent)."
- FRAMEWORK requirement [QUOTE, `student-attack.md KS-1:19`]: "**If it cannot surface ≥1 unaffiliated participant who acts safely, the substrate is not built** ... A null result is a kill, not a copy-tweak." (FRAMEWORK §6:226, §5:207 "Tier 0 only ... no microservice, no crypto").
- The fix [QUOTE, `teacher-student-summary.md §3 KS-1:67-70`]: a **concierge window** — "a single real first-party passage published with the non-terminal invitation; reader responses arriving by an out-of-band channel ... stewards transcribing validations/comments onto the passage **by hand**; no T1/T2/T3 write path deployed — runs the *exact* test §6 specifies at the *exact* stage §5 specifies, at near-zero sunk cost."
- The watch-item [QUOTE, `student-attack.md KS-1:23`]: "**the team that spent 12 months building T3 deciding post-hoc that the empty room was a recruitment problem, not a kill.**"

### G4 — The Sybil 15×0.10 hole. KS-4. **SEVERE (upheld — "a genuine arithmetic hole, not a framing one").**
[QUOTE — killer line, `teacher-student-summary.md §2 KS-4:46`] "15 keypairs → depth 1.5 → 'Well-validated' with patient, varied timing trips nothing. The design's claim that 1.5 is 'reachable only with a reputation-bearing review or substantial multi-pseudonym consensus — **not anon flooding**' (DESIGN §3) is true for the *anon* tier (0.01) and **false for the pseudonymous tier (0.10)**."
- Douceur cuts against the design [QUOTE, `student-attack.md KS-4:53`]: "pseudonymous identity has **~zero marginal cost**, so weight-0.10-per-pseudonym is headcount-scaling wearing a cost-scaling costume." (See §1 "15×0.10 hole" for the chosen-but-unlanded fix options. Gate G4 = fix landed.)

### G5 — Stylometry relinkage. KS-3. **SEVERE (student) → MODERATE (teacher); a disclosed residual, NOT solved.**
[QUOTE — killer line, `student-attack.md KS-3:43`] "the model's incentive gradient pushes serious reviewers toward **exactly the prolific, multi-passage textual output that makes them stylometrically relinkable** — and on policing data the relinker is the GTFO-ICE adversary. Per-passage *display* unlinkability (§4) is cosmetic if a paragraph of free-text comment per passage (Pillar C) re-links the author across passages by writing style."
- APCG's own rating [QUOTE, `teacher-student-summary.md §2 KS-3:45`]: APCG §3.1 rates stylometry "**Weak — Not addressed architecturally; prolific contributors produce enough text for stylometry**." Web-verified: Narayanan et al. 2012, 100k blog authors, "identification improves with the number of posts"; closed-world 85–98% (`teacher-student-summary.md §6:178`).
- Why de-escalated to MODERATE [QUOTE, `teacher-student-summary.md §2 KS-3:45`]: "the honest fix is to *re-state the requirement* ('non-relinkable across passages **by other users**; stylometric linkage by a determined adversary is an accepted, disclosed residual') ... The real error is the 'resolved' label, not the architecture." **No A3 architecture fixes it** (`A3 open-Q #5:500-505`).

### G6-adjacent — `captured_by` schema bug breaks tool-minted revision lineage. KS-8. **MODERATE (upheld); a real VCITE defect surfaced by this engagement.**
[QUOTE — killer line, `student-attack.md KS-8:105`] "`schema/vcite.schema.json` L35 `captured_by` enum is `['author','model']`" but SPEC §4.1 (FROZEN) + `models.py` + `vcite.ts:25` mandate `author|tool|model`. A `captured_by:"tool"` object (honest provenance for the publisher/re-anchor cron, T2/T4) "**passes the Python ref impl and the React types ... but FAILS JSON-Schema validation**." Orchestrator verified all four sources himself (`validation-report.md:26`). Disposition: **BLOCKING prerequisite for T2/T4** + add a test vector, not "flag to maintainers" (`DESIGN.md §10.4:283-288`).
- KS-8 secondary (MODERATE→WEAK): `verify.find_passage` fuzzy@0.85 returns a single best match with no duplicate-occurrence guard → can mis-relocate a thread anchor onto a repeated boilerplate phrase; requires an **ambiguity check before the drift→re-anchor cron moves any thread** (`DESIGN.md §5:198-200`). Very-short-selection collision is **mitigated** (`verify.py:195` returns None for <3-word targets) (`teacher-student-summary.md §2 KS-8:50`).

### KS-5 — The load-bearing inversion (the single most important finding). **SEVERE, highest-impact.**
[QUOTE — killer line, `teacher-student-summary.md §3 KS-5:91`] "**DESIGN.md must be re-framed so read-only annotation + individual-data-rights is the Phase-1 PLAN and the pseudonymous write layer is the gated, lower-probability extension** — the framework's own posture ... makes read-only-first the plan, not the 'scope-amputation fallback' §8.1 calls it." Honest base rate: "**~65–75% that the participatory *write* layer does not ship on policing data in any near-term horizon**" (`student-attack.md KS-5:72`). v2 DESIGN.md adopted this (`DESIGN.md §0:23-37`).

**Tally** (`teacher-student-summary.md §2:53-55`): 0 REFUTED · 2 FATAL→SEVERE (KS-1, KS-2, with named fixes) · 3 SEVERE upheld (KS-4, KS-5, KS-6) · 2 SEVERE→MODERATE (KS-3, KS-7) · 2 MODERATE upheld (KS-8, KS-9). Single best kill-shot = **KS-2+KS-5 combined**, upheld.

---

## 3. A3 IDENTITY/FORUM CRUX (`research/A3-identity-forum.md`)

**The contradiction A3 had to cut** [QUOTE, `A3 §0:26-28`]: "APCG §3.2 derives the pseudonym **deterministically** — `pseudonym = wordpair(SHA-256(publicKey)[0:4])` — from **one persistent keypair per user** ... **A single persistent pseudonym and per-passage unlinkability are mutually exclusive by construction.**"

### The three candidate cryptographic architectures (as A3 framed them; `A3 Finding 2:111-216`)
[QUOTE of the 6-axis comparison table, `A3:207-216`; adversary taxonomy `A3:107-109`: *other users* / *operator* (APCG §3.1 rates only "Strong", not absolute) / *subpoena* (Moderate).]

| Axis | **(a)** persistent key + server tier-label | **(b)** HD-derived per-passage keys + ZK reputation | **(c)** independent per-passage keys |
|---|---|---|---|
| Unlinkable vs **other users** | Strong | Strong | Maximal |
| Unlinkable vs **operator** | **None** (server holds map) | **Strong** | Maximal |
| Sybil-resistance | Strong | Strong (issuance is the bottleneck) | **Weakest** (anon-tier only) |
| Reputation portability | Native (server-bound) | **Strong** (cryptographic ZK) | N/A |
| Key recovery burden | = APCG today (Low–Med) | **Worst** (single root; re-issuance) | Trivial |
| Server trust required | **High** | Lowest | Lowest |
| Phase-1 implementability | High | Low (in-browser ZK stack) | High |

- **(a) mechanism** [QUOTE, `A3:111-124`]: single persistent keypair, server accrues reputation to it, "**the rendered page never shows the global pseudonym**" — server emits a fresh per-passage display name from a server-side map `(stable_id, passage_id) → display_name` + a tier label with no identifier. Failure mode: the "**trust-the-server**" pattern — "fails **closed against other users, open against the host**" (`A3:144-146`).
- **(b) mechanism** [QUOTE, `A3:148-167`]: in-browser master secret; per-passage child key `k_p = HD-derive(master, p)` (BIP32-style); "the **public child keys are mutually unlinkable** without the master secret/chaincode." Reputation presented as an anonymous credential / ZK proof (Camenisch-Lysyanskaya / Idemix / AnonCreds) that "the holder of some reputation ≥ tier-T threshold is signing this passage **without revealing which reputation account**." The **only** option defeating the operator. Failure mode: "**complexity/implementability**" — "in-browser ZK proof generation is slow ... almost certainly over-engineered" for Phase 1 (`A3:178-183`).
- **(c) mechanism** [QUOTE, `A3:186-202`]: fresh independent keypair per passage, no shared root, no reputation. Sybil-weakest (every contribution effectively anon-tier 0.01). For "**one-off anonymous flags/comments, not for sustained review labor**."

### Key-custody options
[QUOTE, `A3 Finding 2`] (a): server holds the **pseudonym↔key relink map** (the KS-2 exposure). (b): the **user** holds the master secret in-browser; the server holds **no child→master map** ("subpoena yields no map because none exists", `A3:177`); reputation issued as a credential by "the governance service or a community-board issuer" (`A3:166`). (c): keys disposable, nothing custodied. **Mitigations A3 proposed to keep (a) defensible** (now insufficient for policing data per the pre-mortem): APCG §9 cryptographic deletion of the linkage entry, no-IP-logging (§3.6), and storing the relink map in a "separate, **board-consent-gated** store" (§9.2) (`A3:276-278`) — this last is exactly the mitigation the pre-mortem rejected as "part of the disease."

### ZK-reputation mechanism
[QUOTE, `A3:160-162,535-538`] Camenisch-Lysyanskaya 2001 anonymous credentials: "even if an issuer and a verifier collude, they cannot link an issued credential and a shown credential" (Idemix/AnonCreds/BBS+ lineage). The ZK layer "does not solve *who deserves a credential*, only *how to use it unlinkably*" — credential **issuance** must itself resist Sybils via vouching/org tokens (APCG §3.4) (`A3:167`). **In-browser feasibility on low-end/prepaid devices is UNVERIFIED, capped MODERATE — must benchmark before any timeline** (`A3 open-Q #2:492-495`).

### Per-passage pseudonymity mechanics (G5)
[QUOTE, `A3 Finding 3:224`] The hard requirement ("non-relinkable across passages **by other users**") is delivered by: the public/read-only payload (APCG §3.5) carrying "**only per-passage display name + tier + weight**" — the server emits the **tier LABEL, not the cross-passage id**. This is what makes the hard crypto deferrable: "the same enrichment field serves both" (a)'s server-label and (b)'s ZK-proof-of-tier (`A3:481-484`). Grounded additionally in context-collapse theory (Marwick & boyd 2011): per-passage display names resist audience-collapse and are a **net-vulnerability reducer** (PVEST Component 1) (`A3:243-251,457-462`).

### The stylometry residual
[QUOTE, `A3 open-Q #5:500-505`] "APCG §3.1 rates this **Weak**, 'not addressed architecturally'. Per-passage display names do **not** defeat stylometry — a prolific reviewer's prose can be linked across passages by an adversary doing authorship analysis. **No A3 architecture fixes this**; it is an honest residual limit." Positive probe: a mitigation would look like "client-side style-normalization or per-passage length caps; neither is proposed, and both fight usability." A3 filed this **[LOW]**; the pre-mortem (KS-3) elevated it to a **named headline residual for the write layer** because the reward gradient maximizes the exposed (prolific) population.

**A3's Phase-1 recommendation (NOW SUPERSEDED for policing data):** A3 recommended "**(a) for Phase 1, with a documented migration seam to (b); never (c) for review labor**" (`A3 Finding 3:222`), with the explicit caveat that "**if ... the operator is judged to be inside the threat boundary, the recommendation flips to prioritizing (b)**" (`A3:273-274`). The pre-mortem ruled the operator IS in-boundary for policing data → (a) rejected for any write path (see §2 G1).

---

## 4. A5 INTEGRATION SPINE (`research/A5-integration.md`)

### WHERE participatory write-data is meant to live — the two-model split (the spine's core insight)
[QUOTE, `A5 F4.1:388-394` + `F8 Option 3:619-648`] "**VCITE enrichment is the *public read-model*; the APCG service is the *private write-model*.**" They meet at one place APCG already specifies: the read-only API (§3.5: "returns only content IDs, confidence scores, pseudonyms, and decision outcomes").
- **What crosses INTO `enrichment` (public, additive, hash-inert):** per-passage pseudonyms (display handles only), comment bodies, evidence types, diffs, accepted-revision summaries, aggregate `validation.depth`+`depth_tier`, decision outcomes — "all of it is, by APCG §4.5, *already meant to be public + immutable*" (`A5:413-415`). [QUOTE]
- **What NEVER crosses (stays in the APCG MongoDB write-model, §3.5):** [QUOTE, `A5:416-421`] "public keys, raw signatures, **the pseudonym↔key map**, IP-anything ... and **any value that re-links a pseudonym across passages**." The `by_passage_pseudonym` is "a *projection* the service computes per `citation.id`" — "**what makes per-passage unlinkability enforceable at the boundary** rather than hoped-for."
- **Data-locality decision = Hybrid (Option 3), RECOMMENDED** (`A5 F8:619-648`, `DESIGN.md §5:190-193`). Option 1 (everything in enrichment) is **disqualified** — "breaks per-passage unlinkability ... and GDPR right-to-erasure ... a portable JSON that embeds signatures + a stable pseudonym *is* a re-linkable identity graph the moment it's exported" (`A5:603-606`). Option 2 (service-only) breaks the static prototype + portability. [QUOTE]
- **CRUCIAL CAVEAT the orchestrator must hold:** the hybrid keeps the relink map in the APCG write-model — and `DESIGN.md §5:192-193` flags "**the write-model's relink map is exactly the KS-2 exposure under architecture (a)**." So "additive under `enrichment.*` only" (gate G6) is fully satisfied on the VCITE side, but it does **not** by itself satisfy G1 — G1 lives in *how the APCG write-model custodies keys* (i.e., (a) vs (b)), which is outside VCITE enrichment.

### The schema shapes (canonical, D2-authoritative; `A5 F3.1-F3.4:242-382`)
[QUOTE] Three NEW flat sibling keys under `enrichment` (`additionalProperties:true` at L203; top-level is `additionalProperties:false` at L42 — "additive" MUST nest under `enrichment`, `A5 F3.0:214-225`):
- `enrichment.validation` = `{source_of_validation[], depth, depth_tier{reputation_bearing, pseudonymous, anonymous, ai:0.0}, intensity, contributions[]{tier, weight, at, by_passage_pseudonym}, last_validated}`. **AI-at-0 is STRUCTURAL** — "there is **no field inside `validation.contributions[]` for an AI vote to land in**, *even if code is buggy*" (`A5 F3.1:283-288`, `F4.4:464-466`).
- `enrichment.discussion` = `{thread_id, comment_count, open_proposals, status, comments[]}` — a **bounded read-model projection**, not the canonical store (`A5 F3.2:298-328`).
- `enrichment.revisions` = `{proposed[], accepted[]}` (`A5 F3.3:330-369`).

### The "mint NEW VCITE on accepted revision" rule
[QUOTE, `A5 F3.3:362-367` + `F5:493-514`] "An *accepted* text revision changes the passage wording → a **new hash** → a **new `id`**. So `enrichment.revisions.accepted[]` records a **lineage between two citation objects** (`supersedes_vcite_id` → `result_vcite_id`), it does **not** mutate `text_exact`/`hash` of an existing object (that would violate FROZEN §4/§5). The old object remains verifiable against its `archive_url`; the new object is what the live shell displays." Recommended continuity mechanism = **Option F5-A lineage pointer** (keeps VCITE's "id ⇐ hash" invariant; both wordings stay hash-verifiable). **Depth carry-over on revision is an UNRESOLVED governance question** (reset to 0 vs carry discounted) — belongs to the community board, not the data model (`A5 F5:504`, open-Q #3:662).

### D1's authoritative decision on the assurance/depth model location
[QUOTE, `A5 F3.1:243-252`] "**Decision D1 (orchestrator, authoritative; A5 confirms it is correct):** the assurance/depth model gets its **own new key `enrichment.validation`** — it is NOT placed under `enrichment.verification`." A5 verified D1 independently: `enrichment.verification` is read by `renderer.py:387` + asserted across `test_renderer_enrichment.py` (5 sites) + `test_enrich.py` (overloading would collide); a grep found **zero** existing references to `enrichment.validation` (clean). Mnemonic: "`verification` = *built right* (machine, byte-exact, weight 0); `validation` = *right thing* (community-assured)." A5 owns the canonical field names; A2 owns calibration; A3 owns tier→weight + pseudonym derivation.

### Reuse posture
[QUOTE, `A5 F7:587-591`] "the spine is **mostly assembly, not invention**" — every cryptographic, rendering, re-anchoring, and additive-write primitive already exists (read line-by-line). NEW code = (1) browser selection→target handler, (2) APCG-read→enrichment **publisher**, (3) renderer additions, (4) drift→re-anchor cron. **A5 also positions this as COMPLEMENTARY, not a rebuild:** GeoPulse's own `VCITE_APCG_INTEGRATION.md` §4.3 already anticipates "Reviewer-contributed VCITE: community members can add `{captured_by:'author'}` evidence" — "**exactly my Pillar C reader-selection layer**" (`A5 F6:518-537`). A5 independently flagged the depth↔confidence tension (D3) at MODERATE and **corrected A1's orphaning citation** (`A5 F2b:169-178`).

---

## 5. A6 AUDIT — top unresolved risks (`research/A6-audit.md`)

**Audit posture:** A6 found **CRITICAL — none** (no floor violation, no spec-unsafety, no manufactured CRITICAL); the package is "**strong and synthesis-ready**" once HIGH items are assigned (`A6:305,348`). Spec-safety (D1/D2), 1st-order sycophancy, 2nd-order sycophancy, and the framework bright-line/PVEST floor all scored **PASS / Nothing to report** (`A6 Findings 1,2,4,5`).

### The independent audit's top unresolved risks — the 5 HIGH items (`A6 CLOSING (a):307-312`, `Finding 8d:248-262`)
All are **cross-cutting / synthesis-or-build obligations, not pillar defects**:
1. **Operator-as-adversary launch-gate (GTFO-ICE).** [QUOTE, `A6 Finding 7 lens-6:226`] The data-ethics steward "**would block launch** until the operator-as-adversary mitigations are concrete, not deferred ... for *policing data specifically* the framework treats it as non-waivable. **This is the #1 must-fix.**" (= the pre-mortem's KS-2; A6 saw it as "the engagement's central unresolved risk", `:228`.)
2. **Moderation abuse-paths / coordinated-attack response.** [QUOTE, `A6 Finding 8d:250`] "A3 specs sociocratic consent ... for *good-faith* disagreement, but NOT the **hostile** case: coordinated flooding of *proposals/comments* ... harassment via the selection→annotate affordance ... brigading the dispute panel. The weight ladder bounds *validation* flooding; it does NOT bound *comment/proposal/flag* flooding. **the biggest design hole.**" (= KS-6.)
3. **The §6 empty-room kill-test design.** [QUOTE, `A6 Finding 8d:251`] "no deliverable designs the kill-test itself (what does the empty-room failure look like, what's the falsification, what's the minimum viable participation before the feature is deemed dead?)." (= KS-1.)
4. **React production reuse base + `VCiteValidationBadge` sibling (handoff-completeness).** [QUOTE, `A6 Finding 9a:274,276`] The design was framed on the Python `renderer.py`; GeoPulse SHIPS the React layer (`VCiteBadge.tsx` etc.) that is the actual production base. "The D1 verification-vs-validation collision exists in React too ... Pillar B MUST be a NEW sibling component `VCiteValidationBadge`." VERIFIED against GeoPulse source.
5. **Anti-automation-bias sequencing absent from A2/A3 UX (HIGH for the build).** [QUOTE, `A6 Finding 9b:289`] APCG §7.3 `403 REVIEWER_ASSESSMENT_REQUIRED` (AI signal hidden until a contributing reviewer submits) — "A5 covers it; A2 and A3 — who own the badge and the forum ... do not." Data layer is safe (AI weight 0); the UX flows must add the gate. (= D4 hard constraint.)

### MODERATE items A6 flagged for synthesis (`A6 CLOSING (a):314-321`)
- (6) Correct A1's Hypothesis-orphaning citation to **Aturban, Nelson & Weigle 2015** / **~22%/53%/88%-of-orphans-unrecoverable** (A1 had wrong numbers + wrong author + a false "verified" label; A5 already caught it; conclusion unchanged) (`A6 Finding 3:116-118`).
- (7) **Resolve D3 into ONE user-facing tier vocabulary** — depth tiers (Unreviewed/Emerging/Reviewed/Well-validated) vs APCG Draft/Under-Review/Verified. [QUOTE, `A6 Finding 8b:239`] "D3's mandate ... is **NOT done by any deliverable** ... it remains **OPEN and is the single biggest unresolved UX-modeling decision**." (= KS-9; the student-learner persona breaks here.)
- (8) Align A3's stale `enrichment.participation` JSON to A5's flat-sibling D2 shapes (`A6 Finding 8a:235`).
- (9) **Non-crypto participation UX undesigned** — APCG G4 hard inclusion requirement; the architecture supports it but "the forum/validation/selection UX for a keyless vouched user is undesigned" and "the most access-constrained non-crypto users sit at the lowest 0.01 weight — a **design-justice inversion**" (`A6 Finding 6:205`, `Finding 8d:253`).
- (10) Legal / Section-230 / key-recovery UX added to the risk register (`A6 Finding 8d:254-255`).
- (11) Bridging-weight formula + M4 "needs-corroboration" copy (pull-not-push, no countdown) (`A6 LOW-1:168`).

### Persona build-gate (`A6 Finding 7:212-228`)
5 of 6 personas conditional-accept; the **data-ethics/safety steward is the only near-block**. Community-member's honest answer to "if I review 30 passages about my district, can the police figure out it's all me?" = "**other users no; the operator yes (architecture a); and a determined adversary could relink via *stylometry* regardless**" (`A6:216`). The student (KS-7) re-scored steward + community-member as **vetoes of the write path** (teacher de-escalated KS-7 to MODERATE because the gate is advisory and both personas accept the read-only surface).

**A6's verdict:** "**No pillar needs a research second-round**" — the 5 HIGH items are synthesis/HANDOFF/build obligations; the only candidate for a targeted micro-pass is the bridging-weight formula, deferrable to GeoPulse with a named owner (`A6 CLOSING (c):338`).

---

## 6. RESIDUALS / KNOWN-UNSOLVED (explicitly flagged open by the prior work)

1. **Will the write half ever ship on policing data?** [QUOTE, `DESIGN.md §10.2:280-281`] "The honest base rate is ≈65–75% it does not ship near-term. *Owner strategic call.*" The (a)-or-nothing posture for policing data is "effectively forced" (`DESIGN.md §10.1:277-279`).
2. **Stylometric cross-passage relinkage** — no architecture fixes it; an **accepted, disclosed residual**, worsened by the reward gradient (G5 / KS-3 / `A3 open-Q #5`). NOT solved, only disclosable.
3. **In-browser ZK feasibility (architecture (b)) on low-end/prepaid devices** — UNVERIFIED, capped MODERATE, "**must be benchmarked**" before (b) goes on any timeline (`DESIGN.md §4:176`, `A3 open-Q #2`).
4. **Depth ↔ APCG-confidence reconciliation (D3)** — the single biggest unresolved UX-modeling decision; no display rule yet for `confidence=Verified, depth=0` or `confidence=Draft, depth≥1.5` (`A6 Finding 8b`, KS-9). `DESIGN.md §3` (D3 display rule) proposes a fix but the orchestrator must finalize.
5. **The Sybil fix is chosen-but-unlanded** (gate G4): `DESIGN.md §3` recommends option #1 (diversity/bridging gate on top tier) but it is not implemented; "no depth-write tier above 'Emerging' is trustworthy" until it lands.
6. **Moderation abuse-response design** does not exist (only the good-faith dispute path does); funding is unestablished (Property-2 ship-block, G2).
7. **The pre-build concierge kill-test has not been run** — its null/pass is unknown; G3 is unmet by definition until it runs (`DESIGN.md §8.3`).
8. **`captured_by` schema patch** — a real VCITE defect (schema enum missing `"tool"`); BLOCKING prerequisite for any tool-minted path (T2/T4) + needs a new test vector (`DESIGN.md §10.4`).
9. **Non-crypto participation UX, key-recovery UX, legal/Section-230, cost/funding, i18n/AAVE-respecting flow, bridging-weight formula** — named, owners-unassigned (`DESIGN.md §10.5:289`, `A6 Finding 8d`).
10. **Re-anchoring ambiguity guard** — `find_passage` fuzzy@0.85 can mis-relocate a thread onto duplicate boilerplate; a duplicate-occurrence check is required before the drift→re-anchor cron moves any thread (`DESIGN.md §5:198-200`, KS-8 secondary).
11. **Depth carry-over on accepted revision** — reset-to-0 vs carry-discounted is an open community-board governance question (`A5 F5:504`).

**By construction NOT a residual (PASS):** spec-safety / G6 — participatory data is only under `enrichment.*` (`Enrichment.additionalProperties:true`; top-level `false`); hash computed over `target` only → every `enrichment.*` mutation is hash-inert; accepted revisions mint new objects; L1/L2/L3 unaffected; a renderer can strip `enrichment` (`DESIGN.md §11:292-296`, `A6 Finding 1` PASS).

---

## METHOD NOTES / NEGATIVE-CLAIM TRIANGULATION

**Files read in full for this briefing:** `DESIGN.md`, `BRIEF.md`, `HANDOFF.md`, `review/student-attack.md`, `review/teacher-student-summary.md`, `review/validation-report.md`, `research/A3-identity-forum.md`, `research/A5-integration.md`, `research/A6-audit.md` (all 352 lines, in two pages). NOT read (out of assigned scope, noted for completeness): `research/{A1,A2,A4}.md`, `prototype/index.html`, `NEXT-SESSION-PROMPT.md` — their load-bearing content is relayed via A6's audit + DESIGN.md synthesis, which cite them.

**Negative-claim triangulation for "the VCITE side keeps no usable relink map":** TRUE for VCITE `enrichment` (G6) — `A5 F8` + `DESIGN.md §11` establish enrichment carries only de-identified projections; the pseudonym↔key map lives in the APCG MongoDB write-model, never in VCITE. BUT this does NOT satisfy G1: under architecture (a) the *operator* (APCG service) still holds the map (`DESIGN.md §5:192-193`, `A3 Finding 2` table "vs operator: None"). G1 is an APCG-write-model property (a vs b), orthogonal to the VCITE-enrichment additivity property (G6). Checked: `DESIGN.md §4,§5,§8.1`, `A3 Finding 2/3`, `A5 F4.1/F8` — all consistent on this separation.

**Confidence calibration:** D1–D4 verbatim decisions = HIGH (direct quotes from `BRIEF.md §9`). Pre-mortem severities = HIGH (teacher-adjudicated AND orchestrator-source-validated in `validation-report.md`). 65–75% non-ship base rate = the pre-mortem's own estimate, adopted into DESIGN.md/HANDOFF — relayed as their figure, not independently re-derived (MODERATE as a prediction). ZK feasibility, depth-carry-over, bridging formula = explicitly UNVERIFIED/open in source, capped MODERATE.
