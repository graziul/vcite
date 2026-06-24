# STEP 0 — The Format-Carrier Probe (pre-registered protocol)

**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Status:** pre-registration draft (2026-06-24). **Cost:** $0 build (reference impls + the `sparks` site already
exist); bounded labor only. **Source:** scopes Step 0 of `REGISTRY-OPTIONS.md` §8 + the open thread in §11(3);
aligns with the 60–90-day window proposed in `research/R4-adoption.md`.

---

## 0. What this is, and why it is the first step

This is the **cheapest, most decisive, build-nothing** step in the whole identity-architecture roadmap. It
exists because the architecture fork (CENTRAL / FEDERATED / SELF-SOVEREIGN) is *downstream* of a prior question
that the corpus estimates is only **~20–35% likely** to resolve in the identity layer's favor:

> **Does the VCITE standard even need an identity carrier to spread — or does the pure format find a toolchain
> carrier on its own?**

If the pure format spreads, the entire identity layer is **off the adoption critical path** and must not be
built speculatively. If it does not, *only then* is the architecture fork reached — and still gated behind R1
(board threshold), R3 (IRB), and the policing kill-test. Building any identity architecture before this probe
is "the Solid mistake" (`REGISTRY-OPTIONS.md` §7–8: Solid = ~8 years, pure architectural merit, no carrier, low
adoption).

**Pre-registration is the point.** The criteria, candidate list, and decision rule below are fixed **before**
recruiting party #1, so a NULL cannot later be rationalized into a PASS (or vice versa). This document, at its
freeze commit, *is* the pre-registration (§10).

**Both binding constraints are honored by construction.** The probe has **no attention layer and no identity
layer** — it tests pure format adoption — so there is nothing to couple (constraint #1) and reach/virality is
never measured or invoked (constraint #2). It measures *format stickiness*, never legitimacy.

---

## 1. The claim under test (the owner's bet, stated fairly — anti-sycophancy)

**The owner's bet (benefit B5).** A pure verification standard has weak day-one network effects; an
identity+attention layer is the **easier first step** / a stronger adoption carrier.

**What the probe actually tests** is the counterfactual the corpus identified: *can the pure format be adopted
and retained by an unaffiliated third party with **no identity layer at all**?* A PASS means the identity layer
is not the thing standing between VCITE and adoption.

**Prediction registry (record priors NOW, before running).** The corpus prior: **~20–35%** that the
identity+attention bootstrap net-accelerates standard adoption vs. the counterfactual (ship the pure standard +
reference impls + the `sparks` deployment). Owner's own prior: **[FILL BEFORE FREEZE]**. Logging both prevents
hindsight re-anchoring.

---

## 2. Operational definitions (grounded in the spec — no invented terms)

**"Conformant VCITE object"** = an artifact meeting **≥ L1** conformance: the required fields `text_exact`,
`hash`, and `source.title` (`SPEC.md` §8, lines 369–377). L1 needs **no network, no archive, no identity
service**. The reference L1 example is `examples/ai-output-l1.txt`; the L2 (journalism) example
`examples/journalism-l2.json` carries **no `enrichment` field at all** — it is the canonical "no-identity
emission."

**"No identity layer" is the DEFAULT, not a special mode.** The core schema is closed: `additionalProperties:
false` at top-level, `Source`, and `Target` (`schema/vcite.schema.json` lines 42/93/142); `captured_by` is a
**FROZEN** enum `["author","tool","model"]` describing *agent type, not identity* (`SPEC.md` §4.1 line 414;
schema lines 34–37). Identity can *only* live under `enrichment.*` (`additionalProperties: true`, line 203).
So emitting with no identity is simply the complete, schema-valid output of the reference implementation —
there is literally no field slot to put an identity in.

**"Emit"** = the party produces ≥ 1 conformant object **bound to their own content** (not a copy of an IDEP
example), via the reference tooling: `pip install -e implementations/python` → build a `VCiteCitation` →
`.to_json()`; *or* the no-library SHA-256 path (`SPEC.md`/README hash recipe); verified by `python
tools/verify.py <artifact>` (or `VCiteCitation.verify()`). The conformance gate is **mechanical** — `verify.py`
passes — not a judgment call.

**"Retain"** = the format **stuck**: ≥ 3 conformant objects across ≥ 2 distinct artifacts/sessions, separated
by ≥ 2 weeks, inside the party's *own* workflow — not a one-off trial under observation.

**"Unaffiliated party"** = an org/individual that is **not IDEP** and **not doing a personal favor**, with their
*own* reason to want verifiable citation. Record each party's relationship distance to IDEP at recruitment.

**"Without hand-holding"** = adoption achieved within a fixed **support ceiling**: public docs + the reference
impl + the `sparks` reference site + **at most ONE ≤ 60-minute onboarding touch** + async Q&A. **No custom
engineering by IDEP**; IDEP never writes the party's integration. Every support contact is logged
(timestamp / duration / what was asked). Exceeding the ceiling **reclassifies that party to NULL**, by rule.

---

## 3. Sample & recruitment — the 2–3 carriers

Three emission contexts VCITE was designed for, each with an **independent** reason to adopt (so adoption is a
carrier signal, not a favor):

| Carrier | Native conformance target | Independent reason to want it |
|---|---|---|
| A **newsroom / data-journalism desk** | L2 (the spec's "journalism" row) | FOIA provenance; quote/passage verification that survives link rot |
| A **research lab / data team** | L1–L3 | citation integrity in papers/datasets; reproducible passage anchoring |
| An **AI pipeline / tool builder** | L1 (`ai-output-l1` is exactly this) | provenance for model-generated claims that "cannot be retrieved by anyone but the author" |

- **Pre-register the candidate list.** Name (or role-anonymize) every party approached **before** the probe and
  freeze it. **Report all approached**, including non-adopters — no survivorship cherry-picking.
- **Capacity-bounded N = 2–3.** This is right for ~20 h/wk solo capacity; over-recruiting invites hand-holding
  (which is itself a confound, §5).
- **Seed-asymmetry note (Matthew lens, carried loudly).** The parties IDEP can actually reach are likely
  already-resourced / already-connected. A PASS *among the well-resourced does not generalize* to a marginalized
  emitter. Record each party's resource/visibility level; a PASS is reported with this scope limit attached
  (ties to the substrate's #1 Matthew-effect risk).

---

## 4. Pre-registered outcome criteria (falsifiable; numbers fixed now)

| Outcome | Definition (fixed before data) | Directed next action |
|---|---|---|
| **PASS** | ≥ 1 unaffiliated party **emits AND retains** (≥ 3 conformant objects, ≥ 2 artifacts, ≥ 2 weeks apart) **within the support ceiling**, by timebox end | The format found a carrier on its own → **the identity layer is NOT on the adoption critical path.** Do not build it speculatively; revisit only if a *specific* concrete need surfaces. |
| **NULL** | Parties emit only with **hand-holding beyond the ceiling**, OR emit once but **don't retain**, OR adopt the *idea* but not the conformant *format* | The format needs a stronger carrier → **only now** is the architecture fork (`REGISTRY-OPTIONS.md` §3–4) reached — and still gated behind R1 + R3 + the policing kill-test before any build. |
| **FAIL / NEGATIVE** | **No** approached party will even trial it | The **value proposition**, not the carrier, is the problem → reconsider the standard's pull *before any identity work*. Do **not** treat identity as the fix for a weak value prop (that is `REGISTRY-OPTIONS.md` §7's category error). |

The decision rule is **fixed in advance**: each outcome maps to its action above *before* any data is seen.

---

## 5. Threats to validity & pre-committed confound controls

- **Favor confound** — an affiliated party emitting as a favor is not carrier evidence. → unaffiliated criterion
  + logged relationship distance; a favor-emit is scored **NULL**, not PASS.
- **Hand-holding confound** — IDEP engineering the integration manufactures a false PASS. → support ceiling +
  contact log; exceeding the ceiling **reclassifies to NULL**.
- **Demand / Hawthorne effect** — emitting because observed. → the **retention** metric (≥ 2 weeks, ≥ 2
  artifacts) is the guard; a one-off under observation is **NULL**.
- **Survivorship** — reporting only adopters. → pre-registered candidate list; report **all** approached +
  drop-off reasons.
- **Construct slip** — party adopts "provenance as an idea" but not conformant VCITE. → require a **verifiable
  conformant object** (`tools/verify.py` passes), not enthusiasm.
- **Probability co-anchoring** — don't let the corpus's ~20–35% prior bias the coding. The criteria are
  **mechanical** (verify.py + a retention count), not judgment.

---

## 6. Measurement & honest-status discipline

Per party, collect only: emission count, conformance level achieved, retention (objects × artifacts × span),
the support-contact log, the stated reason for adopting/declining, and the drop-off point.

- **No impact claims, no endorsement claims.** Do **not** announce "X uses VCITE" during or after without that
  party's explicit consent (consistent with IDEP's no-impact-claims editorial rule). The probe measures *format
  stickiness*, not endorsement, reach, or legitimacy.
- Observation is **artifact-level** (the emitted objects), which keeps the core probe clear of human-subjects
  research — see §7.

---

## 7. Governance & ethics gating (where R1 / R3 actually sit)

- **R1 (CDSO board seat-threshold to open a participation rung): not triggered.** The probe **builds nothing**
  and **deploys no identity layer**, so it opens no rung and creates no identity-to-activity map.
- **R3 (IRB wall before real-human participation/report-back):** the probe **as specified** observes *emitted
  artifacts* (format adoption by organizations) — **not human subjects**. **However**, if you add a structured
  **interview / experience report-back** from participants, that may cross into human-subjects research →
  **settle the IRB question (exempt determination vs. review) BEFORE** any such interview. **Keep the core probe
  artifact-level** to stay clear of R3; treat experience-interviews as an **optional, separately-gated add-on.**
- No policing data is touched; the bright line and the spec-safety invariant hold by construction.

---

## 8. Timebox, cost, capacity

- **Timebox:** 60–90 days, pre-registered start/stop dates (aligns with `R4-adoption.md`).
- **Cost:** **$0 software** — reference impls (`implementations/python`, JS hash) + the **`sparks`** reference
  deployment (`~/ResearchOr/site/`, a live no-identity VCITE site) already exist. **No funding line required**
  (this is what distinguishes Step 0 from every downstream step, which the corpus gates on G2 funded-moderation).
- **Cost honesty:** the probe is free of *build*, **not free of *time***. Recruitment + ≤ 1 onboarding/party +
  async Q&A + outcome coding is a bounded labor draw against ~20 h/wk solo capacity — name it; don't let "free"
  hide the hours.

---

## 9. The directed outcome on NULL / FAIL / no-funder (pre-committed, so it can't be rationalized away)

Per `WLO:150` and `REGISTRY-OPTIONS.md` §8: on **NULL or FAIL** (or, later, no funder, or a null policing
kill-test), the framework's **directed** outcome is to **ship the standard honestly without the
identity/attention layer.** That is a *legitimate, planned* result — **not a failure.** Pre-committing to it now
forecloses the NULL → "build identity anyway" rationalization that residual R-v / REC-1 warn is the exact
incentive gradient pulling toward the breach.

---

## 10. Pre-registration freeze

This document is the pre-registration. **Before recruiting party #1:**
1. Fill the **owner prior** (§1) and the **candidate list** (§3).
2. Fix the **start/stop dates** (§8).
3. Commit, and **record the freeze commit hash here:** `[FILL ON FREEZE]`.

Any change after recruitment begins is a **logged amendment** appended below — never a silent edit. Mechanical
criteria (§4) and confound rules (§5) are **not** amendable mid-probe.

---

## 11. What only the owner can decide now

Three slots; everything else in this protocol is already fixed:
1. **Who** are the 2–3 real parties (concrete names from IDEP's network — newsroom / lab / AI pipeline)?
2. **When** does the 60–90-day window start?
3. **What is the owner's prior** probability the pure format spreads on its own (to log against the corpus's
   ~20–35%)?

On answers to those three, the probe is ready to freeze and run — at **$0 and zero build**, it is the single
highest-expected-value action on the entire identity roadmap.
