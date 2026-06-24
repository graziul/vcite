# R0 — Gates and Priors: Quote-Backed Reference

**Purpose.** Single source of truth for downstream agents evaluating three identity architectures
(CENTRAL / FEDERATED / SELF-SOVEREIGN) gate-by-gate against **G1–G7**, the CDSO-ladder gates **R1–R3**,
and the **Matthew effect**. Every claim below is cited `file:line` with a verbatim quote (≤25 words).
Do NOT extend a claim past what its quote supports. Items marked **NOT FOUND** were searched and absent.

**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Status:** precision extraction; no editorializing.

**Source key (abbreviations used in `file:line` cites):**

| Abbr | File |
|---|---|
| WLO | `/home/cgraziul/vcite/integration/geopulse-participation/WRITE-LAYER-OPTIONS.md` |
| DESIGN | `/home/cgraziul/vcite/integration/geopulse-participation/DESIGN.md` |
| HANDOFF | `/home/cgraziul/vcite/integration/geopulse-participation/HANDOFF.md` |
| A3 | `/home/cgraziul/vcite/integration/geopulse-participation/research/A3-identity-forum.md` |
| PREMORTEM | `/home/cgraziul/vcite/integration/geopulse-participation/review/write-layer-premortem.md` |
| VALID | `/home/cgraziul/vcite/integration/geopulse-participation/review/validation-report.md` |
| TEACHER | `/home/cgraziul/vcite/integration/geopulse-participation/review/teacher-student-summary.md` |
| ORIENT | `/home/cgraziul/vcite/integration/geopulse-participation/review/_orientation-distributed-democracy-cdso.md` |
| FRAMEWORK | `/home/cgraziul/GeoPulse/.claude/research/community-governance-framework/FRAMEWORK.md` |
| APCG | `/home/cgraziul/GeoPulse/docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md` |
| CDSO-DD | `/home/cgraziul/GeoPulse/docs/outreach/novelty-deep-dives/03-CDSO-Model.md` |
| CDSO-TK | `/home/cgraziul/GeoPulse/docs/reference/governance/CDSO_FORMATION_TOOLKIT.md` |
| SPEC | `/home/cgraziul/vcite/SPEC.md` |
| SCHEMA | `/home/cgraziul/vcite/schema/vcite.schema.json` |

---

## G1 — No operator/single-party relink map; attorney-signable (DOMAIN-DEPENDENT)

**Definition (one line).** No operator/single-party-held pseudonym↔key relink map reachable by subpoena,
breach, or bankruptcy; board consent is insufficient; the specific design must be signable by an external
digital-rights attorney. **G1's launch-blocking FORCE is a function of the threat model / domain** — on a
domain naming no officer/incident/community member, that force is absent.

**Primary source + quote:**

- **WLO:36** — defines the gate:
  > "G1 — No operator/single-party-held relink map reachable by subpoena, breach, or bankruptcy. Board consent is *not* sufficient"
- **WLO:36** — attorney-signable requirement:
  > "Must be **signable by an external digital-rights attorney** (FRAMEWORK §8 item 4b)."
- **DOMAIN-DEPENDENCE — FRAMEWORK:41** (the threat model is what makes the base launch-blocking):
  > "For policing data, the GTFO-ICE threat model (§2.5 / V7) is what makes this base **launch-blocking**."
- **DOMAIN-DEPENDENCE — WLO:48** (Option A thesis; the force is absent off-domain):
  > "On a domain naming no officer/incident/community-member, that force is absent."
- **WLO:48** (full mechanism of the domain claim):
  > "The launch-blocking force of G1/G2 is a property of the **threat model**, which is a function of the **domain**"

**What CLEARS it.** Architecture (b) local-first + ZK; architecture (c) one-off / genuine non-colluding
threshold-MPC custody; OR a re-scoped threat model (a domain naming no officer/incident/community member,
where the launch-blocking force is absent). The specific design must be attorney-signable (FRAMEWORK §8 item 4b).
WLO:36: *"Acceptable solutions: arch (b) local-first + ZK; arch (c) one-off keys; genuine non-colluding threshold/MPC custody; re-scoped threat model."*

**What FAILS it.** Architecture (a) operator-derivable key→pseudonym map (APCG §3.2); a single-partner
plaintext map (relocates the risk, does not remove it — WLO:108); board consent alone (subpoena/bankruptcy
bypass — 23andMe). WLO:36: *"Currently UNMET: APCG §3.2 is architecture (a) (operator-derivable key→pseudonym)."*

**CENTRAL/FEDERATED/SELF-SOVEREIGN mapping (for downstream).** CENTRAL ≈ arch (a) → FAILS on a
police/officer threat model, but the FORCE is domain-relative: on a domain naming no officer/incident/community
member the same architecture is not launch-blocked (WLO:48). FEDERATED ≈ arch (c) threshold custody → defeated
by same-jurisdiction coordinated subpoena (WLO:108). SELF-SOVEREIGN ≈ arch (b) operator-blind → only architecture
that clears G1 for policing data by construction (WLO:74, WLO:82).

---

## G2 — Property-2 funded-moderation HARD SHIP-BLOCK (who pays for moderation labor)

**Definition (one line).** A domain may not ship if its minimum socioemotional/safety floor requires
*unfunded* human labor; the guaranteed floor must be code-enforced / zero-labor, and human-labor mechanisms
(co-review, crisis/abuse response) are best-effort and may not ship until staffed.

**Primary source + quote:**

- **FRAMEWORK:152** — the verbatim ship-block (Property-2 hard constraint):
  > "a domain may not ship if its minimum socioemotional/safety floor requires unfunded human labor."
- **FRAMEWORK:178** — human-labor mechanisms gate:
  > "A domain that *needs* these to meet the floor may not ship until they can be staffed"
- **WLO:37** — operational restatement + brigading scope:
  > "human-labor mechanisms (co-review, crisis/abuse response) are **best-effort** and **'may not ship until they can be staffed'**"
- **PREMORTEM:34** (the harm the gate targets — single targeted annotation, not just astroturf):
  > "the News Genius failure mode (targeted abusive annotation on a passage naming a real officer/community member, live before any human sees it)"

**What CLEARS it.** A code-enforced/zero-labor floor (caps, cooling, one-click opt-out, no-decay, async+WCAG)
so no unfunded human labor is required; OR a named, funded, mission-aligned partner staffing the human-review
labor (Option C's G2 unlock — FRAMEWORK:178 "staffed"; WLO:109). Must also bound dispute-panel brigading AND a
single targeted abusive annotation (WLO:37).

**What FAILS it.** A no-queue immediately-visible annotate surface over policing data whose safety floor needs
*unfunded* stewards; volunteer goodwill (Mastodon failure mode — WLO:109); Option B's co-sign/revocation safety
judgment performed by unfunded pseudonymous volunteers (B-KILL-2 — PREMORTEM:126: *"the safety judgment ... is unfunded human labor, which Property-2 forbids"*).

---

## G3 — Pre-build empty-room / concierge kill-test (proven demand before build)

**Definition (one line).** Before building any write path, run a Tier-0 concierge kill-test on a real passage;
PASS = ≥1 unaffiliated participant acts safely; a null result is a KILL (ship read-only and stop), NOT an
iteration; 4 operational definitions must be pre-registered + timestamp-published before the window.

**Primary source + quote:**

- **FRAMEWORK:226** — the kill-test + null=kill + pre-registration:
  > "If it cannot surface ≥1 unaffiliated participant who acts safely, the substrate is not built ... A null result is a kill, not a copy-tweak to iterate on."
- **FRAMEWORK:226** — pre-registration requirement:
  > "The kill-test must be pre-registered and timestamp-published before the validation window opens"
- **FRAMEWORK:229** — null kills the grail, not IDEP's value:
  > "if it fails, the substrate sits empty ... so this kills the *grail claim*, not IDEP's value"
- **WLO:38** — operational restatement + 4 ops-defs + sunk-cost watch-item:
  > "PASS = ≥1 unaffiliated participant acts safely; **null = KILL, not iterate** ... pre-register + timestamp-publish 4 operational definitions"

**What CLEARS it.** ≥1 unaffiliated participant acts safely in a pre-registered window run on a REAL policing
passage (the only test with transfer-validity — WLO:58 a cold-domain test has "near-zero transfer validity").

**What FAILS it.** A null result (→ KILL, ship read-only); a kill-test only on a cold domain (transfer-invalid
for policing); relabeling a null as a "recruitment problem" (sunk-cost watch-item, WLO:38, FRAMEWORK:275).

---

## G4 — Sybil-resistant top tier (diversity/bridging or costly issuance, NOT headcount)

**Definition (one line).** The top assurance tier must be gated by diversity/cross-cluster bridging OR costly
credential issuance, never by headcount; the live "15 free pseudonyms × 0.10 = 1.5 = Well-validated" hole must
be closed. (Unbuilt in all three options — APCG rate-limits flags/vouching, NOT validations.)

**Primary source + quote:**

- **WLO:39** — gate definition + the live hole + what APCG actually rate-limits:
  > "Sybil-resistant top tier via diversity/bridging (Pol.is cross-cluster) **or** costly issuance — **not headcount**. Must close the live **15×0.10 = 1.5 'Well-validated'** hole."
- **WLO:39** — the fix is unbuilt in all three (negative claim, verified):
  > "bridging is a 15%-weight *confidence* input, not a *depth-tier* gate — so the fix is unbuilt in **all three**"
- **PREMORTEM:58** (`[VERIFIED APCG §4.5:207 + §163]`) — only flags rate-limited, not validations:
  > "only **flags (3/week)** are rate-limited; **validations/ratings/comments are NOT**"
- **DESIGN:151** — until fixed, no depth tier above "Emerging" is trustworthy:
  > "no depth-write tier above 'Emerging' is trustworthy — another reason Half 2 is gated."

**What CLEARS it.** Top tier ("Well-validated") requires ≥1 reputation-bearing review OR Pol.is-style
cross-cluster bridging among contributors (DESIGN:148); OR costly/rate-limited credential issuance.

**What FAILS it.** N identical self-minted pseudonyms reaching the top tier by headcount (15×0.10=1.5);
treating flag rate-limiting as closing the hole (it rate-limits flags, not validations — PREMORTEM:58).

---

## G5 — Per-passage pseudonymity vs OTHER USERS; stylometry a DISCLOSED residual

**Definition (one line).** The hard requirement is per-passage pseudonymity against OTHER USERS;
cross-passage stylometry relinkage is an accepted, disclosed residual that may NOT be claimed "solved"; depth
is assurance-weighted (AI 0 / anon 0.01 / pseudonymous 0.10 / reputation-bearing ≤1.0).

**Primary source + quote:**

- **WLO:40** — the gate + stylometry-as-residual:
  > "Per-passage pseudonymity vs OTHER USERS is the hard requirement. **Cross-passage stylometry relinkage is an accepted, DISCLOSED residual — not solvable**"
- **DESIGN:136** — the assurance-weight ladder (verbatim numbers):
  > "anon 0.01 · pseudonymous 0.10 · reputation-bearing ≤1.0 (≈10× geometric, Douceur 2002)."
- **PREMORTEM:18** — corrected-gate yardstick:
  > "per-passage pseudonymity vs OTHER USERS only; cross-passage stylometry = DISCLOSED residual, NOT solvable."
- **A3:40** — operator vs other-users distinction (the achievable vs hard case):
  > "Per-passage unlinkability against *other users* is achievable and cheap; unlinkability against the *server/operator* is the hard and partial case."

**What CLEARS it.** A different display pseudonym per passage, non-relinkable across passages BY OTHER USERS;
stylometry residual openly DISCLOSED (not claimed solved). AI contributions weighted 0 (structural).

**What FAILS it.** Claiming stylometry is "solved" (APCG rates it "Weak — not addressed architecturally" — WLO:40);
a single persistent global handle visible across passages; placing AI signals in the depth ladder (>0 weight).

---

## G6 — Spec-safe, enrichment-only; identity is NOT a captured_by value

**Definition (one line).** All participatory data is additive under `enrichment.*` only; the hash is computed
over `target` so every enrichment write is hash-inert; the FROZEN set is untouched; identity is NOT a
`captured_by` value (the enum is `author|tool|model`, FROZEN); `Enrichment.additionalProperties:true` but
top-level `additionalProperties:false`. PASS by construction.

**Primary source + quote:**

- **SCHEMA:33-36** — `captured_by` enum is FROZEN to author|tool|model (NO identity value):
  > `"captured_by": { "type": "string", "enum": ["author", "tool", "model"], ... "(SPEC §4.1, FROZEN enumeration)" }`
- **SPEC:100** — `captured_by` values per spec §4.1:
  > "Values: `\"author\"` \| `\"tool\"` \| `\"model\"`. Supports attribution transparency for AI-generated citations."
- **SCHEMA:42** — top-level object is closed (`additionalProperties: false`) — appears at the top-level properties block.
- **A3:67-68** — the asymmetry that makes participatory data legal: `Target` is closed, `Enrichment` is open:
  > "`Target` | **`false`** ... **No forum, identity, or weight field may be added to `target`.**" and "`Enrichment` | **`true`** | All participatory data ... attaches under `enrichment.*`"
- **WLO:41** — G6 PASS-by-construction restatement:
  > "Participatory data additive under `enrichment.*` only (Enrichment `additionalProperties:true`; top-level `false`); hash computed over `target` only → hash-inert"

**What CLEARS it.** Identity/validation/discussion/revision data living ONLY under `enrichment.*`; an accepted
text revision mints a NEW VCITE object (`supersedes_vcite_id → result_vcite_id`), never mutating
`text_exact`/`hash`; no new top-level field; identity expressed as enrichment metadata, never as `captured_by`.

**What FAILS it.** Adding an identity value to the `captured_by` enum (FROZEN — would require SemVer major bump);
adding any field to `target` (closed); mutating `text_exact`/`hash` on revision; a top-level additive field
(top-level is `additionalProperties:false`).

**NOTE for downstream — identity registry must be enrichment-side.** The `captured_by` enum is FROZEN at
`author|tool|model` with NO identity/contributor value (SCHEMA:35, SPEC:100). Any identity-registry architecture
that needs to record a contributor identity MUST do so under `enrichment.*` (open), never by extending
`captured_by` or `target` (both closed/frozen). This is the single hardest spec constraint on an identity layer.

---

## G7 — Design-justice / PVEST / WCAG / data-sovereignty / honest-status / beneficiary-test floor

**Definition (one line).** A code-enforced design-justice/PVEST floor: WCAG 2.1 AA + async-first; NO
gamification (streaks/points/decay/countdowns/leaderboards — beneficiary test: who benefits if the user
complies?); penalty-free "not right now" + no-decay-on-absence; honest status (depth 0 = neutral "Unreviewed,"
never red); data-sovereignty needs MATERIAL mechanisms; a non-crypto vouching path that does not park
low-resource users at bottom weight.

**Primary source + quote:**

- **WLO:42** — full gate definition + the design-justice inversion:
  > "WCAG 2.1 AA + async-first are **code-enforced floor** items ... No streaks/points/decay/countdowns/leaderboards (beneficiary test: *who benefits if the user complies?*)"
- **WLO:42** — material sovereignty + the non-crypto inversion:
  > "Data-sovereignty needs **material** mechanisms ('board seats without infrastructure control is advisory theater'). Non-crypto org-vouching path that does **not** park low-resource users at bottom weight"
- **PREMORTEM:20** — corrected-gate yardstick for G7:
  > "WCAG 2.1 AA + async code-enforced; no gamification (beneficiary test); 'not right now' + no-decay; honest status; data-sovereignty MATERIAL mechanisms"

**What CLEARS it.** WCAG 2.1 AA + async-first code-enforced; no gamification mechanics; penalty-free opt-out;
no-decay; honest neutral status; material data-sovereignty; an inclusive non-crypto path not floored at 0.01.

**What FAILS it.** Streaks/points/leaderboards/countdowns (forbidden by beneficiary test); board seats without
infrastructure control ("advisory theater"); a design that parks low-resource/prepaid-device users permanently
at anon 0.01 weight (the design-justice inversion — Option B builds this by construction, WLO:88).

---

## R1 — CDSO-ladder gate: DARK-until-threshold

**Definition (one line).** No rung opens (informational OR police) until the governing board crosses a stated
threshold (minimally ≥ functional majority of seats filled) AND ≥1 real CDSO is operating and has consented to
report back. No board, no rung.

**Primary source + quote:**

- **WLO:222** — the gate as authored into the ladder:
  > "No rung opens — *informational or police* — until the governing board crosses a **stated threshold** ... **AND ≥1 real CDSO is operating and has consented to report back**"
- **ORIENT:66** (quoting programme `council/SYNTHESIS.md:163` BR-6 — upstream primary):
  > "Keep WS-4 (product menu) **DARK** until the operational board crosses a stated threshold (minimally: ≥ functional majority of seats filled) AND ≥1 real CDSO is operating and has consented to report back."
- **ORIENT:87** — decision-relevance (no opening legitimate before it):
  > "No opening — informational OR police — is legitimate before the board threshold + ≥1 consenting real CDSO"

**Upstream primary location:** `/home/cgraziul/ResearchOr/.scratchpad/distributed-democracy-programme/council/SYNTHESIS.md:163`
(BR-6) + `00_CHARTER.md:59` (Charter D-D). Quoted verbatim in ORIENT:66 (which is the file I read).

**What CLEARS it.** A community-led board crossing its stated seat threshold AND ≥1 real CDSO operating + consenting to report back.

**What FAILS it.** Opening any rung while the board is below threshold or no real CDSO exists ("the product menu stays dark until a community-led board exists to turn it on" — WLO:222).

---

## R2 — CDSO-ladder gate: placebo-null BLOCKING gate (+ live HALT)

**Definition (one line).** A rung's "the community validated this" signal must be referent-backed, not
metric-backed: random/bot micro-acts must NOT yield coordination structure above chance. If manufactured/
astroturfed activity is indistinguishable from real validation, the rung HALTS. No points/streaks/leaderboards
as the source of meaning.

**Primary source + quote:**

- **WLO:223** — the gate as authored + the halt condition:
  > "random/bot micro-acts must **not** yield coordination structure above chance ... If the placebo-null fails ... the rung **halts**. Most dangerous on contested police content."
- **ORIENT:83** (quoting programme `SYNTHESIS.md:184` + `:349` — upstream primary):
  > "**Placebo-act null test (blocking gate):** ... random/bot micro-acts must NOT yield coordination structure above chance." + "**Live HALT trigger on WS-4 if placebo-null fails**."
- **ORIENT:83** (B-9, referent-backed not metric-backed):
  > "signal must be **referent-backed, not metric-backed** (no points/streaks as the meaning source); 'success is **coordination-change, never engagement volume**.'"

**Upstream primary location:** `distributed-democracy-programme/council/SYNTHESIS.md:184` (blocking gate) + `:349`
(live HALT) + `00_CHARTER.md:45` (B-9). Quoted verbatim in ORIENT:83.

**What CLEARS it.** A validation signal where real coordination structure is statistically distinguishable from random/bot micro-acts (referent-backed), and success is measured as coordination-change on a real referent.

**What FAILS it.** Manufactured/astroturfed activity indistinguishable from real validation (→ HALT);
engagement-volume/points/streaks as the meaning source (metric-backed). This ALSO satisfies G7's beneficiary test (WLO:223).

---

## R3 — CDSO-ladder gate: IRB wall

**Definition (one line).** No real-human participation or report-back on any rung precedes IRB. The wall keeps
the design honest given the substrate is itself pre-freeze.

**Primary source + quote:**

- **WLO:224** — the gate as authored:
  > "**No real-human participation or report-back on any rung precedes IRB** (programme Phase-4 gate, `00_CHARTER.md:126`)."
- **ORIENT:89** (quoting programme `00_CHARTER.md:126` — upstream primary):
  > "IRB is a HARD wall before any real-human participation/report-back (`00_CHARTER.md:126`, Phase-4 gate)."
- **(corrected 2026-06-24)** a prior `DESIGN:224` bullet here mis-cited the wall text (DESIGN.md:224 is a §6 table header, not the IRB-wall sentence); the verbatim gate text is canonical at `WLO:224` / `ORIENT:89` above, so the gate remains doubly-sourced. False pointer removed on independent source re-verification.

**Upstream primary location:** `distributed-democracy-programme/00_CHARTER.md:126` (Phase-4 gate). Quoted in ORIENT:89 / WLO:224.

**What CLEARS it.** IRB approval obtained before any real-human participation or report-back on a rung.

**What FAILS it.** Any real-human participation / report-back run before IRB.

---

## Matthew-effect / advantage-amplification — the uniform-participation-layer #1 risk

**Definition (one line).** A uniform participation layer applied to a heterogeneous population AMPLIFIES
pre-existing advantage (cumulative-advantage / Matthew mechanism): frictionless participation does not equalize,
it lowers the activation threshold uniformly on unequal baselines, WIDENING the absolute participation gap. Who
self-selects OUT is a named, measured outcome of every rung — not an afterthought.

**Primary source + quote:**

- **WLO:273** — named as the strongest, most decision-relevant programme risk:
  > "a uniform participation layer **widens the absolute participation gap**, because it lowers the activation threshold uniformly on unequal baselines"
- **WLO:273** — the design response (who-opts-out is measured):
  > "**who self-selects OUT is a named, measured outcome** of every rung, not an afterthought."
- **ORIENT:79** (quoting programme `council/DEVPSYCH.md:99` — upstream primary, verbatim):
  > "a uniform participation layer applied to a heterogeneous population **will amplify pre-existing developmental advantage** — the cumulative-advantage / Matthew mechanism"
- **ORIENT:79** — police-content decision-relevance (wrong skew):
  > "For police-content validation, the participants who show up may be the already-resourced — exactly the wrong skew for contested police data."

**Upstream primary location:** `distributed-democracy-programme/council/DEVPSYCH.md:99` (the Matthew quote) →
became B-10 advantage-neutrality (`00_CHARTER.md:46`) + SR-2 (`SYNTHESIS.md:240-242`). Quoted in ORIENT:79 / WLO:273.

**What CLEARS it (for an identity architecture).** An architecture whose participation/assurance design does NOT
lower the activation threshold uniformly on unequal baselines, AND which instruments who self-selects out as a
measured outcome. (SR-2 reword: "without coercion AND **without amplifying differential capacity**" — ORIENT:79.)

**What FAILS it.** A uniform frictionless participation layer on unequal baselines (widens the gap); an
identity/assurance design that advantages the already-resourced (e.g. capable-device privacy in Option B while
prepaid users sit at 0.01 — the design-justice inversion, which is the Matthew effect realized at the identity layer).

---

## The architecture (a)/(b)/(c) crux

**Definition (one line).** Three identity architectures for per-passage unlinkability: **(a)** persistent key +
server-held relink map emitting only a per-passage tier label (operator holds the map); **(b)** HD-derived
per-passage keys + ZK reputation proof (operator holds NO map — operator-blind); **(c)** independent per-passage
keys / partner-or-threshold custody (maximal privacy or relocated/threshold custody, no portable reputation).

**Primary source + quote (definitions):**

- **A3:111** (heading) + **A3:117-119** (mechanism) — (a) = operator-held map → per-passage label:
  > "the server emits ... a **fresh per-passage display pseudonym** drawn from a server-side random map `(stable_id, passage_id) → display_name` and ... a **tier label**"
- **A3:148-149** — (b) mechanism (HD-derived per-passage keys + ZK, operator-blind):
  > "the client derives a child keypair `k_p = HD-derive(master, p)` ... The **public child keys are mutually unlinkable** ... an **anonymous credential / ZK proof**"
- **A3:185-186** — (c) mechanism (independent per-passage keys, no reputation):
  > "Client generates a **fresh, independent keypair per passage** (no shared root). Each contribution is its own island. No reputation accrues anywhere."
- **DESIGN:163-169** — the 6-axis comparison table (a vs b vs c); key rows: "Unlinkable vs operator: (a) None / (b) Strong / (c) Maximal"; "(a) operator holds map."

**THE CORRECTION (a is attorney-UNSIGNABLE for policing; recommended at single-project scope for non-sensitive):**

- **A3:222** (heading) + **A3:224** (recommendation prose) — A3's ORIGINAL recommendation, scoped to single-project / server "trusted not to publish":
  > "ship architecture (a) — persistent key + per-passage display pseudonym + tier-label-only public payload — for the Phase-1 handoff"
- **A3:138** — (a)'s explicit cost: the server is trusted not to publish the map:
  > "The server is *trusted not to publish the relink map.*"
- **DESIGN:171-172** — the CORRECTION: (a) REJECTED for any write path on policing data:
  > "for **policing data, architecture (a) is rejected for any write path** — its operator-held relink map is the GTFO-ICE exposure (KS-2; 23andMe)."
- **DESIGN:268** — the attorney-unsignable framing (8.1):
  > "the digital-rights attorney the framework *requires* before third-party participation on policing data (§8 item 4b) cannot sign architecture (a)."
- **VALID:21** (KS-2 CONFIRMED against FRAMEWORK §2.5 / §8 item 4b):
  > "architecture (a)'s operator-held relink map is non-signable by the required attorney for policing data ... **CONFIRMED.**"

**Single-party / threshold (c) caveats:**
- **WLO:108** — a single partner plaintext map does NOT clear G1; threshold defeated by same-jurisdiction subpoena:
  > "A *single* partner holding a plaintext map is 'just as subpoenable as GeoPulse' ... Threshold custody is defeated by **coordinated same-jurisdiction subpoena**"
- **DESIGN:184** — clean (c) no-map variant IS option B:
  > "a *single*-partner plaintext map does NOT clear G1 ... The only *clean* variant (no-map issuance) **is** Option B."

**Crux summary for downstream (CENTRAL/FEDERATED/SELF-SOVEREIGN).**
| Arch | = registry type | vs operator | Policing-data verdict |
|---|---|---|---|
| **(a)** persistent key + server map | CENTRAL | **None** (operator holds map) | attorney-UNSIGNABLE for policing; OK only at single-project scope, non-sensitive, server "trusted not to publish" (A3:138, A3:222) |
| **(b)** HD keys + ZK | SELF-SOVEREIGN | Strong | only architecture clearing G1 for policing by construction (DESIGN:182) |
| **(c)** independent / threshold | FEDERATED | Maximal (independent) / threshold | single-partner map launders risk; threshold defeated by coordinated subpoena; clean no-map = (b) (WLO:108) |

---

## Zooko's triangle / petname framing (WLO §11)

**Definition (one line).** The identity requirement is a trilemma mapped onto Zooko's triangle (Wilcox-O'Hearn
2001): of decentralized / secure / human-meaningful, pick ~2 — operator-blind ≈ decentralized, usable
pseudonyms ≈ human-meaningful, Sybil-resistant ≈ secure. The escape is PETNAMES (Stiegler/Miller): drop GLOBAL
human-meaningful names, keep CDSO-LOCAL trusted pseudonyms (per-community identity scoping).

**Primary source + quote:**

- **WLO:259-262** — the trilemma mapping:
  > "of *decentralized / secure / human-meaningful*, pick ~2. - **operator-blind** ≈ *decentralized* ... - **usable pseudonyms** ≈ *human-meaningful* ... - **Sybil-resistant** ≈ *secure*"
- **WLO:264** — why you cannot maximize all three (the operator-blind + usable + Sybil-resistant bind = the G1 relink map):
  > "Sybil-resistant + usable tends to require an operator who can see/link identities — exactly the **G1 relink map**."
- **WLO:266** — the petname escape:
  > "**The escape is petnames (Stiegler/Miller): drop GLOBAL human-meaningful names; keep CDSO-LOCAL trusted pseudonyms.**"
- **WLO:266** — the cap (conjecture, not proof):
  > "Zooko's triangle is a conjecture, partly defeasible ... a strong heuristic, not a proven impossibility (MODERATE on the impossibility"

**What this means for downstream.** Per-community (CDSO-local) identity scoping dovetails with the per-CDSO
ladder; identity is scoped to the same unit that governs opening, and composes with (b)'s mechanism (HD-derived
per-passage keys, ZK reputation-tier proofs) at the police-content rung (WLO:266). Cap: HIGH on the framing's
existence/content, MODERATE on the impossibility (it is a defeasible conjecture).

---

## The beneficiary test (FRAMEWORK) — "scaffolding vs forbidden"

**Definition (one line).** The bright line on manipulation is a beneficiary/function test, not a category test:
*who benefits if the user complies?* Reviewer's wellbeing → scaffolding (permitted); platform's activity →
manipulation/forbidden, regardless of form.

**Primary source + quote:**

- **FRAMEWORK:51** — the test, verbatim:
  > "*who benefits if the user complies? Reviewer's wellbeing → scaffolding; platform's activity → manipulation, regardless of form*"
- **FRAMEWORK:51** — what it forbids vs permits:
  > "Forbids streak counters, decay timers, variable-ratio rewards, guilt prompts, friction-padded exit; permits calendar-fact cadences, free exit, co-review, persistent opt-outs, no-decay-on-absence."
- **FRAMEWORK:130** — the harm threshold (Theranos line) — when curated confidence becomes forbidden:
  > "It becomes *forbidden* only when a false belief induces someone to take an action that exposes them to harm they would have avoided with the truth"

**What CLEARS it (scaffolding).** A mechanism whose beneficiary is the user/reviewer's wellbeing or informed
choice (calendar-fact cadences, free penalty-free exit, co-review, persistent opt-outs, no-decay, a tier LABEL
that helps readers weight evidence).

**What FAILS it (forbidden).** A mechanism whose beneficiary is platform activity/metrics (streaks, decay timers,
variable-ratio rewards, guilt prompts, friction-padded exit, leaderboards, a cumulative public score on a person).

---

## The roadmap pattern — WLO §6 "cheapest-decisive-step first" (one-line path)

**Definition (one line).** The recommendation is not a single architecture or a stack but an ORDERING whose first
step is the cheapest and most decisive: run the policing kill-test now; on a PASS pursue B (G1) + C (G2) in
parallel; treat the B↔C blindness-vs-moderation reconciliation as the gating open problem; if null/no-partner,
ship read-only honestly.

**Primary source + quote (the one-line path verbatim):**

- **WLO:150** — the one-line path:
  > "*Run the policing-data kill-test now (A-discipline + C-recruitment — cheap, decisive); on a PASS, pursue B's ZK-spike (G1) and C's funded-partner (G2) in parallel; treat the B↔C blindness-vs-moderation reconciliation as the gating open design problem; and if the kill-test is null or no partner commits, ship read-only honestly — the framework's own directed outcome, not failure.*"
- **WLO:137** — the framing (ordering, cheapest first):
  > "an **ordering**, whose first step is the cheapest and most decisive"
- **WLO:140** — Phase 0 is the highest-expected-value step:
  > "This is the highest-expected-value step in the entire analysis: near-zero cost, gates everything downstream"
- **PREMORTEM:261** — independent restatement (same one-line path):
  > "Run the policing-data kill-test now (A-discipline + C-recruitment, cheap, decisive); on a PASS, pursue B's ZK-spike and C's funded-partner in parallel"

**What this means for downstream.** For an identity-architecture decision, the roadmap pattern says: do NOT
commit to a heavy architecture (B's ZK build / C's funded MOU) before the cheap decisive gate (the kill-test)
passes; the architecture choice is downstream of demand-proof, and is "a conscious choice of which conjunct to
relax" (WLO:148), per-rung and per-CDSO under the ladder.

---

## The bright line §1B (FRAMEWORK) — the one invariant

**Definition (one line).** The framework's architecture is ONE non-negotiable invariant — socioemotional health,
standing on a legal/safety base — NOT a list of co-equal gates. G1–G7 are valid OPERATIONAL gates DERIVED from
it (several are consequences of the single beneficiary test), not the framework's own taxonomy.

**Primary source + quote:**

- **FRAMEWORK:39** — the invariant + its legal/safety base (the §1B header):
  > "**(B) The non-negotiable invariant — socioemotional health — standing on a legal/safety base.**"
- **FRAMEWORK:43** — why it is the invariant (verbatim owner statement):
  > "*a framework for pro-social self-organization that does not protect socioemotional health is an anti-social system for pro-social efforts.*"
- **FRAMEWORK:45** — foundational, not co-equal:
  > "The relationship is **foundational, not co-equal**: safety (legal) is the base; socioemotional health is the work built on it."
- **G1–G7 are DERIVED, not the framework's taxonomy — WLO:34:**
  > "the *framework's* own architecture is **one invariant — socioemotional health on a legal/safety base — + nine exemplary commitments**, not seven co-equal gates; G1–G7 are valid operational gates derived from it ... Do not present G1–G7 as the framework's own taxonomy."
- **DOMAIN-DEPENDENCE restated at the invariant level — FRAMEWORK:41:**
  > "For policing data, the GTFO-ICE threat model (§2.5 / V7) is what makes this base **launch-blocking**."

**What this means for downstream.** The ONE invariant is socioemotional health on a legal/safety base. G1–G7 are
the operational yardstick derived from it for the write/identity layer; R1–R3 are the CDSO-ladder gates; the
Matthew-effect is the substrate programme's #1 named risk. An identity architecture must be evaluated against
all of these, but the invariant is the thing that cannot be relaxed — and its launch-blocking FORCE is
domain-dependent (absent on a domain naming no officer/incident/community member; FRAMEWORK:41 + WLO:48).

---

## Coverage summary (what was found vs NOT FOUND)

| # | Item | Status | Key cite |
|---|---|---|---|
| 1 | G1 + domain-dependence | FOUND | WLO:36; FRAMEWORK:41; WLO:48 |
| 2 | G2 funded-moderation ship-block | FOUND | FRAMEWORK:152, :178; WLO:37 |
| 3 | G3 empty-room kill-test | FOUND | FRAMEWORK:226, :229; WLO:38 |
| 4 | G4 Sybil top tier | FOUND | WLO:39; PREMORTEM:58 |
| 5 | G5 per-passage pseudonymity + weights | FOUND | WLO:40; DESIGN:136 |
| 6 | G6 spec-safe / captured_by | FOUND | SCHEMA:35; SPEC:100; A3:67-68 |
| 7 | G7 design-justice/PVEST | FOUND | WLO:42; PREMORTEM:20 |
| 8 | R1 DARK-until-threshold | FOUND | WLO:222; ORIENT:66 (→ SYNTHESIS.md:163) |
| 9 | R2 placebo-null BLOCKING | FOUND | WLO:223; ORIENT:83 (→ SYNTHESIS.md:184) |
| 10 | R3 IRB wall | FOUND | WLO:224; ORIENT:89 (→ 00_CHARTER.md:126) |
| 11 | Matthew-effect | FOUND | WLO:273; ORIENT:79 (→ DEVPSYCH.md:99) |
| 12 | Architecture (a)/(b)/(c) crux + correction | FOUND | A3:111-186; DESIGN:171-172; VALID:21 |
| 13 | Zooko-triangle / petnames | FOUND | WLO:259-266 |
| 14 | Beneficiary test | FOUND | FRAMEWORK:51 |
| 15 | Roadmap "cheapest-decisive-first" | FOUND | WLO:150 |
| 16 | Bright line §1B (one invariant) | FOUND | FRAMEWORK:39, :43, :45; WLO:34 |

**Negative-claim note (G4, G6).** Two "absence" claims were verified by triangulation rather than asserted:
(i) the G4 fix is UNBUILT in all three options — confirmed because APCG rate-limits only flags/vouching, NOT
validations (PREMORTEM:58 `[VERIFIED APCG §4.5:207 + §163]`; WLO:39); (ii) identity is NOT a `captured_by` value
— confirmed because the enum is FROZEN to exactly `["author","tool","model"]` (SCHEMA:35) and the top-level object
is `additionalProperties:false` (SCHEMA:42), so no identity field can be added top-level; identity must live under
`enrichment.*` (open — A3:68).

**Upstream-primary caveat.** Items R1/R2/R3/Matthew quote the distributed-democracy programme files
(`/home/cgraziul/ResearchOr/.scratchpad/distributed-democracy-programme/{council/SYNTHESIS.md, council/DEVPSYCH.md, 00_CHARTER.md}`).
Those files were NOT in this agent's read set; the verbatim quotes are taken from ORIENT (which read them in full
and tags them `[QUOTE]`) and from WLO §§9-12 (which authored the gates from them). The `file:line` to the
programme files is recorded so a downstream agent can re-verify at source if needed.

**Nothing was NOT FOUND.** All 16 items resolved to a primary `file:line` + verbatim quote.
