# Teacher-Student Adversarial Pre-Mortem — Joint Adjudicated Summary

**Mode:** ResearchOr teacher-student stress-test. **Date:** 2026-06-01.
**Target:** `/home/cgraziul/vcite/integration/geopulse-participation/DESIGN.md` (synthesis, 2026-06-01).
**Student attack:** `review/student-attack.md` (9 kill-shots). **Teacher (adjudicator):** this document.
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Primaries verified:** `FRAMEWORK.md` (§0/§2.5/§5/§6/§8), `PARTICIPATORY_GOVERNANCE_DESIGN.md`
(§3.1/§3.2/§3.4/§4.4/§4.5/§5.1/§6.1/G1), `VCITE_APCG_INTEGRATION.md` (§4.3/§7.3), `research/A6-audit.md`,
`research/A2-badges.md`, `research/A3-identity-forum.md`, `schema/vcite.schema.json`, `tools/verify.py`.
**External claims web-verified:** 23andMe Ch.11 + 28-AG suit; Douceur 2002 Sybil; stylometric de-anon.

---

## 1. Adjudicated verdict (one paragraph)

The student's central thesis survives adjudication and is **upheld**: the engineering is sound and the
read-only half is strong, but the design **mis-frames which half of itself is real**. For policing data,
the framework's own non-waivable safety base (FRAMEWORK §2.5:41) plus its own 23andMe lesson (§2.5:124,
**web-confirmed**) make architecture (a)'s operator-held relink map non-signable by the digital-rights
attorney the framework requires (§8 item 4b) — so "ship (a) for Phase 1" (DESIGN §4) is the one architecture
the launch-gate must reject, **not** a defensible default with a migration seam. And the §8.3 empty-room
kill-test, as DESIGN.md wrote it (placed after T3 in §9), is **circular** — it cannot run until the write
path it gates is already built, inverting FRAMEWORK §6's cheap pre-build kill into an expensive post-launch
validation whose sunk cost destroys the decision-maker's ability to accept a null. **However**, both of the
student's two FATALs have **concrete, in-scope de-escalation paths the student itself identified and I uphold
as sufficient**: KS-1 → SEVERE once a Wizard-of-Oz/concierge window (stewards on paper, no deployed write
path) is adopted (this is exactly what FRAMEWORK §5:207's "Tier 0 only… no crypto" stage envisions); KS-2 →
SEVERE only if the design migrates the reputation tier to a board-solely-keyed cryptographic split
(effectively (a)→(b)) — absent that, the **honest conclusion is KS-2's: no architecture-(a) pseudonymous
write path ships on policing data**. The highest-impact call (KS-5) is upheld: **DESIGN.md must be re-framed
so read-only annotation + individual-data-rights is the Phase-1 PLAN and the pseudonymous write layer is the
gated, lower-probability extension** — the framework's own posture (§0:23, §5:189/196, §8 item 3) makes
read-only-first the plan, not the "scope-amputation fallback" §8.1 calls it. I **de-escalate** the student's
across-the-board "SEVERE" inflation on KS-3/KS-6/KS-7 to the severities the evidence actually supports, and
I **refute none outright** — all nine identify a real defect, but three were over-rated.

---

## 2. The nine kill-shots — student severity → teacher-adjudicated severity

| # | Kill-shot (one line) | Student | **Teacher** | Ruling / evidence |
|---|---|---|---|---|
| **KS-1** | §8.3 empty-room kill-test is circular: can't run until the write path it gates is built | FATAL | **SEVERE** (FATAL *as written*; → SEVERE with the WoZ fix) | **Upheld then de-escalated.** DESIGN §9 places the kill-test after T3; FRAMEWORK §6:226 + §5:207 place it *at/before* the static-label "Tier 0… no crypto" stage. The circularity is real as written. **But the student's own WoZ/concierge path is sufficient** (§3 ruling below): a steward-mediated paper window with **no deployed write path** satisfies §6's pre-build kill and breaks the circularity. Fixable → SEVERE, and the design gains a concrete fix. |
| **KS-2** | Board-consent-gated relink map ≠ subpoena-proof; 23andMe refutes §8.1's own mitigation; (a) unsignable on policing data | FATAL | **SEVERE** (FATAL conclusion stands unless arch changes) | **Upheld.** 23andMe is **web-confirmed and on-point** (Ch.11 2025; 28-AG objection; $305M sale of ~15M profiles). Board consent is a *governance* control; subpoena/breach/insider/bankruptcy bypass it; (a) *physically holds* the map (DESIGN §4 table: "vs operator: None"). An honest digital-rights attorney (§8 item 4b) cannot sign (a) for policing data. **De-escalation to SEVERE only via the board-solely-keyed cryptographic split** = migrating (a)→(b); absent that, KS-2's conclusion ("no (a) write path on policing data") holds. A6 lens-6 listed the board-gate as part of the *cure*; it is part of the *disease*. |
| **KS-3** | Per-passage unlinkability not delivered: weight ladder rewards the prolific output that defeats it via stylometry | SEVERE | **MODERATE** | **Upheld in substance, de-escalated in severity.** APCG §3.1 rates stylometry **"Weak — Not addressed architecturally; prolific contributors produce enough text for stylometry"** (verified). A3 itself filed this as **[LOW, UX] "accepted limitation"** (A3 §8 Q5) — the student correctly catches that DESIGN §6 still marks the tension "resolved." Stylometric *linkage* of one prolific reviewer across district passages is a **real, evidenced risk** (web: 2012 100k-blog study — better than chance, "improves with number of posts"; closed-world similarity 85–98%). **De-escalated because:** it is a defeater of the *headline phrasing* ("non-relinkable"), not of the system — the honest fix is to *re-state the requirement* ("non-relinkable across passages **by other users**; stylometric linkage by a determined adversary is an accepted, disclosed residual"), which A3 already concluded. SEVERE overstates a flaw the design can absorb by honest disclosure; the real error is the "resolved" label, not the architecture. |
| **KS-4** | Pseudonymous tier is a cheap Sybil flood: 15 free keypairs × 0.10 = 1.5 = "Well-validated"; violates Douceur | SEVERE | **SEVERE** | **Upheld.** Verified: APCG §3.2 keypairs are free, client-side, zero-cost, no identity check; §3.4's anti-Sybil token budget applies **only to the non-crypto vouching path, not to self-minted keypairs**; §4.5 rate-limits *flags (3/wk)* + detects *homogeneity*, **not validations**. Douceur 2002 (web-confirmed: "certification through a central authority is the only method that may eliminate Sybil") cuts *against* the design — the pseudonymous rung is headcount-scaling, not cost-scaling. 15 keypairs → depth 1.5 → "Well-validated" with patient, varied timing trips nothing. The design's claim that 1.5 is "reachable only with a reputation-bearing review or substantial multi-pseudonym consensus — **not anon flooding**" (DESIGN §3) is true for the *anon* tier (0.01) and **false for the pseudonymous tier (0.10)**. This is a genuine arithmetic hole, not a framing one. |
| **KS-5** | The unchallenged assumption: that a write path on policing data belongs in Phase 1 at all. Read-only-first is the PLAN, not the fallback | SEVERE | **SEVERE** (**highest-impact**) | **Upheld — this is the load-bearing call.** FRAMEWORK §0:23 ("central bet is unproven and safety layer is unbuilt"), §5:189 ("the entire APCG content-governance system is designed-only"), §5:196 ("first iterative change is disclosure, not a feature"), §8 item 3 ("first on-ramp = the honest-disclosure pass") — read together, the framework's expected Phase-1 state *for policing data* is read-only + individual-data-rights, **not** the pseudonymous write/validation/forum layer. DESIGN §8.1 calls read-only-only the "scope-amputation fallback"; the framing is **inverted**. The consensus blind spot (all six agents optimized within the BRIEF's three-pillar frame) is real. See §3 ruling: **DESIGN.md must be re-framed.** |
| **KS-6** | "Extend APCG §4.5" is hand-waving vs selection→annotate harassment; the only working defense is unfunded human labor, which Property-2 forbids | SEVERE | **SEVERE** | **Upheld.** Verified: G1 (100% visible <5s, no queue) + §4.5 (rate-limits flags not comments, detects homogeneity not single targeted abuse) + FRAMEWORK Property-2:152 ("a domain may not ship if its minimum socioemotional/safety floor requires unfunded human labor") + §4:178 (crisis response = best-effort, NOT guaranteed). Harassment response on a no-queue, immediately-visible annotation surface over policing data **is** a minimum-safety-floor function needing funded stewards; IDEP has no funding → Property-2 ship-block. This is a **second independent route to KS-5's conclusion**. The dispute-panel-brigading variant (KS-6 tail) compounds with KS-4's cheap pseudonyms. Kept at SEVERE (not FATAL) because it gates the *write* layer specifically, which KS-5 already removes from Phase 1. |
| **KS-7** | GeoPulse build-gate persona review = two vetoes, not 5-of-6 conditional-accepts | SEVERE | **MODERATE** | **Partially upheld, de-escalated.** The two re-scored personas (data-ethics steward; community member) **do** reject the *write path on policing data* on the honest answer ("operator yes, stylometry yes"), and A6 lens-6 was itself "the only near-block." But (i) the build-gate is **advisory** by owner decision (FRAMEWORK §8 item 2: "they don't change anything; I want their perspectives") — it is not a hard veto mechanism, so "the design fails its own gate" overstates the gate's force; (ii) both personas **accept the read-only surface**, which is precisely the KS-5 reframe. KS-7 is a *restatement* of KS-2/KS-3/KS-5/KS-6 through the persona lens, adding the genuine MODERATE addendum (the most access-constrained non-crypto users sit at the lowest 0.01 weight — a design-justice inversion). Net new severity is MODERATE; its force is already carried by KS-2/5/6. |
| **KS-8** | The "side-finding" `captured_by` schema bug breaks Pillar-C revision lineage at L3 — where it IS theirs | MODERATE | **MODERATE** | **Upheld.** Verified at code: `schema/vcite.schema.json:35` enum is `["author","model"]`; SPEC §4.1:100 + `vcite.ts:25` + `models.py` mandate `author\|tool\|model`. The publisher (T2) and drift→re-anchor cron (T4) are **tools**; `captured_by:"tool"` is honest provenance for a tool-minted re-anchored object and **fails schema validation today** while passing Python/React. So it lands inside *this engagement's* new paths — DESIGN must treat the schema patch as a **blocking dependency for T2/T4**, not merely "flag to maintainers." **Secondary (re-anchoring):** partly upheld → the boilerplate-phrase mis-relocation path is real (`verify.py:_fuzzy_search` returns single best @0.85, no duplicate-ambiguity guard); the very-short-selection path is **mitigated** (`verify.py:195` returns None for <3-word targets). Net: MODERATE, matching the student's own WEAK-to-MODERATE self-rating. |
| **KS-9** | depth↔confidence (D3) unresolved; "one tier vocabulary on screen" is a semantic collision not a resolution | MODERATE | **MODERATE** | **Upheld.** Verified: APCG §5.1 ContentScore (25% AI source-quality + 15% age-decay → Draft/Under-Review/Verified ≥70%) genuinely diverges from depth (Σ human weights, AI=0) in the high-confidence/zero-depth case. A2 maps tiers as *analogues* (A2:108-111) but specifies **no display rule** for `confidence=Verified, depth=0` or `confidence=Draft, depth=1.6`; A6 8b confirms "reconciliation is NOT done by any deliverable." Slight de-escalation of rhetoric: the design does keep them as *separate underlying numbers* (not a literal "silent merge" in storage), but the student is right that **a single on-screen vocabulary with no divergence rule is a merge at the only layer the user sees**. The fix is a concrete rule, not a re-architecture. |

**Tally:** 0 REFUTED · 2 FATAL→SEVERE (with named fixes) · 3 SEVERE upheld (KS-4, KS-5, KS-6) ·
2 SEVERE→MODERATE (KS-3, KS-7) · 2 MODERATE upheld (KS-8, KS-9). The single best kill-shot
(KS-2+KS-5 combined) is **upheld**.

---

## 3. Rulings on the three de-escalation / reframing calls

**KS-1 — does a Wizard-of-Oz / concierge validation window satisfy FRAMEWORK §6's pre-build kill-test?**
**YES → KS-1 drops to SEVERE and the design gains a concrete fix.** FRAMEWORK §6:226 requires "one honest,
non-terminal validation window on one real content item, with the invariant present… ≥1 unaffiliated
participant who acts safely." Nothing in that text requires a *deployed cryptographic write path*; §5:207
explicitly places the first visible step at "Tier 0 only: a static Draft/Under-Review/Verified label — no
microservice, no crypto," *before* the write layer. A **concierge window** — a single real first-party
passage published with the non-terminal invitation; reader responses arriving by an out-of-band channel
(email/form/in-person at a partner org); stewards transcribing validations/comments onto the passage **by
hand**; no T1/T2/T3 write path deployed — runs the *exact* test §6 specifies at the *exact* stage §5
specifies, at near-zero sunk cost, preserving the decision-maker's ability to accept a null. **Must-change:**
DESIGN §8.3 + §9 must relocate the kill-test to a pre-T1 concierge stage and state that a null result kills
the write layer (ships read-only). The student's residual concern — institutional/sunk-cost pressure to
declare a null a "recruitment problem" — is *reduced* by the WoZ fix (little is sunk) and managed by the
existing pre-registration requirement (FRAMEWORK §6:226), but should be named as the kill-test's own
watch-item.

**KS-2 — does a cryptographically-split, board-solely-keyed relink map let the attorney sign?**
**It does not let (a) be signed; it is the act of migrating (a)→(b).** A relink map that the operator cannot
read because the only decryption key is held *solely by the community board* (and never by the operator's
infrastructure) is, by construction, **no longer architecture (a)** — (a) is defined by the operator holding
the usable map (DESIGN §4 table). A board-solely-keyed split moves the issuance/relink bottleneck off the
operator, which is the defining property of (b) (DESIGN §4: "vs operator: Strong; issuance is the
bottleneck"). So the only legal theory under which an honest attorney could sign a pseudonymous write path on
policing data **is one that has already abandoned (a)**. The honest conclusion the design must adopt: **no
pseudonymous write path on policing data until (b)** (or (c) for genuinely one-off drive-by input). This
makes KS-2 SEVERE-not-FATAL *only* in the sense that a fix exists — but the fix is exactly the re-architecture
DESIGN §4 currently *defers* ("ship (a) for Phase 1, (b) as a documented migration seam"). The deferral is
the defect.

**KS-5 — must DESIGN.md be RE-FRAMED so read-only is the Phase-1 plan and the write layer the gated
extension? YES — this is the highest-impact change.** Upheld without reservation. The framework's own honest
name for the whole (FRAMEWORK §0:23, quoted) is "honest individual data-rights tooling that works today, plus
a grounded design for collective governance **whose central bet is unproven and whose safety layer is
unbuilt**." DESIGN.md §0 instead leads with "the fit is unusually tight and this is mostly assembly, not
invention" and buries the write layer's non-viability as residual R3 + fallback §8.1. The executive summary
**inverts the framework's own posture**. The reframe is not a downgrade of the work — the read-only shell
(Pillar A) + read-only tier labels (Pillar B) + individual-data-rights is genuinely strong, spec-safe, and
code-grounded (A6 Finding 1; the student concedes this in its Verdict). The reframe simply tells the truth
about which half ships near-term.

---

## 4. Component disposition — KEEP / REVISE / DROP-from-Phase-1

| Component | Disposition | Rationale |
|---|---|---|
| **Pillar A — annotation shell + overlay (read-only)** | **KEEP** | WCAG corrections verified (1.4.11); renderer reuse code-grounded; additive/hash-inert. Strongest part of the package. Survives all 9 kill-shots. |
| **Pillar B — tier labels, READ-ONLY display** | **KEEP** | The badge as epistemic content-status is sound; orthogonal axes verified against APCG §4.3. Survives as a *display* of editorial/AI-derived status. |
| **Pillar B — pseudonymous *validation write* (depth accrual)** | **DROP from Phase 1** | KS-4 (cheap Sybil flood to "Well-validated") + KS-2 (operator map unsignable) + KS-5/KS-6 (write path on policing data not Phase-1-viable). Re-introduce only post-kill-test + under (b). |
| **Pillar C — pseudonymous forum / comments / proposals** | **DROP from Phase 1** | KS-6 (harassment via no-queue selection→annotate = unfunded-labor safety floor → Property-2 ship-block) + KS-3 (free-text prose is the stylometric relinkage surface) + KS-2. The single highest-risk surface. |
| **Pillar C — accepted-revision lineage (mint-new-object)** | **KEEP mechanism, DEFER activation** | The hash-inert "new object per revision" design is spec-safe and correct; it simply has nothing to drive it until the write path exists. Keep the data model; don't deploy the write trigger in Phase 1. |
| **§3 assurance-weighted depth model** | **REVISE** | Fix KS-4: the pseudonymous-tier flood path. Either make pseudonym *minting* costly (rate-limited issuance / PoW / vouching) — which fights the "inclusive on-ramp" — or raise the "Well-validated" floor so it is unreachable by self-minted pseudonyms alone, or gate the top tier on ≥1 reputation-bearing review. State the chosen knob. |
| **§4 identity architecture "ship (a) for Phase 1"** | **REVISE → DROP (a) as the write-path default** | KS-2. For policing data, (a)'s operator-held map is unsignable. The write path (whenever it ships) requires (b) or (c). (a) may remain ONLY for non-write display-name scoping if no write path is deployed. |
| **§8.3 empty-room kill-test** | **REVISE** | KS-1. Relocate to a pre-T1 **concierge / Wizard-of-Oz** stage (no deployed write path); pre-register; null = kill the write layer. |
| **§8.1 operator launch-gate** | **REVISE** | KS-2. Drop "board-consent-gated relink map" as a sufficient mitigation (it is the exposure). Replace with "(b) no-operator-map architecture is the precondition for any write path." |
| **§9 build sequence T1–T5** | **REVISE** | Re-sequence so the concierge kill-test precedes T1; T3 (signed write path) is explicitly contingent on kill-test pass AND attorney sign-off under (b). |
| **`captured_by` schema patch** | **KEEP as BLOCKING dependency** | KS-8. Elevate from "flag to maintainers" to a blocking prerequisite for T2/T4 (tool-minted objects need `captured_by:"tool"`). |

---

## 5. Prioritized MUST-CHANGE list for the orchestrator's Phase-6 DESIGN.md revision

1. **RE-FRAME the executive summary (KS-5, highest-impact).** Lead §0 with the framework's own honest posture:
   Phase-1 deliverable = read-only annotation (Pillar A) + read-only tier labels (Pillar B) +
   individual-data-rights. The pseudonymous **write** layer (Pillar B validation + Pillar C forum/revisions)
   is an **unproven, gate-locked extension that is more likely than not (student est. ≈65–75%) not to ship on
   policing data in any near-term horizon** — state this in the summary, not buried as R3/§8.1. Replace
   "mostly assembly, not invention" framing for the write half; keep it only for the read-only half.

2. **DROP architecture (a) as the Phase-1 write-path default; require (b)/(c) for any write path (KS-2).**
   Rewrite §4 + §8.1: for policing data, no pseudonymous write path ships until the operator holds **no usable
   relink map** (architecture (b), or (c) for one-off input). Remove "board-consent-gated relink map" as a
   mitigation — name it as the GTFO-ICE exposure (23andMe, web-confirmed). The attorney sign-off (§8 item 4b)
   is unobtainable for (a) on this data class; say so.

3. **Relocate the empty-room kill-test to a pre-build concierge/WoZ stage (KS-1).** Rewrite §8.3 + §9: the
   kill-test runs with **no deployed write path** (steward-mediated, paper/out-of-band), at/before Tier 0,
   pre-registered, null = ship read-only and stop. Add the institutional-sunk-cost watch-item.

4. **Fix the pseudonymous-tier Sybil hole (KS-4).** Revise §3: 15 free keypairs reaching "Well-validated"
   violates Douceur. Either gate the top tier on ≥1 reputation-bearing review, make pseudonym issuance costly,
   or raise the threshold beyond self-minted reach. State which, and stop claiming 1.5 is unreachable by
   non-reputation input.

5. **Move harassment/abuse response inside the launch-gate as a funded-labor precondition (KS-6).** §8.2: the
   no-queue immediately-visible annotate surface over policing data needs funded human moderation to meet the
   minimum safety floor (Property-2). Until funded, the write/annotate surface does not ship — make this a
   gate condition, not a deferred "design task."

6. **Re-state the per-passage unlinkability requirement honestly (KS-3).** §4 + §6: change the "resolved"
   label to "resolved against *other users*; stylometric relinkage by a determined adversary (incl. the
   GTFO-ICE adversary) is an **accepted, disclosed residual** — APCG §3.1 'Weak,' and the reward gradient
   increases the prolific-contributor population most exposed to it." Surface it from A3's buried [LOW] to a
   named headline residual for the write layer.

7. **Elevate the `captured_by` schema patch to a BLOCKING dependency for T2/T4 (KS-8).** §10.7 + §9: the
   tool-minted publisher/re-anchor paths emit `captured_by:"tool"`, which fails schema validation today. Patch
   the schema (add `"tool"`) before T2/T4; do not ship those tools against the broken enum.

8. **Specify the depth↔confidence display rule (KS-9).** §2: give the exact user-facing label for
   `confidence=Verified, depth=0` (recommend: never show "Verified/Well-validated" on zero human depth — the
   depth axis governs the human-scrutiny label; the APCG confidence label, if shown, must be visually
   distinct and explicitly machine/AI-derived) and for `confidence=Draft, depth≥1.5`. One worked rule, not an
   analogy table.

9. **(Lower) Add the re-anchoring ambiguity guard (KS-8 secondary).** Note in §5 that `verify.find_passage`
   fuzzy@0.85 can mis-relocate a thread anchor onto a duplicate boilerplate phrase; require a
   duplicate-occurrence ambiguity check before the drift→re-anchor cron moves a community thread.

---

## 6. What I web-verified, and the result

| External claim | Bears on | Result |
|---|---|---|
| **23andMe Chapter 11 + state-AG suit over genetic-data auction** | KS-2 keystone | **CONFIRMED + on-point.** Filed Ch.11 2025-03-23; ~15M genetic profiles in bankruptcy court; **bipartisan coalition of 28 state AGs** filed a complaint/objection (2025-06-09) to block the auction; data **sold** to TTAM Research Institute for **$305M** over Regeneron. The 2023 credential-stuffing breach (6.9M records) also fits the framework's "by breach, sale, subpoena, or bankruptcy" chain. FRAMEWORK's "27+" AGs is accurate (28). The "'we'd never sell it' is not durable" precedent is real and directly supports KS-2: a governance promise (board consent) is the analogue of "we'd never sell it," and bankruptcy/subpoena bypasses it. |
| **Douceur 2002 Sybil** | KS-4 | **CONFIRMED.** "Without a logically centralized authority, Sybil attacks are always possible"; "certification through a central authority is the only method that may potentially eliminate Sybil attacks." Free, self-minted, non-certified keypairs (APCG §3.2) are exactly the no-central-authority case Douceur identifies → the pseudonymous-tier flood (KS-4) is grounded; the design's own Douceur citation cuts against it. |
| **Stylometric de-anonymization of prolific pseudonymous authors** | KS-3 | **CONFIRMED as a real, evidenced risk, with nuance.** 2012 large-scale study (Narayanan et al., 100k blog authors): better than chance, ~20% exact match in *open-world*, and **"identification improves with the number of posts"** — directly supporting the student's reward-gradient point. Closed-world / small-candidate similarity attribution reaches **85–98%**. The GeoPulse case (is this set of district passages one author? — a linkage/small-set problem) is closer to the higher-accuracy regime than to open-world 20%. Cross-passage re-identification of a frequent reviewer **is** a real risk; this is why KS-3's *substance* is upheld (severity de-escalated only because honest disclosure, which A3 already reached, absorbs it). |

---

**Overall keep/revise/kill verdict on the participatory WRITE layer:** **DROP from Phase 1** (kill as a
near-term deliverable on policing data; keep the spec-safe data model dormant). **Ship the read-only layer
now.** The package's engineering is sound; its framing is wrong about which half is real. The single
highest-impact must-change is **#1 — re-frame the executive summary so read-only-first is the plan and the
write layer is the gated, lower-probability extension.**

---
*Adjudicated by the teacher (orchestrator-delegated) in the ResearchOr teacher-student stress-test.
Student attack: `review/student-attack.md`. This summary: `review/teacher-student-summary.md`.*
