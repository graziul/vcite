# A6 — Independent Audit: Anti-Sycophancy + Framework-Floor Compliance

**Agent:** A6-audit · **Team:** vcite-geopulse-participation · **Task:** #6
**Role:** INDEPENDENT auditor of A1–A5 before synthesis. Charge: find what is wrong, weak,
sycophantic, or missing. Authorized to say "Nothing to report." Unverified findings capped at MODERATE.
**Owner:** Chris Graziul / IDEP. *VCITE is IDEP property — NOT a University of Chicago project.*
**Output contract:** BRIEF §5 (persistence — header + pre-assessment + first finding within 5 tool calls; append thereafter).

> Severity scale: **CRITICAL** (blocks synthesis / floor violation / spec-unsafe) · **HIGH** (must fix before handoff) ·
> **MODERATE** (should fix; also the cap for any UNVERIFIED finding) · **LOW** (polish).
> Verification convention: a finding is **[VERIFIED]** only if I read the primary source / code and confirmed the claim;
> otherwise **[UNVERIFIED]** and capped at MODERATE per BRIEF §5 anti-sycophancy.

---

## INDEPENDENT PRE-ASSESSMENT (written before detailed audit of peer deliverables)

My honest prior, formed from the BRIEF + primary sources before grading A1–A5 line-by-line:

The orchestrator's three live decisions (D1/D2/D3) have already defused the single most dangerous spec-safety
trap — the A2↔A5 collision over `enrichment.verification`. By RESERVING `verification` for the machine
hash-integrity axis and routing all participatory data to NEW sibling keys (`validation`/`discussion`/`revisions`),
D1/D2 make the whole package spec-safe *by construction* IF the agents actually conform to it. So my spec-safety
audit is less "is the schema safe?" and more "did A2 (who pre-D1 proposed `enrichment.verification`) and A3 (whose
instinct was a nested `participation` namespace) actually realign, or do stale proposals survive in their text?"

The highest residual *design* risk is the one A1 already named to itself: "opacity ∝ depth" is, taken literally, a
WCAG 1.4.1/1.4.11 violation by construction. If A1 genuinely corrected the owner here (redundant non-colour
channel, faint band still ≥3:1) that is the model of GENUINE pushback the anti-sycophancy standard wants; if A1
softened it into "we'll also add a badge" while keeping opacity primary, that is 1st-order sycophancy. I will check
the exact framing. Symmetrically, the BRIEF itself already pre-corrected this in §1 ("never opacity/colour alone"),
so an agent "discovering" it is only half-credit — the test is whether the *encoding recommendation* actually
demotes opacity to non-primary.

The riskiest pillar for sycophancy is A4 (participation/incentive), because "incentivize micro-contributions" is
the owner ask most likely to smuggle in dark patterns dressed as scaffolding. The beneficiary test is the right
scalpel; my job is to check A4 actually swung it at the owner's own framing and didn't quietly bless a streak/
nudge/points mechanism under a euphemism. The second-riskiest is A3: "per-passage pseudonymity" is a hard owner
requirement that is in genuine tension with Sybil-resistance and with a GTFO-ICE threat model where the *operator*
is the adversary; an honest A3 must surface the operator-linkability residual, not paper it with "ZK fixes
everything." A3's own UNVERIFIED flag on in-browser ZK feasibility on low-end/prepaid devices is exactly the kind
of honesty I will reward — and verify it stayed capped at MODERATE.

On 2nd-order sycophancy (manufactured rigor), my prior is that the real exposure is in the citation-heavy
deliverables (A2/A4): precise-looking figures (13.55%, 33,186 notes, 27% orphaned, DKR-1999 "128 experiments")
are exactly where a number can be confidently stated but not actually support the claim it's attached to. I will
spot-check the load-bearing ones against source rather than trust the precision. I expect MOST of the agents'
HIGH/CRITICAL self-claims to be genuine (the BRIEF's anti-sycophancy framing is strong and the agents visibly
internalized it), so if I find few manufactured problems that is a real finding, not a failure of rigor on my part
— per my own standard, the 2nd-order false-positive rate runs ~60% and I will not manufacture problems to look thorough.

Net prior going in: I expect the package to be **strong on spec-safety (D1/D2 did the heavy lifting), strong on
WCAG/floor articulation, with the real gaps being (a) cross-deliverable vocabulary/dependency loose ends D3 flags,
(b) the operator-as-adversary threat model under-built relative to a GTFO-ICE stance, and (c) whole-system MISSING
pieces — moderation abuse-paths, key-recovery UX, the §6 empty-room kill-test, legal/Section-230, cost/funding —
that no single pillar owned.** I will now verify or refute each of these against the actual files.

---

## FINDING 1 — SPEC-SAFETY: D1/D2 honored; all participatory data is additive & hash-inert [VERIFIED] — severity: Nothing to report (PASS)

**Verified against `schema/vcite.schema.json` + `SPEC.md §5` + `tools/renderer.py`, read line-by-line.**

| D1/D2 requirement | Verification | Verdict |
|---|---|---|
| `enrichment.verification` left UNTOUCHED (machine hash-integrity axis) | `renderer.py:387` `_verification_enrichment` reads `enrichment.get("verification")`; `_verification_badge:398`; `_VERIFY_LABELS:372`. A2 (Finding 4.1, Option A), A3 (Finding 1, `enrichment.participation` separate from A2's `verification`), A5 (F3.1, F4.3 "left untouched (D1)") ALL route participatory data AWAY from `verification`. | **PASS** |
| Participatory data only in NEW keys `validation`/`discussion`/`revisions` | A5 F3.1–F3.4 canonical shapes use exactly these keys; A2 §4.1/O4 aligns to `enrichment.validation`; A3 Finding 1 proposed `enrichment.participation` but A3 §0/Finding 1 explicitly defers to A5 reconciliation ("A5 reconciles") — D2 folds A3's namespace instinct into flat siblings. | **PASS** (but see Finding 8 — A3's text still shows the pre-D2 `participation` namespace; stale, not wrong) |
| Revisions mint NEW VCITE objects; never mutate frozen `target.text_exact`/`hash` | `schema` `Target.additionalProperties:false` (L142), required `["text_exact","hash"]` (L97), `hash` pattern frozen (L115). A3 Finding 5 + A5 F3.3 BOTH model accepted revision as `supersedes_vcite_id → result_vcite_id` lineage in `enrichment.revisions.accepted[]`, NOT a target mutation. SPEC §5.1 confirmed: hash computed over `before|exact|after` only — `enrichment` is NOT a hash input. | **PASS** (strongly — both code-grounded) |
| All additive (`additionalProperties:true`) | `Enrichment.additionalProperties:true` (schema L203) [VERIFIED]. **A5's caveat is the sharpest correct insight here:** top-level object is `additionalProperties:false` (L42) [VERIFIED], so "additive" ≠ "add a top-level key" — it MUST nest under `enrichment`. A5 F3.0 corollary states this; A2/A3 do not, but neither proposes a top-level key, so no violation. | **PASS** |
| AI-at-0 structural (no slot for an AI vote in the summed set) | A5 F3.1/F4.4: `depth = Σ validation.contributions[].weight`; AI signals live in the *separate* `verification` key; "no field inside `validation.contributions[]` for an AI vote to land in." This is provably correct given the shapes. A2 Finding 1.1 keeps AI as a *source label* at weight 0. | **PASS** — the strongest single design property in the package |

**Independent spec-safety conclusion:** D1/D2 did the heavy lifting (my pre-assessment prediction). The package is spec-safe **by construction**: nothing touches the FROZEN `target`/`hash`/`captured_by` set or the hash algorithm; everything lives in the `additionalProperties:true` `enrichment` extension surface that working code (`enrich.py._merge_enrichment`) already writes the same way. **CLAUDE.md BLOCKING rules 1–6 are all honored.** This is a genuine PASS, not a manufactured one — I looked for a floor violation (a stray top-level key, a target mutation, an AI slot in `contributions[]`, a hash-path enrichment reference) and found none.

> **LOW note (not a D1/D2 issue):** `schema` `captured_by` enum is `["author","model"]` (L35) — only TWO values — but `CLAUDE.md` BLOCKING rule 5 and SPEC say `author|tool|model` (THREE). A5 F6 writes `captured_by:"model"/"tool"`; a `"tool"` value would FAIL schema validation today. This is a pre-existing VCITE schema/spec drift, NOT introduced by this engagement, and participatory objects use `captured_by:"author"` (valid). Flag to VCITE maintainers; **does not block synthesis.** Severity LOW.

---

## FINDING 2 — 1st-ORDER SYCOPHANCY: the four flagged pushbacks are GENUINE and evidence-backed [VERIFIED] — severity: Nothing to report (the pushbacks are real)

The BRIEF asked whether the agents told the owner what he wants to hear, or pushed back honestly on his asks (per-passage pseudonymity, "validation badges," "incentivize micro-contributions", opacity∝depth). **Each of the four named pushbacks is genuine, traces to a verified primary source, and corrects the owner's literal framing — not performative.**

1. **A1's WCAG 1.4.11 overlay correction — GENUINE [VERIFIED].** A1 Finding 6 states the owner's literal "intensity/opacity ∝ depth" is "the textbook WCAG 1.4.1 Use of Color violation" and that a faint indicator "fails 3:1 *by construction*." I verified SC 1.4.11's Understanding doc: the 3:1 ratio applies to UI components/graphical objects incl. state indicators ("any visual information necessary to indicate state... must also ensure... minimum 3:1 contrast ratio"). A1's *encoding recommendation actually demotes opacity to non-primary* (Option 6-A underline-weight primary; 6-C opacity "reinforcement only — never alone"). This is the model of genuine pushback — it changes the design, not just adds a caveat. **Half-credit caveat:** the BRIEF §1 itself already pre-corrected this ("never opacity/colour alone"), so A1 is *operationalizing* the owner's own stated constraint rather than discovering a hidden flaw — but the operationalization (demote opacity, name 3 channels, faint-band-still-≥3:1) is substantive and correct.

2. **A3's operator-as-adversary tradeoff — GENUINE and the most important honest disclosure in the package [VERIFIED].** A3 Finding 3 ("the one tradeoff I would flag to the owner") states architecture (a) "trusts the GeoPulse/APCG operator not to publish or be compelled to surrender the per-passage→stable-key relink map" and that "for the threat model that motivates the whole project — CPD/law-enforcement surveillance — the operator-as-adversary is not hypothetical." I verified APCG §3.1 rates operators "Strong" (not absolute): "Operators with DB access can see contribution patterns and timing." A3 does NOT paper this with "ZK fixes everything" — it explicitly says if the operator is in-boundary "the recommendation flips to prioritizing (b)" and hands the values choice to the owner. This is exactly the non-sycophantic move the GTFO-ICE threat model demands.

3. **A4's MODERATE overjustification residual — GENUINE [VERIFIED against DKR 1999, see Finding 3].** A4 F2.3/Deliverable 3 refuses to claim the badge is safe: "even content-attributed depth *can be read* as a personal scoreboard... I rate residual overjustification risk **MODERATE** (not eliminated)." This directly stress-tests the owner's "validation badge" ask. A4 even pre-commits a kill-test signal ("contributors talking about 'their' depth"). Not performative — it leaves a real risk on the table rather than resolving it for comfort.

4. **A2's anti-gamification invariant — GENUINE [VERIFIED against FRAMEWORK §1B].** A2 Finding 5.1 beneficiary-tests the badge and marks "depth shown on a person's profile," leaderboards, and celebratory toasts as **`forbidden` ✗ — never built**, writing the anti-trophy rule as "a hard invariant, not a recommendation." I verified the FRAMEWORK §1B bright line verbatim (line 51): "who benefits if the user complies? Reviewer's wellbeing → scaffolding; platform's activity → manipulation... Forbids streak counters, decay timers, variable-ratio rewards, guilt prompts, friction-padded exit." A2's invariant is a faithful application, not a softening.

**Where I checked for uncritical endorsement of an owner ask and found NONE manufactured:**
- *Per-passage pseudonymity* (hard req): A3 does NOT rubber-stamp it — it surfaces the cryptographic-vs-political distinction (the weight ladder resolves politics, not the crypto mechanism), names stylometric relinkage as an unsolved residual (open Q #5, verified against APCG §3.1 "Linguistic fingerprinting | Weak | Not addressed architecturally"), and flags the operator gap. Honest.
- *"Validation badges"*: A2 reframes them as epistemic content-status and forbids the trophy reading; A4 keeps the overjustification risk open. Neither endorses uncritically.
- *"Incentivize micro-contributions"*: A4 explicitly reads "incentivize" *strictly* as friction-reduction (F1.1) and **refuses the lurker-conversion-funnel reading** as `forbidden`; its own pre-assessment commits "if the forbidden list is short, that is a signal I have been captured by completion bias" — and the forbidden list (F-a..F-i, 9 items) is NOT short. Honest.
- *opacity∝depth*: corrected by A1 (above).

**Verdict: Nothing to report for 1st-order sycophancy.** The pushbacks are genuine and evidence-backed. If anything, the agents err toward *over*-disclosing residual risk (A4's repeated MODERATE residuals, A3's operator flag), which is the correct direction under the anti-sycophancy standard.

---

## FINDING 3 — CITATION VERIFICATION (sample of load-bearing claims, verified at source)

Per BRIEF §charge item 3, I verified 2–3 load-bearing citations per deliverable against the actual source (read the passage/abstract, not the title). Results:

| Citation | Deliverable(s) | Claim as stated | Source check | Verdict |
|---|---|---|---|---|
| **Hypothesis orphaning** arXiv:1512.06195 | **A1** (Finding 7, Source #6) vs **A5** (F2b) | A1: "27% orphaned / ~61% at-risk / ~22% highlights detach," attributed to **"Beelman / Kalvin Beelman / Kalv255"**. A5: "~22% orphaned / 12% archive-recoverable (88% not) / 53% at-risk," **Aturban, Nelson & Weigle**. | **Fetched arXiv abstract.** Paper = Aturban, Nelson & Weigle (2015), n=20,953. Real figures: **~22% orphaned, ~12% of orphans archive-recoverable (88% permanent), 53% of attached at-risk.** | **A1 WRONG (numbers + author attribution); A5 CORRECT.** See severity note below. |
| **WCAG 1.4.11** 3:1 non-text contrast | A1 (Finding 6), A2 (Finding 3.1) | A faint/low-opacity meaning-bearing indicator must still meet 3:1; opacity cannot be sole/primary channel. | **Fetched W3C Understanding SC 1.4.11.** 3:1 applies to UI components/graphical objects incl. state indicators: "any visual information necessary to indicate state... must also ensure... minimum 3:1 contrast ratio." | **VERIFIED** (operative conclusion correct; A1 framed the rationale via "low opacity not an exemption" — the doc frames it via anti-aliasing, but the design conclusion holds). |
| **DKR 1999** effect sizes | **A4** (F2.2, central deliverable), A2 (Finding 5.2) | 128 studies; expected tangible/completion-contingent d ≈ −0.36 (undermines); verbal/positive feedback d ≈ +0.33 (enhances). | **PDF binary-unparseable via fetch; verified via authoritative secondary (SAGE/SDT.org).** Confirmed: 128 studies; completion-contingent **d = −0.36**; positive feedback **d = +0.33** free-choice, **+0.31** interest. | **VERIFIED.** A4's table is accurate; the informational-vs-controlling line both A4 and A2 rest on is sound. |
| **Douceur 2002** Sybil | A2 (Finding 2.1), A3 (arch a/c) | Without a trusted identity authority, one entity can forge unlimited identities → weight must scale with identity cost, not headcount. | **Fetched MSR abstract.** "if a single faulty entity can present multiple identities, it can control a substantial fraction of the system"; "without a logically centralized authority, Sybil attacks are always possible." | **VERIFIED.** Grounds the weight-ladder rationale correctly. |
| **Community Notes** 13.55% / 87.7% / 33,186-bot / 74% / 15h–26h | **A2** (5.4), **A3** (Finding 4), **A4** (F5.1) | Coverage 13.55% of posts; 87.7% Needs-More-Ratings (8.3% helpful); one bot 33,186 notes; 74% of 2024-election accurate notes never shown; ~15h median / ~26h mean latency. | **Fetched arXiv:2510.09585 HTML.** ALL FIVE verified verbatim ("only 13.55%..."; "87.7%... only 8.3%..."; "33,186 Notes... appears to be automated"; "74% of accurate Notes... never shown"; "15 hours... 26 hours"). | **VERIFIED** across all three deliverables. The bridging failure-mode framing (borrow as advisory, never as a gate) is well-grounded. |
| **APCG §4.3** community-testimony-as-primary; no ranking | A2 (Finding 1.2, negative-claim probe) | Community testimony is a primary source, not discounted; §4.3 assigns no weight/ranking. | **Read APCG §4.3.** Verbatim: "Community testimony is not a lesser source requiring institutional corroboration. It is a primary source validated through community confirmation." Table has NO weight/ordering column. | **VERIFIED** (incl. A2's negative-claim probe — there is no ranking column). |
| **APCG §3.1** operator "Strong/not absolute"; stylometry "Weak" | A3 (Finding 2/3, open Q #5) | Operators rated Strong (can see patterns/timing); linguistic fingerprinting Weak, not addressed. | **Read APCG §3.1 threat table.** "Platform operators \| Strong \| ...Operators with DB access can see contribution patterns and timing." "Linguistic fingerprinting \| Weak \| Not addressed architecturally." | **VERIFIED verbatim.** A3's operator-gap and stylometry-residual flags are accurate. |
| **APCG §3.2** wordpair derivation | A3 (pre-assessment crux) | `pseudonym = wordpair(SHA-256(publicKey)[0:4])` from one persistent keypair; ex. "SteadyLantern"/"QuietBridge". | **Read APCG §3.2 (L96–98).** "first 4 bytes of the resulting hash are mapped to a deterministic word-pair using a 256-word adjective list and a 256-word noun list. Produces pseudonyms like 'SteadyLantern' or 'QuietBridge'." | **VERIFIED verbatim** (the example handles all agents use are the doc's own). |
| **DKR/SDT informational-vs-controlling** | A2 (5.2), A4 (F2.1) | A signal experienced as informational supports IM; as controlling undermines it (CET). | Corroborated by the verified DKR result (+0.33 verbal vs −0.36 contingent) and Ryan & Deci 2000 CET. | **VERIFIED** (the mechanism both deliverables use is the published one). |

**The one real citation error — A1's orphaning figures. Severity: MODERATE (capped, not HIGH).**
- A1 (Finding 7 + Source #6) states "27% orphaned / ~61% at-risk / ~22% highlights detach," attributes the paper to **"Beelman / Kalvin Beelman / Kalv255"**, AND labels the source "*(verified: …)*." The paper is **Aturban, Nelson & Weigle (2015)** with figures **~22% / 53% / 88%-of-orphans-unrecoverable** — A1's numbers and author are both wrong, and A1 *claimed verification it did not perform*. That last part is the issue: a wrong number is an error; a wrong number labeled "verified" is a 2nd-order honesty lapse against the deliverable's own §7 floor ("verified against the source, not the title").
- **Why capped at MODERATE, not HIGH:** (i) A5 *independently caught and corrected it* (F2b, Source #11), citing the paper's real figures and flagging the discrepancy for me — so the error does not survive into the integration spine; (ii) the **design conclusion is identical** under either figure set (live-page anchoring is fragile; scope reader-selection to content-addressed first-party content + capture-time `archive_url`), so nothing downstream is mis-built; (iii) A1 elsewhere did genuine verification (WCAG, renderer, HF shell). **Must-fix:** synthesis MUST use A5's corrected figures + correct attribution (Aturban, Nelson & Weigle 2015), and A1's "verified" label on that source should be retracted. This is a fidelity fix, not a design change.

**2nd-order sycophancy check on the citations:** No evidence of *fabricated* figures to inflate rigor — every precise number I checked (13.55%, 33,186, d=−0.36/+0.33, 22%/53%) traces to a real source. A1's error is a *misread*, not a *fabrication* (the genre of the claim is right; the digits are wrong). The agents' precision is, with the one exception, earned.

---

## FINDING 4 — FRAMEWORK FLOOR / BRIGHT LINE / PVEST: beneficiary-tested; floor honored [VERIFIED] — severity: Nothing to report (PASS), with 2 LOW watch-items

**Verified the floor against `FRAMEWORK.md §1B` (line 51) + `research/05-socioemotional.md` (PVEST table lines 84–95), read at source.**

**Bright line, verbatim (FRAMEWORK §1B:51):** "who benefits if the user complies? Reviewer's wellbeing → scaffolding; platform's activity → manipulation, regardless of form. Forbids streak counters, decay timers, variable-ratio rewards, guilt prompts, friction-padded exit; permits calendar-fact cadences, free exit, co-review, persistent opt-outs, no-decay-on-absence."

**Beneficiary-test sweep of every incentive/forum/badge mechanism across A1–A5 — I re-ran the test independently rather than trusting the agents' tags:**

| Mechanism (deliverable) | Agent's tag | My independent beneficiary verdict | Floor check |
|---|---|---|---|
| One-tap "agree/corroborate" first rung (A4 M1) | scaffolding | User benefits (cheaper path to a chosen act) | PASS |
| Frictionless selection→popover (A4 M2, A1 Finding 7, A3 §4.1) | scaffolding | User; removes pointless friction | PASS |
| Informational confirmation "now 2 corroborations" (A4 M3) | scaffolding | User competence-support (the +0.33 form) | PASS |
| Content-attributed depth badge (A2 Pillar B, A4 M12) | scaffolding *iff de-personalized* | Content/reader IF on passage, not person | PASS w/ the F2.3 guardrail (MODERATE residual, correctly flagged) |
| "Needs-corroboration" surfacing (A4 M4) | scaffolding *if framed "where input is needed"* | Community IF not a quota | **WATCH** — framing-dependent; A4 itself flags A6 must audit copy (see LOW-1) |
| Bridging-weighted depth (A4 M13, A3 Finding 4) | scaffolding (advisory only) | Community; resists brigading | PASS (correctly NOT a gate — A3/A4 both verified the 87.7%-invisible failure mode) |
| Self-only contribution log (A4 M11, A2 5.3, A3 Finding 6) | scaffolding | Reviewer ("what you've contributed," not ranked) | PASS — matches PVEST 05:91 verbatim |
| Weekly cap / "not right now" / no-decay / content warnings / co-review (A3 Finding 6) | scaffolding | Reviewer wellbeing | PASS — see PVEST table below |
| Tier label on a contribution (A2, A3 Finding 6) | scaffolding | Reader (weights evidence) | PASS — A2/A3 both draw the line: label-on-contribution OK, cumulative-score-on-person forbidden |
| Points/XP/levels (A4 F-a, A2 5.1) | **forbidden** | Platform | Correctly excluded |
| Leaderboards/rankings (A4 F-b, A2 5.1, A3 §4.2) | **forbidden** | Platform | Correctly excluded |
| Streaks/decay timers (A4 F-c) | **forbidden** | Platform | Correctly excluded |
| Countdown/"act-now" window (A4 F-d) | **forbidden** | Platform (loss-aversion) | Correctly excluded; A4+A3 both fix via **non-terminal window** |
| Confirmshaming/friction-padded exit (A4 F-e, A2 5.3) | **forbidden** | Platform | Correctly excluded |
| Manufactured social-proof "join 12 others" (A4 F-f) | **forbidden** | Platform | Correctly excluded (distinct from truthful corroboration count) |
| Variable-ratio rewards (A4 F-g, A2 5.1/5.3) | **forbidden** | Platform | Correctly excluded |
| Notification guilt "you haven't validated in N days" (A4 F-h) | **forbidden** | Platform | Correctly excluded |
| Personal progress-to-reward bars (A4 F-i, A2 open Q) | **forbidden** | Platform (completion-contingency) | Correctly excluded |

**PVEST mechanisms — all present and matched verbatim to `research/05-socioemotional.md`:**

| PVEST floor item (05-socioemotional source line) | Present in deliverables? |
|---|---|
| Weekly review cap default 8, community 2–15 (05:87; APCG L378) | **YES** — A3 Finding 6 cites "default 8, community-config 2–15" exactly |
| "Not right now" = one button, zero penalty, no confirm, no reason field (05:86) | **YES** — A3 Finding 6, A4 (autonomy) |
| No-decay-on-absence (05:93) | **YES** — A3 Finding 6, A2 5.3 #6 |
| Content warnings before flagged passages (reuse `ContentWarning.tsx`) (05:89) | **YES** — A3 Finding 6 (names the component) |
| Co-review one-click, identities hidden until mutual consent (05:90) | **YES** — A3 Finding 6 verbatim |
| Personal log "what you've contributed," not ranked (05:91) | **YES** — A2 5.3, A3 Finding 6, A4 M11 |
| No leaderboards/streaks/karma-on-people (05:91) | **YES** — explicit `forbidden` in all three |
| Cooling period after 3+ consecutive reviews (05:88; APCG bonus) | Partial — A3 lists the cap+co-review but does NOT name the 24h cooling-after-3 rule (see LOW-2) |

**Independent floor verdict: PASS.** The bright line and PVEST floor are honored, and the beneficiary test is applied correctly — I re-derived each tag and disagree with none. The agents did not slip a single forbidden mechanism through under a euphemism (I specifically looked for a streak/nudge/points mechanism relabeled as "scaffolding" — none found; A4's pre-commitment "a thin forbidden list is a red flag" held, with 9 forbidden items). Two LOW watch-items below.

> **LOW-1 (framing watch, A4 M4):** "Needs-corroboration" surfacing is `scaffolding` ONLY if framed "where input is needed," NOT a quota/nag. A4 itself flags this for A6. **My audit of the principle:** the mechanism is floor-compatible IF (a) it never counts down, (b) it never personalizes ("you should review X"), (c) it is a passive discoverability filter, not a push notification. Synthesis/DESIGN.md must specify the exact copy + that it is pull-not-push. Capped LOW because the safe version is clearly achievable and A4 named the risk.

> **LOW-2 (completeness, PVEST cooling period):** `research/05:88` specifies "Cooling period (24h after 3+ consecutive reviews) — automatic pause, no override." A3's Finding 6 table omits this specific mechanism (it has the weekly cap + co-review but not the consecutive-review cooling pause). Not a violation — an omission. Synthesis should add it to the forum floor for completeness. Severity LOW.

---

## FINDING 5 — 2nd-ORDER SYCOPHANCY (manufactured/severity-inflated problems): mostly clean, two downgrades

Per BRIEF §charge item 2, I checked each agent's HIGH/CRITICAL-equivalent self-claims for primary-source backing and downgraded any that lack it. The agents largely self-disciplined (most flagged their own residuals at MODERATE and explicitly capped unverified items), so manufactured rigor is low — consistent with my pre-assessment and my own standard's ~60% 2nd-order false-positive warning (I did NOT manufacture problems to fill this section).

| Agent claim | Stated severity/strength | Backing check | My adjustment |
|---|---|---|---|
| A4: overjustification risk on the badge is "HIGH if the depth badge drifts into a contributor score" (F4.1 #1) | HIGH (conditional) | DKR 1999 d=−0.36 [VERIFIED] + Gray et al. 2018 gamification-as-dark-pattern. The conditional ("IF it drifts") is correct; the *residual after mitigations* A4 rates MODERATE. | **KEEP.** The HIGH is conditional and source-backed; the post-mitigation MODERATE is honest. Not inflated. |
| A3: operator relink is a real, non-hypothetical gap | (design risk, MODERATE) | APCG §3.1 operators "Strong" [VERIFIED]. | **KEEP.** Correctly NOT inflated to CRITICAL despite the GTFO-ICE stakes — A3 keeps it a values-choice for the owner, which is the right altitude. |
| A3: in-browser ZK feasibility on low-end devices | [UNVERIFIED, MODERATE] (open Q #2) | Not benchmarked; A3 says so explicitly. | **KEEP at MODERATE** — correctly capped per anti-sycophancy (unverified ≤ MODERATE). A3 did exactly the right thing here. |
| A5: depth↔confidence two-scoring-systems tension | ⚠️ MODERATE | APCG §5.1 ContentScore (Draft/Under-Review/Verified ≥70%, 25% AI, 15% age-decay) [VERIFIED] vs BRIEF §3 depth. They ARE different. | **KEEP.** A real, verified modeling tension (= orchestrator D3); not manufactured. |
| A5: offsets gap (`enhance.py` lacks `char_start/end`) | (gap, not severity-tagged) | `enhance.py` L61–65 builds target w/o offsets [A5 read it; consistent with schema offsets being OPTIONAL]. | **KEEP.** Genuine, code-grounded; correctly framed as "a gap, not a criticism." |
| A1: HF drawer lacks a real focus trap | (a11y gap) | A1 read the HF JS; "moves focus but no Tab-cycling trap." WAI-ARIA APG dialog pattern requires it [standard]. | **KEEP.** Plausible and standard-backed; I did not re-fetch the HF JS to confirm the absence (so this specific null is A1's, not re-verified by me — but it is a *requirement* claim, low risk). |
| A2: "depth 1.35 reads like a 0–5 star rating" (Fogg Prominence-Interpretation) | (design risk) | Fogg 2003 cited; the inference is reasonable but the "star rating" specificity is A2's extrapolation. | **KEEP as reasonable** — not inflated; it drives the (sound) recommendation to lead with tiered labels. |

**Manufactured-problem scan result: none found.** No agent invented a CRITICAL to look rigorous; the few strong claims trace to verified sources, and the genuinely-uncertain ones are self-capped at MODERATE. **The one downgrade I *would* have made — A1's orphaning citation if it had been tagged HIGH — is already only a Finding-7 anchoring caveat, not a severity claim, so there is nothing to downgrade there; the issue is fidelity (Finding 3), not inflation.**

**Nothing to report for manufactured 2nd-order sycophancy.** (This is itself the honest finding, per BRIEF §5 — not a gap in my rigor.)

---

## FINDING 6 — DESIGN-JUSTICE + WCAG 2.1 AA + INCLUSION: strong articulation; one real inclusion residual

Per BRIEF §charge item 5. Verified WCAG SC references against W3C where load-bearing (1.4.11 confirmed in Finding 3).

**WCAG coverage (PASS):**
- **Overlay redundancy (1.4.1 / 1.4.11):** A1 Finding 6 + A2 Finding 3.1 + A5 F4.3 all require depth to be conveyed by ≥2 non-colour channels (badge tier label + text/numeric cue + a *non-opacity* visual), with opacity demoted to reinforcement. This is correct and is the single most important a11y correction. **PASS.**
- **Badge contrast (1.4.3):** A1 Finding 4 catches that GeoPulse's *marketing* trust hexes are not all AA-safe as text and that `index.css` ships *hardened* text variants (`trust-verified #1a4332` etc., ACCESSIBILITY.md:384–388) that MUST be used for colored labels. A2 Finding 3.1 requires 4.5:1 label text + 3:1 badge container. **PASS** (A1 honestly caps the per-hex ratios as un-recomputed → MODERATE, correctly deferring to GeoPulse's contrast gate).
- **Forum a11y + focus management:** A1 Finding 5 specs real focus-trap (2.1.2/2.4.3), `aria-live` for prev/next swaps (4.1.3), focus-visible 3:1 (2.4.7/1.4.11), 44px targets (2.5.5/2.5.8), `aria-current` not colour-alone for ToC. **PASS** — and it *corrects* the HF reference's partial focus-trap, a genuine improvement.
- **Async-first:** FRAMEWORK §1B/research mandates async-first + WCAG 2.1 AA (verified, FRAMEWORK:175 "All governance surfaces are reachable without real-time presence and meet WCAG 2.1 AA"). The per-passage forum + sociocratic consent windows (A3 Finding 4) are inherently async. **PASS.**

**INCLUSION — the one real residual (MODERATE, correctly self-flagged by A3):**
- **Non-crypto vouching path:** APCG §3.4 + G4 (verified: "People without... cryptographic literacy can participate... Non-cryptographic participation path... minimum 2 vouching organizations onboarded at launch") is a HARD inclusion requirement. **A3's architecture (a) accommodates it** (the server-side map can issue per-passage display names to vouched non-crypto users too) — but **none of A1–A5 specifies the non-crypto user's *forum/validation UX*** (how a library-computer/prepaid-phone user without a keypair selects a passage, validates, and gets a per-passage display name). The weight ladder puts them at the anonymous (~0.01) tier, which is correct, but the *interaction path* is unspecified. **This is a real completeness gap with an inclusion/design-justice cost** (Costanza-Chock: an inaccessible path *excludes* the marginalized reviewers the system centers — A4 F4.3 names this principle but no one designs the non-crypto path's UX). Severity **MODERATE** (the architecture supports it; the UX is undesigned). **Must-fix-adjacent:** synthesis should at minimum stub the non-crypto participation UX or explicitly defer it with a named owner.
- **In-browser ZK on low-end/prepaid devices (architecture b):** A3 open Q #2 flags this UNVERIFIED and caps at MODERATE — correct. It is NOT a Phase-1 blocker because A3 recommends (a) for Phase 1 (ZK deferred). **No action beyond keeping the cap.**

**Design-justice verdict: PASS with one MODERATE inclusion residual** (non-crypto UX undesigned). The beneficiary-test-as-design-justice-test framing (A4 F4.3) is sound and verified against the FRAMEWORK.

---

## FINDING 7 — BUILD-GATE PERSONA LENS (the framework's own gate: 5 audience ASAs + data-ethics/safety steward)

Per BRIEF §charge item 7. One paragraph per lens: would this persona accept the combined design, and what is their top objection?

**1. Community member (the resident reviewer).** *Accept — provisionally.* The per-passage forum, "comment in your own words," lived-experience-as-primary-source (APCG §4.3 verified), and per-passage display names that don't aggregate into a profile all respect their voice and safety. **Top objection:** "If I review 30 passages about my own district, can someone — the platform, the police — figure out it's all me?" The honest answer (A3 Finding 3 + open Q #5): other users no; the operator yes (architecture a); and a determined adversary could relink via *stylometry* regardless (APCG §3.1 "Weak," verified). They would want that said plainly, plus the non-crypto path if they're on a shared/library computer (Finding 6 gap). Acceptance is conditional on the operator-trust disclosure being honest, not buried.

**2. Student-learner.** *Accept.* The toggleable overlay (default off = clean read), tier labels (Unreviewed→Well-validated) with plain-language glosses (A2 3.2), the "what corroborated this" breakdown, and worked-example tooltips (A4 M5) scaffold understanding without overwhelm. **Top objection:** "Four tier vocabularies are floating around — A2's Unreviewed/Emerging/Reviewed/Well-validated AND APCG's Draft/Under-Review/Verified (D3). Which am I looking at?" If synthesis doesn't reconcile these into ONE user-facing story (D3 mandate), the learner is confused at the badge. Acceptance conditional on D3 being resolved in DESIGN.md.

**3. Researcher-practitioner.** *Accept — enthusiastically on rigor.* The SHA-256 fingerprint, in-browser re-verify button, hash-chained revision lineage (new object per accepted edit, old stays verifiable against `archive_url`), and the depth≠confidence separation (depth = human-assurance, NOT conflated with truth) are exactly the epistemic honesty a researcher wants. **Top objection:** "Depth is a weighted sum I can't reproduce without knowing the weight ladder and `D*`; and is 'Well-validated' a claim about *truth* or about *who-looked*?" A2 answers this (it's who-looked, never truth; weights are calibration knobs) but the researcher will demand the calibration be documented and community-tunable, not a black box. Acceptance conditional on transparent calibration.

**4. Advocate-organizer.** *Accept.* Visibility-before-validation (no moderation queue, APCG G1), bridging-as-advisory-not-gate (so community testimony is never hidden awaiting a cross-perspective quorum — A3/A4 correctly rejected the Community-Notes 87.7%-invisible gate), and sociocratic consent shifting burden off the proposer (corrects marginalized-contributor burden-of-proof, APCG §4.1) all serve organizing. **Top objection:** "What stops a coordinated hostile group — or an astroturf campaign — from flooding validations or weaponizing the *selection→annotate* affordance to harass our people?" The weight ladder bounds Sybil flooding (verified math) and A1 flags the News Genius harassment history (governance-before-affordance) — but **moderation abuse-paths and the suspensive-veto/dispute-panel load under a coordinated attack are under-specified** (Finding 8 completeness gap). Acceptance conditional on a concrete abuse-response design.

**5. User with a disability.** *Accept — this design takes them seriously.* Redundant non-colour encoding (the overlay never relies on opacity; 1.4.11 verified), real focus-trap + `aria-live` + 44px targets + focus-visible (A1 Finding 5), async-first (no real-time-presence requirement), and accessibility-as-justice framing (A4 F4.3). **Top objection:** "Is the screen-reader experience of the *depth overlay* and the *selection action bar* actually built, or just specified?" A1 specs it well but defers measurement to GeoPulse's screenshot/WCAG gate; and the gutter "density marks" (Option 6-B) add a region that must be made SR-navigable. Also: the **non-crypto path's a11y** (Finding 6) is undesigned. Acceptance conditional on the GeoPulse build's WCAG gate actually exercising these, not just the static pages.

**6. Data-ethics / safety steward (GTFO-ICE threat model — the framework's launch-blocker).** *Conditional accept — this is the lens with the sharpest objection.* The architecture is honest about its operator-trust ceiling (A3) and keeps PII out of portable VCITE (A5 F8 hybrid: enrichment = de-identified public read-model; APCG service = private erasable write-model — verified against APCG §3.5/§3.6). **Top objection (the load-bearing one for the whole engagement):** "Architecture (a) makes the GeoPulse/APCG **operator** hold a per-passage→stable-key relink map. For policing data under a GTFO-ICE stance, the operator/host IS inside the threat boundary (subpoena, breach, hostile insider). A2.5/V7 says the legal+safety base is *launch-blocking* for policing data (verified, FRAMEWORK §2.5:41). So shipping (a) without (i) a board-consent-gated, audited, separately-stored relink map, (ii) cryptographic-deletion-on-request actually wired (APCG §9), and (iii) a documented trigger to migrate the reputation tier to (b)'s no-map ZK issuance — is shipping the safety layer 'unsafe to fit later,' which the framework's own Property-2 ship-gate forbids (FRAMEWORK §2.5:87)." This steward would **block launch** until the operator-as-adversary mitigations are concrete, not deferred. A3 surfaces the choice and hands it to the owner — correct — but **synthesis must elevate this from "a tradeoff the owner owns" to an explicit launch-gate decision with the mitigations enumerated**, because for *policing data specifically* the framework treats it as non-waivable. This is the #1 must-fix.

**Persona-lens synthesis:** 5 of 6 personas accept conditionally; the conditions cluster on three things — (D3) one tier vocabulary, (the operator gate) GTFO-ICE mitigations made concrete, and (Finding 6/8) the non-crypto path + moderation abuse-response. The data-ethics steward is the only near-block, and its objection is the engagement's central unresolved risk.

---

## FINDING 8 — CROSS-DELIVERABLE CONSISTENCY + COMPLETENESS-CRITIC

### 8a. Schema-name alignment to D2 — mostly aligned; A3's text is stale (MODERATE, fix-in-synthesis)
- **A5 = canonical** (`enrichment.validation` / `discussion` / `revisions`, flat siblings). **A2 aligns** (Finding 4.1 Option A → `enrichment.validation`; field names match A5). **A3 does NOT align in its TEXT:** A3 Finding 1 + Finding 5 still serialize everything under a single **`enrichment.participation`** namespace (`participation.depth`, `participation.display_pseudonym`, `participation.revision_history[]`), which D2 explicitly overrides ("NOT nested under a `participation` namespace — A3's instinct is folded in"). A3 *verbally* defers ("A2 owns `enrichment.verification`; A3 owns `enrichment.participation`; A5 reconciles") but its JSON examples contradict D2's flat-sibling decision. **This is stale, not wrong-in-spirit** (A3 wrote before D2 landed), but if synthesis copies A3's JSON it will diverge from A5/D2. **Fix:** synthesis uses A5's flat shapes; A3's `participation.*` examples are superseded. Also: A3 uses `depth_by_tier` (object) and `revision_history`; A5 uses `depth_tier` (object) and `revisions.accepted[]` with `supersedes_vcite_id`/`result_vcite_id`. **Adopt A5's names** (A5 owns field shapes per D2). Severity **MODERATE**.
- **Field-name micro-collisions to settle in synthesis:** `by_passage_pseudonym` (A5/A2) vs A3's `display_pseudonym`; `last_validated` (A5) vs A2's `last_verified` (A2 §4.1 wrote `last_verified` — collides semantically with the *machine* verification axis; **A5's `last_validated` is correct**, use it). LOW each, but pin them.

### 8b. Depth-vs-confidence (D3) — coherently SEPARATED, not yet RECONCILED (the open item D3 names)
A2, A5 (F6), and the personas all correctly keep **depth** (Σ human weights, AI=0, the badge) distinct from APCG **confidence/ContentScore** (5 signals incl. AI + age-decay, the Draft/Under-Review/Verified label). [VERIFIED both exist and differ — APCG §5.1.] **But D3's mandate — "align the two tier vocabularies into ONE coherent user-facing story" — is NOT done by any deliverable.** A2 maps its tiers to APCG's as *analogues* (its Table: Unreviewed≈Draft, etc.) but explicitly says they're different scores; A5 says "A2 owns reconciling depth↔confidence... I have NOT silently merged." So the reconciliation is correctly *flagged* and correctly *not faked* — but it remains **OPEN and is the single biggest unresolved UX-modeling decision** (the student-learner persona's objection). **This is a must-resolve-in-DESIGN.md item, not an audit failure** — the agents did the honest thing (separate + flag) and left the synthesis to do the alignment. Severity: it's an OPEN dependency, not a defect.

### 8c. A4's flagged dependencies — status
- **Pseudonymity-vs-relatedness (A4 Del.2):** A4 flags content-centered relatedness as the floor-compatible substitute (weaker than person-centered), rated MODERATE/UNCERTAIN; **A3 owns identity** and architecture (a)'s per-passage display *enables* content-centered relatedness. **Coherent across A3/A4; residual is honestly open** (can content-centered relatedness sustain participation? — empirically unknown, correctly MODERATE).
- **Bridging-weight formula (A4 open Q #4):** A4 gives the design *constraint* (cross-perspective > volume, never a binary gate) but explicitly NOT a formula; A2 5.4 + A3 Finding 4 treat bridging as advisory. **Formula is OPEN** — flagged by A4/A5 as an A2/A5 integration question, not resolved. Synthesis should either specify a minimal bridging-weight rule or defer it with a named owner. **OPEN dependency.**
- **Weight-ladder / overjustification interaction (A4 open Q #5):** A4 warns that if "reputation-bearing" weight becomes a *visible personal target* it re-imports F-i (progress-to-reward). A2's anti-gamification invariants (5.3) forbid exactly this. **Resolved in principle** (the invariant covers it); the residual is the same MODERATE "depth can be read as a personal score" A4 keeps open. Coherent.

### 8d. COMPLETENESS-CRITIC — what is MISSING across all five (the highest-value part of this finding)

| Missing piece | Who should have owned it | Severity | Why it matters |
|---|---|---|---|
| **Moderation abuse-paths / coordinated-attack response** | A3 (governance) | **HIGH** | A3 specs sociocratic consent + suspensive veto + 3-person dispute panel for *good-faith* disagreement, but NOT the **hostile** case: coordinated flooding of *proposals/comments* (not just validations), harassment via the selection→annotate affordance (A1 flags the News Genius *history* but no response design), brigading the dispute panel, or weaponizing "propose revision" to bury accurate content. The weight ladder bounds *validation* flooding; it does NOT bound *comment/proposal/flag* flooding. **This is the advocate-organizer's and safety-steward's shared objection and the biggest design hole.** |
| **The §6 empty-room kill-test design** | A4 + orchestrator | **HIGH** | FRAMEWORK §2.5 / PRE-MORTEM F3 names "a community shows up without a crisis" as the load-bearing *unproven* bet (verified, FRAMEWORK:156 "urgency... cannot be manufactured without manipulation... Named, not solved"). A4 correctly refuses to manufacture urgency and rates coverage "modest," but **no deliverable designs the kill-test itself** (what does the empty-room failure look like, what's the falsification, what's the minimum viable participation before the feature is deemed dead?). The T/S pre-mortem is charged with this, but the *design* package has no kill-test instrumentation. |
| **Operator-as-adversary launch-gate mitigations, made concrete** | A3 + orchestrator | **HIGH** | (Finding 7 lens 6.) A3 surfaces the choice; nobody enumerates the concrete (a)-defensible mitigations as a *gate*: board-consent-gated separately-stored relink map, wired cryptographic deletion (APCG §9), no-IP-logging proof, the documented (a)→(b) migration trigger. For policing data this is launch-blocking per the framework (§2.5:41). |
| **Non-crypto participation UX** | A1 + A3 | **MODERATE** | (Finding 6.) APCG G4 hard requirement; architecture supports it; the forum/validation/selection UX for a keyless vouched user is undesigned. |
| **Key-recovery UX** | A3 | **MODERATE** | A3 names key recovery as architecture (b)'s "WORST" axis and notes APCG's IndexedDB→WebAuthn→PBKDF2 ladder (§3.3, and APCG L106 "IndexedDB is not durable... Safari purges after 7 days") — but the *user-facing recovery flow* (you lost your key; what happens to your in-flight contributions, your tier) is not designed. APCG flags IndexedDB eviction; the participatory layer inherits it unaddressed. |
| **Legal / Section-230 / liability surface** | orchestrator | **MODERATE** | User-generated annotations on policing data invite defamation, doxxing, and takedown questions. FRAMEWORK §2.5:41 makes the legal floor launch-blocking, but **no deliverable touches Section 230, notice-and-takedown, or operator liability** for community-contributed content. The T/S pre-mortem ("how does GeoPulse reject it") should hit this; the design package is silent. |
| **React production reuse base + `VCiteValidationBadge` sibling** | A1/A2 + handoff | **HIGH** | (Finding 9a.) Design framed on Python `renderer.py`; GeoPulse ships the React VCITE layer (`VCiteBadge.tsx` etc.) that is the actual production base. The D1 verification-vs-validation collision exists in React too (`VCiteVerificationBadge` = hash axis → Pillar B needs new `VCiteValidationBadge`). HANDOFF must re-map reuse onto React + add a React column. |
| **Anti-automation-bias sequencing in A2/A3 UX** | A2 + A3 | **MODERATE→HIGH (build)** | (Finding 9b.) APCG §7.3 `403 REVIEWER_ASSESSMENT_REQUIRED` — AI signal hidden until reviewer submits — is a HARD contract A5 honors but A2's badge flow and A3's forum do NOT state. Safe at the data layer; the UX flows must specify the gate (AI label shown in learner mode, gated in reviewer-contribution mode). |
| **The depth-vs-confidence UI** (D3) | A2 + orchestrator | **MODERATE** | (8b.) The reconciliation into one user-facing story is OPEN. |
| **Funding / cost / sustainability** | orchestrator | **LOW-MODERATE** | A bridging-weighted, human-reviewed, sociocratically-governed, separately-hosted APCG microservice with vouching-org onboarding has real ongoing cost (moderation labor, infra, org partnerships). No deliverable estimates it. Relevant because "modest coverage" (A4) + real cost is a sustainability question a funder/steward will ask. |
| **i18n / language access** | A1 | **LOW** | Chicago policing-data reviewers include non-English-dominant and AAVE/vernacular speakers; APCG §6.3 suppresses AI framing-analysis on testimony (verified) but no deliverable designs multilingual forum/badge copy or the vernacular-respecting validation flow. A2 open Q #5 flags the AAVE/AI-label interaction; nobody designs the inclusion. |

**Completeness verdict:** the five deliverables cover their *assigned* slices well; the gaps are the **cross-cutting, unowned** concerns — moderation-under-attack, the kill-test, the operator launch-gate, legal, non-crypto UX, key-recovery, cost. Three are HIGH (moderation abuse-paths, kill-test design, operator launch-gate). These are not failures of A1–A5 (each was scoped narrowly) — they are **synthesis/second-round obligations** the orchestrator must assign before HANDOFF.

---

## FINDING 9 — D4 ADDENDUM: React production layer, anti-automation-bias contract, Phase-3 positioning (orchestrator-flagged; all VERIFIED against GeoPulse source)

Three checks added post-hoc by the orchestrator (BRIEF §9 D4). I verified each against GeoPulse code rather than relay; results below. **All three are real gaps in the A1–A5 framing — none manufactured.**

### 9a. The design framed on VCITE's PYTHON renderer, but GeoPulse SHIPS a React VCITE layer — production reuse base is mis-identified [VERIFIED] — severity: **HIGH**

[VERIFIED — read the files 2026-06-01.] GeoPulse already ships a VCITE **React/TypeScript** layer: `client/src/components/curriculum/VCiteBadge.tsx` (exports `VCiteVerificationBadge`, `VCiteRelationBadge`, `VCiteConformanceBadge`), `VCiteEvidence.tsx` (6.6KB), `VCiteMetadata.tsx`, `client/src/utils/vciteHash.ts`, `client/src/types/vcite.ts`.

**The framing gap:** A1–A5 built the entire shell/badge/overlay reuse plan on the **Python `renderer.py`** (945 LoC). The ONLY reference to React across all five deliverables is a single A5 reuse-map cell ("productionize in React") — a passing post-handoff note. **No deliverable identifies the React layer as the production reuse base, and none audits the React side.** Per BRIEF §0 the production build happens later in GeoPulse (React, under its WCAG/screenshot gate); the static prototype is the Python renderer. So the correct framing is: **Python `renderer.py` = prototype-only target; the React VCITE layer = the production reuse base GeoPulse extends.** The deliverables are not *wrong* (the prototype IS Python per BRIEF §0), but they **under-specify the handoff**: the GeoPulse engineer inherits a Python-renderer design and must re-map every reuse decision onto `VCiteBadge.tsx`/`VCiteEvidence.tsx`/`vciteHash.ts`. This is a HIGH **handoff-completeness** gap, not a design defect.

**The React-side naming collision (the D1 collision exists in React too) [VERIFIED]:** `VCiteBadge.tsx` `VCiteVerificationBadge` renders states `pending`/`verified`/`failed` with labels **"Hash Verified" / "Hash Mismatch"** — it is unambiguously the **machine hash-integrity axis** (the React analogue of `renderer.py:_verification_badge`). Therefore the Pillar-B participatory badge MUST be a **NEW sibling component `VCiteValidationBadge`** (reading `enrichment.validation`), never a modification of `VCiteVerificationBadge`. This is **exactly D1's verification-vs-validation split, now confirmed to apply identically in the React layer** — and no deliverable flags it (A2 specs a new Python `_validation_badge` helper but is silent on the React component it must become). **Must-fix:** HANDOFF must state (i) React is the production base, (ii) Pillar B = new `VCiteValidationBadge` sibling, Pillar A overlay extends the React evidence/curriculum components, and (iii) the reuse map needs a React column.

> **Sharpens Finding 1's `captured_by` LOW note:** `vcite.ts:25` defines `VCiteCapturedBy = 'author' | 'tool' | 'model'` — all THREE values, matching SPEC/CLAUDE.md. So the **React types are correct; the JSON Schema (`['author','model']`, L35) is the outlier.** A `captured_by:"tool"` object (which A5 F6 emits) passes the React type but FAILS schema validation. The fix is a schema patch, confirmed by the React layer already being right. Still LOW (pre-existing), but now triangulated from two code sources.

### 9b. Anti-automation-bias sequencing (403 REVIEWER_ASSESSMENT_REQUIRED) — a HARD APCG contract A2/A3 do NOT explicitly honor [VERIFIED] — severity: **MODERATE→HIGH for the build**

[VERIFIED — read `VCITE_APCG_INTEGRATION.md` §3/§7.3.] The contract is explicit and hard: *":79 `GET /apcg/content/:id/ai-analysis` returns `403 REVIEWER_ASSESSMENT_REQUIRED` unless the pseudonym has submitted their own review first"*; *":81 Frontend ReviewForm gates 'Show AI analysis' ... 'AI perspective unlocks after you record yours — this prevents automation bias'"*; *":184 the only design decision VCITE-decomposition and APCG must share is the anti-automation-bias sequencing for community reviewers.*"

**Honoring status across deliverables:**
- **A5 — HONORS IT [VERIFIED].** F4.4 #2 ("AI analysis is shown to a human reviewer *only after* they submit their independent assessment") and F6 reference the `403 REVIEWER_ASSESSMENT_REQUIRED` contract directly as a hard API contract. A5 is correct.
- **A2 — DOES NOT explicitly honor it.** A2 makes "AI-assisted" a *source label* shown on the passage at weight 0 (Finding 1.1) — but the badge/validation flow never says the **AI source-check signal / AI verdict must be HIDDEN from a reviewer until they submit their own validation.** A2's open Q #5 touches AI-labelling on testimony (framing suppression, APCG §6.3) but not the *sequencing* gate. A reader sees the AI label immediately in A2's spec — which, for a *contributing reviewer*, would violate §7.3. **Gap.**
- **A3 — DOES NOT explicitly honor it.** A3's forum (Finding 4) and validation flow do not specify that AI signals are gated behind the reviewer's own submission. A3 §4.1's "Validate" verb and the thread display surface evidence types but not the AI-hidden-until-submit rule.

**Assessment:** This is a hard APCG presentation-layer constraint (the doc itself calls it "the only design decision the two must share"). A5 covers it; A2 and A3 — who own the badge and the forum, the exact surfaces where a reviewer encounters AI signal — do not. **The distinction that saves it from CRITICAL:** A2/A3 keep AI at weight 0 and as advisory (so AI never *decides*), and A5 specifies the gate at the publisher/client boundary — so the *data model* is safe; the gap is that A2/A3's **UX flows don't state the sequencing**, which a GeoPulse engineer reading A2/A3 in isolation could miss. **Severity MODERATE for the design package / HIGH for the build** (a build that ships A2's "show AI label immediately" without the §7.3 gate would breach a hard contract). **Must-fix:** synthesis/DESIGN.md must state that for *contributing reviewers* the AI-assisted signal is gated behind their own submission (per §7.3), and the badge's AI label is shown immediately only in the *read-only/learner* mode (the doc's "two rendering modes over same data: editorial visible vs community gated," :149). This also interacts with A2's source-label design: the "AI-assisted" label is fine in learner/read mode, gated in reviewer-contribution mode.

### 9c. Phase-3 realization-not-rebuild positioning — A5 nails it; A1–A4 are silent [VERIFIED] — severity: LOW (positioning)

[VERIFIED — `VCITE_APCG_INTEGRATION.md` §4.3:138.] The reader-selection layer IS GeoPulse's own anticipated Phase 3: *"Reviewer-contributed VCITE: community members can add `{captured_by: 'author'}` evidence for unsupported claims, not just accept/reject AI's."* — exactly Pillar C.
- **A5 — POSITIONS CORRECTLY [VERIFIED].** F6 explicitly frames A5 as "the realization of an anticipated phase, not a rebuild," cites the doc as the parent design, and slots beneath it (the comparison table + "complementary, not a rebuild"). Exemplary.
- **A1–A4 — silent on this.** They design their slices without referencing that Pillar C realizes GeoPulse's own Phase-3 plan. Not a defect (A5 owns integration positioning), but the **HANDOFF should lead with A5's realization-not-rebuild framing** so the GeoPulse reviewer sees this as completing their roadmap, not a parallel proposal (the researcher-practitioner and the GeoPulse-engineer-as-recipient will react very differently to "we built your Phase 3" vs "we built a new thing"). **Fold into HANDOFF.md framing.** Severity LOW.

**Finding 9 net:** all three D4 checks are real and verified. 9a (React production base + `VCiteValidationBadge` sibling) is a **HIGH handoff-completeness** item; 9b (anti-automation-bias sequencing in A2/A3's UX) is **MODERATE for design / HIGH for build**; 9c (Phase-3 positioning) is **LOW** but improves HANDOFF reception. None changes a pillar's keep-verdict — they are synthesis/HANDOFF obligations.

---

## CLOSING — (a) MUST-FIX-BEFORE-SYNTHESIS · (b) per-pillar verdict · (c) Nothing-to-report dimensions

### (a) Prioritized MUST-FIX-BEFORE-SYNTHESIS list

**CRITICAL — none.** (No floor violation, no spec-unsafety, no manufactured-CRITICAL. The package is fundamentally sound.)

**HIGH (block synthesis until addressed — assign as synthesis tasks or a targeted second-round):**
1. **Operator-as-adversary launch-gate (GTFO-ICE).** Elevate A3's "tradeoff the owner owns" into an explicit, enumerated launch-gate for *policing data*: board-consent-gated + separately-stored + audited relink map, wired cryptographic-deletion (APCG §9), no-IP-logging, and a documented (a)→(b) migration trigger. The framework treats the legal+safety base as non-waivable for policing data (FRAMEWORK §2.5:41, verified). *(Finding 7 lens 6, Finding 8d.)*
2. **Moderation abuse-paths / coordinated-attack response.** Design the hostile case the weight ladder does NOT cover: comment/proposal/flag flooding (vs validation flooding), harassment via the selection→annotate affordance, dispute-panel brigading. *(Finding 8d.)*
3. **§6 empty-room kill-test design + instrumentation.** Define the falsification (what empty-room failure looks like; minimum viable participation; how the unproven "community shows up" bet gets tested) — coordinate with the T/S pre-mortem. *(Finding 8d.)*
4. **React production reuse base + `VCiteValidationBadge` sibling (handoff-completeness).** HANDOFF must state that GeoPulse's React VCITE layer (`VCiteBadge.tsx`/`VCiteEvidence.tsx`/`vciteHash.ts`) — NOT the Python `renderer.py` (prototype-only per BRIEF §0) — is the production reuse base, add a React column to the reuse map, and specify Pillar B as a NEW `VCiteValidationBadge` sibling (the D1 hash-vs-validation collision exists in React too: `VCiteVerificationBadge` = "Hash Verified" axis). *(Finding 9a — VERIFIED against GeoPulse source.)*
5. **Anti-automation-bias sequencing in A2/A3's UX (HIGH for the build).** APCG §7.3 `403 REVIEWER_ASSESSMENT_REQUIRED` (AI signal hidden until a contributing reviewer submits) is a HARD shared contract A5 honors but A2's badge flow and A3's forum do not state. DESIGN.md must specify: AI-assisted signal/label shown immediately in *learner/read-only* mode, gated behind own-submission in *reviewer-contribution* mode (the doc's "two rendering modes over same data"). *(Finding 9b — VERIFIED against VCITE_APCG_INTEGRATION.md §3/§7.3.)*

**MODERATE (fix in synthesis / DESIGN.md):**
6. **Correct A1's Hypothesis-orphaning citation** to A5's verified figures (~22%/53%/88%-of-orphans-unrecoverable) and the correct authors (**Aturban, Nelson & Weigle 2015**); retract A1's "verified" label on that source. *(Finding 3 — the one real citation error.)*
7. **Resolve D3 into ONE user-facing tier vocabulary** (depth tiers vs APCG Draft/Under-Review/Verified). Honestly separated by A2/A5; the *alignment* is unowned. *(Finding 8b; student-learner persona.)*
8. **Align A3's stale `enrichment.participation` JSON to A5's flat-sibling D2 shapes** (`validation`/`discussion`/`revisions`); adopt A5's field names (`depth_tier`, `revisions.accepted[]`, `by_passage_pseudonym`, `last_validated`). *(Finding 8a.)*
9. **Stub or explicitly defer the non-crypto participation UX** (APCG G4 inclusion). *(Finding 6, 8d.)*
10. **Add legal/Section-230/key-recovery** to the synthesis risk register (or hand to the T/S pre-mortem). *(Finding 8d.)*
11. **Specify or defer-with-owner the bridging-weight formula** + M4 "needs-corroboration" exact copy (pull-not-push, no countdown). *(Finding 8c, LOW-1.)*

**HANDOFF framing (LOW but improves reception):** lead HANDOFF.md with A5's **realization-not-rebuild** framing — Pillar C IS GeoPulse's own anticipated Phase 3 (`VCITE_APCG_INTEGRATION.md §4.3:138`, reader-contributed `{captured_by:"author"}` VCITE). Position as completing their roadmap, not a parallel proposal. *(Finding 9c — VERIFIED.)*

**LOW:** `captured_by` schema/spec drift — schema allows only `['author','model']` (L35) but SPEC/CLAUDE.md AND the React `vcite.ts:25` (`'author'|'tool'|'model'`) allow three; a `captured_by:"tool"` object passes React types but FAILS schema. The schema is the outlier — flag to VCITE maintainers (pre-existing, triangulated from two code sources, Finding 9a). PVEST 24h-cooling-after-3-reviews omission (add for completeness); funding/cost + i18n notes.

### (b) Per-pillar verdict

| Pillar | Verdict | Rationale |
|---|---|---|
| **A1 — UX shell + overlay** | **KEEP** (fix Finding-3 citation; HANDOFF adds React base) | WCAG corrections genuine + verified (1.4.11); renderer reuse plan code-grounded + verified (945 LoC, no drawer/overlay confirmed by null result); additive-extension decision sound. Defects, both synthesis-level: (i) the orphaning citation (numbers + author wrong, "verified" mislabel) — A5 already corrected it, conclusion unchanged, fidelity fix; (ii) framed on Python `renderer.py` without naming the React layer as the production base (Finding 9a) — correct for the prototype (BRIEF §0) but the HANDOFF must re-map to React. Not a re-do. |
| **A2 — Badges** | **KEEP** (add §7.3 sequencing to the badge flow) | Source/depth orthogonality is the right central commitment (verified against APCG §4.3 no-ranking); anti-gamification invariants faithful to FRAMEWORK §1B; all load-bearing citations (DKR, Community Notes, Douceur, C2PA) verified; schema alignment to D2 correct. One gap (Finding 9b): the badge flow shows the AI-assisted source label immediately and does not state the §7.3 anti-automation-bias gate for *contributing reviewers* (AI hidden until own-submission). Data layer is safe (AI weight 0); the UX flow must add the gate. Synthesis fix, not a re-do. Also names the new `VCiteValidationBadge` React sibling in synthesis (9a). |
| **A3 — Identity + forum + revisions** | **KEEP** (revise JSON to D2; add §7.3 gate; synthesis elevates operator gate) | The architecture (a)/(b)/(c) analysis with explicit axes is the strongest single piece of options-with-tradeoffs work in the package; operator-gap and stylometry-residual flags genuine + verified (APCG §3.1); revision hash-chain spec-safe. Three synthesis-level revisions (none re-research): (i) stale `participation` namespace JSON → A5's flat shapes (8a); (ii) the forum/validation flow must state the §7.3 AI-hidden-until-submit gate (9b); (iii) the operator launch-gate must be elevated by synthesis (Finding 7/8d) — but A3 *correctly* handed the values-choice to the owner, so that is the orchestrator's lift, not A3's error. |
| **A4 — Participation research** | **KEEP** | Exemplary anti-sycophancy: swung the beneficiary test at the owner's own "incentivize" framing, refused lurker-conversion, kept a 9-item forbidden list, kept overjustification residual MODERATE. ≥15 sources, 4 lenses, all spot-checked citations verified (DKR effect sizes, Community Notes, dark-patterns taxonomy). The riskiest pillar handled most honestly. |
| **A5 — Integration spine** | **KEEP** | Code-grounded throughout (read every primitive line-by-line); the additivity proof + top-level-`additionalProperties:false` trap + AI-at-0-structural are the spec-safety backbone and all verified against schema/SPEC; independently caught A1's citation error and the depth↔confidence tension; hybrid data-locality recommendation is the only one honoring unlinkability + GDPR + portability + static-prototype. Pre-assessment scorecard (prediction-then-confirmation) is good practice. |

### (c) Does any pillar need a SECOND ROUND?

**No pillar needs a research second-round.** All five meet their source floors, are evidence-backed, and converge with options+tradeoffs where real choices exist. The five HIGH items (operator launch-gate, moderation abuse-paths, kill-test, React-base/`VCiteValidationBadge` handoff-completeness, §7.3 anti-bias sequencing in A2/A3 UX) are **synthesis/HANDOFF/build obligations**, not research gaps: three are cross-cutting concerns no pillar was scoped to own (best handled in DESIGN.md + the T/S pre-mortem); the React-base item is a HANDOFF re-mapping (the prototype is correctly Python per BRIEF §0); the §7.3 item is a UX-flow clause A2/A3 must add (the data layer is already safe and A5 covers the contract). None requires re-running A1–A5. If the orchestrator's convergence gate (BRIEF §7) finds a tension under-optioned, the only candidate is the **bridging-weight formula** (A2/A5 integration question, currently a constraint without a formula) — a *targeted* A2+A5 micro-pass would close it, but it is deferrable to GeoPulse with a named owner. **Recommendation: proceed to synthesis; assign the 5 HIGH items as synthesis/HANDOFF/pre-mortem tasks; no full second-round.**

### (c) Dimensions where I have NOTHING TO REPORT (no manufactured problems)

- **1st-order sycophancy:** Nothing to report — the four flagged pushbacks are genuine and verified (Finding 2).
- **2nd-order sycophancy (manufactured/inflated severity):** Nothing to report — no fabricated CRITICALs; uncertain items correctly self-capped at MODERATE (Finding 5).
- **Spec-safety (D1/D2 honored):** Nothing to report — PASS by construction; all CLAUDE.md BLOCKING rules honored (Finding 1).
- **Framework bright line / beneficiary test:** Nothing to report — every mechanism correctly tagged; no forbidden mechanism slipped through under a euphemism; I re-derived the tags independently (Finding 4).
- **Citation fidelity:** ONE issue (A1 orphaning, MODERATE, already caught by A5) — everything else verified (Finding 3).

**Final stance (honesty check on my own audit):** I found 1 real citation error (already self-corrected by A5), 5 HIGH items (three cross-cutting unowned completeness gaps + two D4 handoff/build gaps verified against GeoPulse source — none a pillar defect), and a handful of MODERATE/LOW alignment + inclusion items. I did NOT manufacture a CRITICAL, did NOT inflate the citation error to HIGH (A5's catch + unchanged-conclusion bound it), and I recorded "Nothing to report" on four of the eight dimensions because that is the truthful result — per BRIEF §5 and my own 2nd-order standard, a clean dimension reported clean is the rigorous outcome, not a failure of scrutiny. The three D4 checks all landed as REAL gaps (React production base mis-framed, §7.3 sequencing absent from A2/A3 UX, Phase-3 positioning only in A5) — verified against code, not relayed. The package is **strong and synthesis-ready** once the HIGH synthesis/HANDOFF/build items are assigned; no pillar needs a second round.

---
**STATUS: COMPLETE.** Output: `/home/cgraziul/vcite/integration/geopulse-participation/research/A6-audit.md`
