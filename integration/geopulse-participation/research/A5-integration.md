# A5 — VCITE ↔ APCG/GeoPulse Integration Spine

**Agent:** A5-integration · **Team:** vcite-geopulse-participation · **Date:** 2026-06-01
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — not a University of Chicago project.**
**Charge:** Make the other pillars buildable and spec-safe. Selection→VCITE target; enrichment
schema for verification/discussion/revisions (additive, FROZEN-safe); architecture (APCG as a
separate microservice feeding VCITE enrichment, read-only API boundary, renderer consumption, AI at
depth-0, staleness); build sequence + reuse map; data-locality options + tradeoffs.

> **Status legend:** ✅ verified against primary source · ⏸ design proposal (no single source dictates) ·
> ⚠️ tension / risk · 🔎 open question.

---

## INDEPENDENT PRE-ASSESSMENT (written before reading peer deliverables A1–A4)

Written after reading only my own primitives: `SPEC.md`, `schema/vcite.schema.json`, `tools/enhance.py`,
`tools/hashdb.py`, and the BRIEF. I have **not** yet read A1 (ux-shell), A2 (badges), A3 (identity-forum),
or A4 (participation). This is my prior, so a later "I agree with A2" carries weight.

My independent read of the integration problem, before peer influence:

1. **The additivity claim is structurally sound but under-specified in one place.** `Enrichment` is
   `additionalProperties: true` (schema line 203) and the top-level object is `additionalProperties: false`
   (line 42). So *all* participatory data MUST nest under `enrichment.*` — you cannot add a sibling
   top-level `discussion` key; the schema would reject it. This is a real constraint the other agents may
   gloss: "additive" does **not** mean "add a top-level field," it means "add a key inside `enrichment`."
   The hash is computed only over `target` segments (§5.1), so anything under `enrichment` is hash-inert by
   construction. The additivity argument is therefore *trivially* true for the hash and *requires the
   `enrichment` nesting* to be true for the schema. Both must be stated.

2. **`enhance.py` does NOT emit `char_start`/`char_end` today.** It builds `VCiteTarget` with only
   `text_exact` + truncated context (lines 61–65). The BRIEF's Pillar C says a selection becomes a target
   "+ offsets." So either (a) offsets are NEW work at selection time (browser knows the offset; the tool
   does not), or (b) we accept L1/L2 targets without offsets and re-derive offsets at render via the
   W3C-Annotation TextQuoteSelector + TextPositionSelector pattern. I lean (a): the *browser selection event*
   is the only place the true offset exists; the server should persist it, not recompute it. This is a
   concrete gap, not a criticism — `enhance.py` was built for batch document upgrade, not live selection.

3. **`hashdb.py` drift is document-level, not passage-level.** `record_source(url, content)` hashes the
   *whole* fetched document (line 211, `_hash_content`) and raises a drift event when the document hash
   changes (lines 232–254). It does **not** tell you *whether a given passage still resolves* after drift —
   only that *something* in the document changed. Re-anchoring a passage after drift therefore needs the
   *verify.py* passage-locator (fuzzy match on `text_exact` + context), not `hashdb` alone. `hashdb` is the
   "has the source moved?" signal; `verify.py` is the "can I still find the passage?" relocator. The
   re-anchoring story must compose the two; neither does it alone. (To be confirmed when I read verify.py.)

4. **The biggest architectural risk is identity-coupling leaking into VCITE.** APCG governance needs to
   know *who* contributed (assurance tier, pseudonym, anti-Sybil). VCITE enrichment is **portable and
   publishable** — anything written there is, in effect, public. If raw pseudonym→passage maps or
   assurance-tier provenance land in `enrichment`, the per-passage-unlinkability hard requirement (BRIEF
   §2.1) breaks the moment someone exports the VCITE JSON. The clean separation: **enrichment carries
   aggregates + per-passage display handles only; the APCG service holds the linkable identity graph.**
   This pushes me, a priori, toward the **hybrid** data-locality option (enrichment = public read-model,
   service = private write-model) before I have read A3. I will check whether A3 reaches the same place.

5. **AI-at-depth-0 is an architecture property, not just a policy.** "AI never carries governance weight"
   (BRIEF §3) is enforceable structurally: if `weight(AI)=0` is a *computed* property of the depth function
   and AI contributions are written to a *separate* `enrichment.verification.signals[]` array (never into
   `contributions[]` which sum to depth), then no UI bug or future code path can accidentally let a model
   vote. Policy-in-code beats policy-in-prose. I expect A2 to define the depth math; my job is to make sure
   the *shape* keeps AI signals out of the summed set.

Anti-sycophancy note to self: the owner's framing ("make the others buildable") invites me to declare
everything composes cleanly. Two things genuinely do not compose yet — offsets (gap #2) and passage-level
re-anchoring (gap #3) — and I will not paper over them. "Nothing to report" is allowed elsewhere; here there
*is* something to report.

---

## F0 — Primitive inventory (verified against source code, 2026-06-01)

What each existing tool actually does, read line-by-line — the substrate the spine reuses. ✅ = read in full.

| Tool | Function (verified) | What it gives the spine |
|---|---|---|
| `enhance.py` ✅ | `_build_vcite_object()` (L37–95) builds `VCiteTarget(text_exact, text_before[-50:], text_after[:50])`; computes `fragment_url` via `build_text_fragment_url`; sets `captured_by="model"`, `id=f"vcite-{i+1:03d}"`. | Batch selection→target for *documents*. **Does not set `char_start/char_end`** (gap #2). `id` scheme is positional, not hash-derived — see F1. |
| `verify.py` ✅ | `find_passage()` (L104–138): 3-strategy locator — exact-normalized → case-insensitive → fuzzy (`_fuzzy_search`, difflib, 3-word anchors, **0.85 threshold**, ±20% length window). Returns `PassageMatch{found, matched_text, char_start, char_end, context_before/after, match_type, similarity}`. | **This is the re-anchoring engine.** After drift, re-run `find_passage` on fresh source: `found` → new offsets; `match_type=="fuzzy"` → flag for human review. Resolves gap #3 *when composed with hashdb*. |
| `hashdb.py` ✅ | `record_source(url, content)` (L202–263) hashes the **whole document** (`_hash_content`, NFC+SHA-256), raises a `drift_events` row (with affected `citation_ids` via `source_url` join) when the doc hash changes. `check_drift(url)`, `drift_report()`. | Document-level "has the source moved?" signal. **Not** passage-level relocation. Staleness trigger feeding APCG §5.3 / G3 (72h). |
| `enrich.py` ✅ | `_merge_enrichment()` (L208–219) merges a patch keyed by sub-object name (`verification`/`strain`) into `citation.enrichment`, **preserving unrelated pre-existing keys** (`if v is None: continue; current[k]=v`). Documents the enrichment schema in its module docstring (L10–32). | **The canonical additive-write primitive.** `enrichment.discussion` / `enrichment.revisions` merge identically — no new mechanism needed. Proof of additivity in working code, not just schema. |
| `renderer.py` ✅ | `_verification_enrichment()` (L384) reads `enrichment.get("verification")`; `_strain_enrichment()` (L391) reads `enrichment.get("strain")`. `_VERIFY_LABELS` (L372) defines status vocab. CSS classes `.vcite-verify--{ok,info,warn,drift,fail,muted}`. Reads enrichment defensively (absent → empty badge). | **The renderer already consumes namespaced `enrichment.*` sub-objects.** Adding `discussion`/`revisions` consumers is the *same* pattern (A1's job). Defensive reads mean missing sub-objects never break render. |
| `fragment_url.py` ✅ | `build_text_fragment_url()` (L92): emits `#:~:text=[prefix-,]start[,end][,-suffix]`, percent-encoded; `None` if <3 meaningful words. Heuristic only — never fetches. | L3 deep-link for a selected passage. Browser-side selection can build the *same* URL client-side via the Text Fragment API. |

**Verified enrichment.verification shape** (written by `enrich.py` L133–155, read by `renderer.py`): keys
`status` ∈ {`verified`,`source-drift`,`partial`,`unreachable`,`internal-mismatch`,`internal-only`,`not-checked`},
`internal_hash_valid`, `source_hash_valid`, `match_type`, `match_similarity`, `source_hash_recomputed`,
`source_checked_url`, `checked_at`, `warnings[]`. **This is the AI/tool hash-integrity axis ("built right")
— weight 0, and per orchestrator decision D1 it is RESERVED: do not touch it.** ✅ Confirmed load-bearing:
read by `renderer.py:387` + asserted in `tools/tests/test_renderer_enrichment.py` (5 sites) and
`tools/tests/test_enrich.py`. The participatory assurance axis ("right thing") lives in a **separate new
key `enrichment.validation`** (F3.1) — never co-mingled with `verification`.

---

## F1 — Selection → VCITE target → stable anchor

**The pipeline (✅ grounded in `enhance.py` + W3C Web Annotation Data Model TextQuoteSelector/TextPositionSelector):**

1. **Reader selects text in the rendered shell** (Pillar A/C). The browser `Selection` API yields the raw
   selected string and its DOM `Range`. From the Range we derive, *client-side*:
   - `text_exact` = the selected substring (NFC-normalized for hashing only; stored verbatim per schema L104–107).
   - `text_before` = up to 50 code points immediately preceding (`Range.startOffset` walked back over text nodes).
   - `text_after` = up to 50 code points immediately following.
   - `char_start` / `char_end` = code-point offsets into the **document's canonical plain-text rendering**
     (the same plain text VCITE/`source_fetch.html_to_text` produces — A1/A5 must agree on one canonicalizer
     so offsets are stable). This is W3C Web Annotation's **TextPositionSelector**; `text_*` is its
     **TextQuoteSelector**. VCITE already extends TextQuoteSelector (SPEC P6); we are adding the position
     selector it already reserves fields for (`char_start`/`char_end`, schema L118–127).
2. **Hash** = `compute_hash(text_exact, text_before, text_after)` per SPEC §5 — **client-side or server-side,
   identical result** (the JS impl in `implementations/javascript/` mirrors the Python). The hash is computed
   over `target` segments only; nothing participatory enters it.
3. **`id` assignment.** SPEC §4.1 *recommends* `"vcite-" + first 8 hex of hash`; the schema enforces
   `^vcite-[a-f0-9]{8}$` (L16). **For the participatory layer the `id` MUST be the hash-derived form, not
   `enhance.py`'s positional `vcite-001`.** Rationale: the `id` is the **stable anchor** for the passage's
   thread + validation + revisions. A positional id breaks the moment the document is re-paginated or a
   second passage is inserted; a hash-derived id is stable as long as the passage *wording + context* is
   stable. This is a concrete, spec-compatible decision: switch the live-selection path to
   `id = "vcite-" + sha256_hex[:8]`. (8 hex = 32 bits → birthday-collision ~1 in 77k at 1k passages/doc;
   acceptable per-document, and the APCG service can disambiguate the rare collision by full hash.)
4. **Anchor semantics.** The `citation.id` is the foreign key that APCG's separate datastore uses to attach
   `thread`, `validation depth`, and `revision history`. VCITE holds the *passage definition + public
   read-model*; APCG holds the *write-model keyed by `id`* (see F4). The `id` is therefore the **single
   join key across the service boundary** — it must be in the rendered DOM (`data-vcite=` already is, per
   `renderer._inject_group` L607) so the client can address the right passage when posting a comment.

> ⚠️ **Open design choice (≥2 options, F1a):** *What is the anchor when the passage text drifts?* The
> hash-derived `id` is stable against re-pagination but **changes if the wording changes** (different hash).
> Two options for keeping a thread attached across a legitimate source revision — resolved in F5.

---

## F2 — Re-anchoring when source text drifts (composing hashdb + verify)

Neither tool re-anchors alone (pre-assessment #3, now ✅ confirmed by code). The spine composes them:

```
                ┌─ hashdb.record_source(url, fresh_text) ──┐
 staleness cron │   returns (is_drift, content_hash)        │  ← APCG §5.3 source-level trigger / G3 72h
                └───────────────┬───────────────────────────┘
                       is_drift = True
                                │  (affected citation_ids via source_url join, hashdb L241)
                                ▼
        for each affected citation:  verify.find_passage(fresh_text, citation)
                                │
        ┌───────────────────────┼───────────────────────────────┐
   match_type ∈ {exact,         match_type == "fuzzy"            not found
     normalized}                (similarity ≥ 0.85)               │
        │                        │                                │
   passage moved, wording        wording lightly edited:          passage gone / heavily rewritten:
   intact → silently update      re-anchor as PROPOSED, queue     mark enrichment.verification.status
   char_start/char_end +         human confirmation (depth-0      = "source-drift"/"unreachable";
   fragment_url; status          AI signal, weight 0); keep old   open a revision proposal (F3 revisions),
   "verified"                    id until a human accepts          NEVER auto-rewrite text_exact (spec FROZEN)
```

**Spec-safety invariant:** re-anchoring MAY update `char_start`/`char_end`/`fragment_url` (OPTIONAL,
additive, NOT hash inputs) and MAY write `enrichment.verification.status`. It MUST NOT rewrite `text_exact`,
`text_before`, `text_after`, or `hash` — those are the FROZEN fingerprint (SPEC §5/§4 FROZEN). A drifted
passage whose wording changed becomes a **revision proposal**, not an in-place edit. This keeps the original
citation cryptographically intact (a reader can still verify the *original* wording against an `archive_url`
snapshot) while the live thread migrates via the F5 lineage pointer.

> 🔎 **Open question (F2a):** `hashdb` drift is document-hash-level, so *any* edit anywhere in the source
> flags *every* citation on that URL for re-`find_passage`. At scale this is wasteful but correct (false
> positives cost a fuzzy search, not a wrong answer). A passage-scoped drift index (store last-known
> `char_start` per citation, re-check only the local window first) is a **post-handoff optimization**, not
> needed for the prototype. Flagged, not built.

### F2b — Anchoring robustness: static content-addressed GeoPulse content vs live pages (A1 flag)

A1 surfaced the canonical orphaning study. I **verified it against the arXiv abstract** (and correct A1's
relayed figures): Aturban, Nelson & Weigle (2015), *Quantifying Orphaned Annotations in Hypothes.is*
(arXiv:1512.06195), n=20,953 Hypothesis highlighted-text annotations on **live web pages**. **Verified
numbers:** **~22% already orphaned** (cannot re-attach to the live page); of those orphans only **~12%
recoverable via web archives → 88% stay orphaned**; and **53% of still-attached annotations are at-risk** if
the live page changes. *(A1's relay of "27%/61%/22%" does not match the paper's abstract — I cite the
source's own figures; flagged for A6's citation-sample check. Severity: LOW — the design conclusion is the
same either way: live-page anchoring is fragile and archive fallback recovers only a sliver.)*

**The load-bearing distinction for Pillar C — anchoring is fragile *because the substrate moves*, and
GeoPulse's substrate largely does not:**

| Substrate | Drift behavior | Anchoring robustness | What VCITE relies on |
|---|---|---|---|
| **GeoPulse OWN content** (case studies, modules, data interpretations — the primary annotation target per APCG §1) | **Content-addressed + versioned.** A passage only changes via an APCG *accepted revision* (F3.3), which is a governed, logged, deliberate event — never silent live mutation. | **High.** The text under a selection is stable between governed edits; `char_start/end` + `text_before/after` + `hash` resolve deterministically. The Hypothesis 22% orphaning is largely a *live-arbitrary-web* number; it does **not** transfer to versioned first-party content. | Exact/normalized match (verify.py strategy 1–2) succeeds; fuzzy is the rare fallback. |
| **External cited SOURCES** (the URLs a passage cites — gov reports, journalism) | **Uncontrolled live drift** — exactly the Hypothesis regime. | **Lower** — this is where the 22%/53% applies. | Composition of `hashdb` drift-detect → `verify.find_passage` relocate → on fail, `archive_url` snapshot, then revision proposal (F2). |

**Re-anchoring strategy (restating F2 against this distinction, with the orphaning study as the empirical
floor):**
1. **First-party passage (annotation target):** stable by construction. Re-anchoring is needed only after a
   *governed* accepted revision, handled by the F5 lineage pointer — not by fuzzy relocation at all. The
   orphaning risk is near-zero because there is no silent mutation. This is the **decisive reason the static
   prototype + content-addressed GeoPulse content is the right home for Pillar C** (BRIEF §0: handoff is a
   *static* prototype; production content is GeoPulse-controlled).
2. **External source drift (the at-risk 53% regime):** `hashdb.record_source` flags drift → `find_passage`
   on fresh text (exact→normalized→fuzzy@0.85); if found, update offsets/`fragment_url`; if fuzzy, queue
   human confirm; if **not found**, fall back to the **`archive_url` snapshot** (VCITE's L3 archival field
   already exists for exactly this — and unlike Hypothesis's 12% archive-recovery, VCITE captures the
   archive *at citation time*, so recovery is far better than post-hoc archive lookup).
3. **Never auto-rewrite** `text_exact`/`hash` (FROZEN) — a vanished passage becomes a revision proposal, and
   the original stays verifiable against its archive snapshot.

> **Net:** the orphaning study is a real risk **for the external-source axis** and is mitigated by
> capture-time `archive_url` + the drift→relocate→archive→propose chain. **For the first-party annotation
> target it is largely not applicable**, because content-addressed + governed-revision content does not drift
> silently — which is precisely why VCITE-over-GeoPulse-content is more robust than Hypothesis-over-live-web.
> The honest residual: a first-party passage *can* still be orphaned by an **un-governed** direct DB edit;
> the mitigation is process (all edits flow through APCG revisions, §4.5 immutable history), not code.

---

## F3 — Enrichment schema (spec-safe, additive) — THE CORE DELIVERABLE

### F3.0 — Additivity proof (BLOCKING — proven two ways)

**Claim:** all three participatory blocks below are additive and do **not** touch the FROZEN hash or
field model. **Proof:**

1. **Schema admits it without modification.** `vcite.schema.json` L169–204: `Enrichment` is an object with
   `"additionalProperties": true` (L203). Therefore *any* new key under `enrichment` (e.g. `discussion`,
   `revisions`, and new keys inside `verification`) **validates against the existing schema unchanged** — no
   schema edit, no spec version bump. ✅ Verified by reading the schema.
   - **Corollary (the trap):** the *top-level* object is `"additionalProperties": false` (L42). So you may
     **not** add a sibling top-level `discussion`. All participatory data MUST nest under `enrichment.*`.
     This is the one place "additive" is easy to get wrong; stated explicitly.
2. **Hash is structurally inert to enrichment.** SPEC §5.1 computes the digest over
   `pad(before) | exact | pad(after)` — *only* `target` segments. `enrichment` is not an input. Adding,
   mutating, or deleting any `enrichment.*` key cannot change `target.hash`. ✅ Verified against §5.1 +
   `hash.mjs`/§5.2 reference code (no enrichment reference anywhere in the hash path).
3. **Working-code precedent.** `enrich.py._merge_enrichment` (L208–219) already writes new namespaced
   sub-objects into `enrichment` while preserving others. `renderer.py` already *reads* `enrichment.*`
   defensively. So this is not a proposal against a static schema; it is **the same operation existing
   tools already perform**, extended to three new sub-objects.

**What this is NOT:** not a field removal, rename, retype, or semantic change to `vcite`/`source`/`target`/
`relation`/`captured_at`/`captured_by` (the FROZEN set, SPEC "FROZEN" §). Not a hash-algorithm change. Not a
new conformance level. **Conformance orthogonality:** L1/L2/L3 are determined by `target`/`source` fields
only (SPEC §8); `enrichment` "MUST NOT affect conformance determination" (SPEC §4.1, §7, Terminology). A
passage can be L1 *and* carry a full participatory layer, or L3 with none. The participatory blocks belong
to **no conformance level** — they are an orthogonal overlay, exactly as `enrichment.scite`/`strain` are.

### F3.1 — `enrichment.validation` (NEW key — the participatory assurance axis; canonical shape, from orchestrator D1)

**Decision D1 (orchestrator, authoritative; A5 confirms it is correct):** the assurance/depth model gets its
**own new key `enrichment.validation`** — it is NOT placed under `enrichment.verification`. Rationale,
verified against code: `enrichment.verification` is the existing **machine hash-integrity axis** ("built
right" — byte-exact), read by `renderer.py:387` and asserted across `tools/tests/test_renderer_enrichment.py`
(5 sites) + `tools/tests/test_enrich.py`. Overloading that key with participatory `depth`/`contributions[]`
would collide with the frozen badge logic and those assertions. The new key is **clean**: a triangulated
negative-claim check (`grep` across `tools/`, `implementations/`, `schema/`) found **zero** existing
references to `enrichment.validation` — no collision. **Mnemonic:** `verification` = *built right*
(machine, byte-exact, weight 0); `validation` = *right thing* (community-assured, the BRIEF §3 depth model).

```jsonc
"enrichment": {
  // ── UNTOUCHED machine axis (existing; weight 0; reserved by D1) ──
  "verification": { "status": "verified", "internal_hash_valid": true, /* …enrich.py keys… */ },

  // ── NEW participatory axis (canonical A5 shape; A2/A3 align to these names) ──
  "validation": {
    "source_of_validation": ["community_testimony", "peer_reviewed"],  // APCG §4.3 — the badge "who/what" axis (Pillar B)
    "depth": 1.21,                 // Σ weight(contribution) over HUMAN contributions only; STARTS AT 0 (BRIEF §3)
    "depth_tier": {                // the badge's "+ breakdown by tier" (Pillar B); the per-tier sub-sums of depth
      "reputation_bearing": 1.0,   //   up to 1.0 each (flat 1.0 until reputation lands; reputation-scaled after)
      "pseudonymous":       0.2,   //   ≈0.1 each × 2
      "anonymous":          0.01,  //   ≈0.01 each
      "ai":                 0.0    //   ALWAYS 0 — shown for transparency, NEVER summed into depth
    },
    "intensity": 0.42,             // 0–1 normalized depth → Pillar-A overlay opacity (A1; ALWAYS paired w/ badge + text/pattern cue, never colour alone — WCAG 1.4.1)
    "contributions": [             // append-only; each is one HUMAN validation event (the summed set)
      {
        "tier": "reputation_bearing",   // {anonymous|pseudonymous|reputation_bearing} → maps to weight (A3 owns tier→weight)
        "weight": 1.0,                   // assurance-tier weight at time of contribution
        "at": "2026-05-20T09:14:00Z",
        "by_passage_pseudonym": "SteadyLantern"  // PER-PASSAGE display handle ONLY — never relinks across passages (F4)
      }
    ],
    "last_validated": "2026-05-20T09:14:00Z"   // most-recent contribution timestamp (feeds staleness/age views)
  }
}
```

- **AI-at-0 is structural, not just policy (pre-assessment #5, preserved across the rename):** `depth =
  Σ contributions[].weight`, and AI/tool signals are written to the *separate* `enrichment.verification`
  object — there is **no field inside `validation.contributions[]` for an AI vote to land in**. A buggy or
  malicious code path still yields AI weight 0 because the slot does not exist. `depth_tier.ai` is present
  only for transparent display and is never added to `depth`. Mirrors APCG §6.2 ("AI must never assign final
  source authority").
- **`by_passage_pseudonym` is a per-passage projection** computed by the APCG service per `citation.id`; it
  carries no public key, no signature, and no cross-passage linkage (F4.4 / BRIEF §2.1 hard requirement /
  APCG §3.6 GDPR erasure). The audit-grade signature stays in the APCG write-model, never in portable
  `enrichment`.
- **Conformance:** orthogonal (no L1/L2/L3 level). **Source of truth:** A2 owns the depth math + weight-ladder
  calibration and the depth↔confidence reconciliation (open Q); A3 owns the tier→weight map +
  `by_passage_pseudonym` derivation; **A5 owns these canonical field names + the additivity guarantee** —
  A2 and A3 align to the names above (D1).

### F3.2 — `enrichment.discussion` (per-passage forum; from A3)

```jsonc
"enrichment": {
  "discussion": {
    "thread_id": "apcg:thread:vcite-a3f8c2d1",   // 1:1 with citation.id (the F1 anchor)
    "comment_count": 3,
    "open_proposals": 1,                          // count of pending revision proposals (links to F3.3)
    "status": "under_review",                     // {draft|under_review|verified} mirrors APCG §5.1 three-tier
    "comments": [                                 // append-only; pseudonymous; NO relinkable identity
      {
        "id": "apcg:cmt:0x4b…",
        "by_passage_pseudonym": "QuietBridge",    // SAME unlinkability vocab as validation.contributions[] (F4); per-passage only
        "role_label": "Community Reviewer",       // APCG §5.5 role-label attribution (pseudonym opt-in)
        "evidence_type": "lived_experience",      // APCG §7.2 first-class evidence type
        "body": "This processing-time figure is from the old intake system…",
        "at": "2026-05-19T22:03:00Z",
        "bridging_note": null                     // OPTIONAL: Pol.is-style cross-cluster agreement flag (APCG §4.1)
      }
    ]
  }
}
```

- **Read-model only.** `enrichment.discussion` is a **projection** of the APCG thread for rendering — it is
  NOT where comments are authored or stored canonically (that is the APCG MongoDB write-model, §3.5). The
  projection carries display handles + bodies + evidence types; it deliberately omits public keys,
  signatures, IPs, and any cross-passage identity (F4 / APCG §3.1, §3.6). A1's drawer renders from this.
- **Why a count + recent-N rather than the full thread:** portable VCITE JSON should not balloon with an
  entire forum; the projection carries a bounded recent window + counts; "load full thread" calls the APCG
  read-only API live (F4). Keeps the citation object portable (SPEC P5) and GDPR-erasure-friendly.

### F3.3 — `enrichment.revisions` (proposed/accepted history + diffs; from A3)

```jsonc
"enrichment": {
  "revisions": {
    "proposed": [                                 // pending edits awaiting sociocratic consent (APCG §4.4)
      {
        "id": "apcg:rev:0x71…",
        "proposes": "text_correction",            // {text_correction|context_update|source_swap|temporal_tag}
        "rationale_tag": "outdated_figure",       // APCG §5.5 tagged reason
        "diff": { "from": "120 days", "to": "45 days" },   // human-readable diff of the CLAIM TEXT in the citing doc
        "evidence": [{ "kind": "url", "ref": "https://…", "note": "2026 intake report" }],
        "proposed_by": "SteadyLantern",           // per-passage pseudonym (same F4 unlinkability rule as by_passage_pseudonym)
        "at": "2026-05-21T11:00:00Z",
        "review_window_closes": "2026-05-24T11:00:00Z",     // 72h standard (APCG §4.4)
        "objections": []                          // sustained objection → stays in 72h cooling (APCG §4.4)
      }
    ],
    "accepted": [                                 // immutable accepted-revision history (the dropdown in Pillar C)
      {
        "id": "apcg:rev:0x55…",
        "applied_at": "2026-04-30T10:00:00Z",
        "summary": "Updated April 2026: previously 'gang database active'; corrected to 'disbanded 2020' [source].",
        "supersedes_vcite_id": "vcite-a3f8c2d1",  // F5 lineage: the PRIOR citation id this revision replaced
        "result_vcite_id": "vcite-7c2e9b04",      // the NEW hash-derived id after the wording change
        "decided_by": "sociocratic_consent"
      }
    ]
  }
}
```

- **Spec-safety is sharpest here.** An *accepted* text revision changes the passage wording → a **new hash**
  → a **new `id`** (F1). So `enrichment.revisions.accepted[]` records a **lineage between two citation
  objects** (`supersedes_vcite_id` → `result_vcite_id`), it does **not** mutate `text_exact`/`hash` of an
  existing object (that would violate FROZEN §4/§5). The old object remains verifiable against its
  `archive_url`; the new object is what the live shell displays. This is the F5 re-anchoring story made
  concrete. **Immutability matches APCG §4.5 "transparent edit history… logged publicly and immutably."**
- **Proposed revisions are inert w.r.t. the hash** — they live entirely in `enrichment`, describe a *future*
  edit, and only on acceptance does a *new* citation object get minted (by the enhance/selection path).

### F3.4 — Field-name summary (what A5 settled on)

| Sub-object | Keys | Owner of semantics | Conformance |
|---|---|---|---|
| `enrichment.verification` *(existing — RESERVED, untouched)* | `status`, `internal_hash_valid`, `source_hash_valid`, `match_type`, … | machine axis (enrich.py) | orthogonal |
| `enrichment.validation` *(NEW — D1)* | `source_of_validation`, `depth`, `depth_tier`, `intensity`, `contributions[]{tier,weight,at,by_passage_pseudonym}`, `last_validated` | A5 shape; A2 calibration | orthogonal |
| `enrichment.discussion` *(NEW)* | `thread_id`, `comment_count`, `open_proposals`, `status`, `comments[]` | A5 shape; A3 semantics | orthogonal |
| `enrichment.revisions` *(NEW)* | `proposed[]`, `accepted[]` (with `supersedes_vcite_id`/`result_vcite_id` lineage) | A5 shape; A3 semantics | orthogonal |

All NEW keys: additive (schema `additionalProperties:true`), hash-inert (not a `target` segment), and
stripped cleanly by a renderer that wants the bare conformant object (SPEC §7: "MUST be able to strip
`enrichment`"). `verification` is left exactly as the existing tools wrote it (D1).

---

## F4 — Architecture: APCG microservice ↔ VCITE enrichment ↔ renderer

### F4.1 — The two-model split (write-model vs read-model)

APCG §3.5 already mandates a **separate microservice** (MongoDB `apcg`, no shared auth, per-action ECDSA
signatures). The spine's insight: **VCITE enrichment is the *public read-model*; the APCG service is the
*private write-model*.** They meet at exactly one place APCG already specifies — the **read-only API**
(§3.5: "Main app consumes governance outputs via read-only API returning only content IDs, confidence
scores, pseudonyms, and decision outcomes").

```
  WRITE PATH (private)                          READ PATH (public, portable)
  ────────────────────                          ────────────────────────────
  reader selects passage                        renderer.py reads citation.enrichment.*
    → client builds target + hash + id            (validation, discussion, revisions)
    → POST signed contribution ─────────┐         ▲
  APCG service (MongoDB `apcg`)         │         │ projection job ("publisher")
    • keypairs, pseudonym↔key map       │         │  reads APCG read-only API by citation.id,
    • full thread, all signatures       │         │  writes bounded read-model into enrichment.*
    • assurance tiers, Sybil controls   │         │  via enrich.py._merge_enrichment (additive)
    • sociocratic consent state         └────────►│
    • right-to-erasure (GDPR §3.6)                │
        ▲                                          ▼
        │ depth-0 AI signals (advisory)      GeoPulse-branded shell (A1) renders badges/overlay/threads
        └─ enrich.py / verify.py (weight 0)
```

- **What crosses the boundary into `enrichment` (public):** per-passage pseudonyms, comment bodies, evidence
  types, diffs, accepted-revision summaries, aggregate `validation.depth` + `depth_tier`, decision outcomes.
  All of it is, by APCG §4.5, *already meant to be public + immutable*.
- **What NEVER crosses (stays in APCG):** public keys, raw signatures, the pseudonym↔key map, IP-anything
  (there is none — G2), assurance-tier *evidence*, and **any value that re-links a pseudonym across
  passages**. The per-passage `by_passage_pseudonym` is a *projection* the service computes per
  `citation.id`; the service can rotate/scope it so "SteadyLantern" on passage A and on passage B need not be
  the same surface string (F4.4). This is what makes per-passage unlinkability (BRIEF §2.1, hard requirement)
  *enforceable at the boundary* rather than hoped-for.

### F4.2 — The read-only API boundary (concrete shape)

Extends APCG §3.5's read-only API; keyed by `citation.id` (the F1 anchor):

| Endpoint (read-only) | Returns | Consumed by |
|---|---|---|
| `GET /apcg/v1/passage/{vcite_id}/validation` | `{source_of_validation, depth, depth_tier, intensity, contributions[], last_validated}` | publisher → `enrichment.validation`; live re-fetch on overlay toggle |
| `GET /apcg/v1/passage/{vcite_id}/discussion?recent=N` | bounded thread projection (handles, bodies, evidence_type, counts) | publisher → `enrichment.discussion`; "load full thread" live |
| `GET /apcg/v1/passage/{vcite_id}/revisions` | `{proposed[], accepted[]}` | publisher → `enrichment.revisions` |
| `POST /apcg/v1/passage/{vcite_id}/contribution` *(write; signed)* | accepts a signed validation/comment/proposal | A3 client only — **not** part of the read boundary |

The **publisher** is the only component that both calls the APCG read API *and* writes VCITE enrichment. It
runs server-side (so the static prototype can ship a *snapshot* of enrichment baked into the JSON-LD, and
the live GeoPulse build wires the publisher to the running service). This keeps `renderer.py` blissfully
unaware of APCG: it only ever sees `enrichment.*` already-projected data — exactly what it reads today.

### F4.3 — Renderer consumption (what A1 extends; minimal-diff)

`renderer.py` already has the exact extension seam — and crucially, the existing `_verification_badge`
(L398) is left **untouched** (D1); the participatory badge is a *new sibling* helper reading the *new* key:
- **Validation badge (NEW helper, parallel to `_verification_badge`):** a new `_validation_badge(vcite_obj)`
  reads `enrichment.get("validation")` (defensive, like the existing readers) and renders `depth` +
  `depth_tier` breakdown + `source_of_validation` (Pillar B). It does **not** modify `_verification_badge`,
  so the 41 frozen verification tests are unaffected (D1). A2 owns this helper's content.
- **Overlay intensity:** a new `_validation_overlay_intensity(vcite_obj)` reads `validation.intensity` →
  CSS opacity var, **always paired with the badge + a text/pattern cue** (BRIEF Pillar A; WCAG 2.1 SC 1.4.1
  use-of-colour). Faint = depth 0, solid = high.
- **Threads:** a new `_discussion_block(vcite_obj)` mirrors `_enrichment_detail_block` (L507) — same
  `enrichment.get("discussion")` defensive read, renders the drawer's comment list + "open proposals" +
  revision-history dropdown from `enrichment.revisions.accepted[]`. New CSS classes follow the existing
  `.vcite-verify--{…}` convention (e.g. `.vcite-validation--{0..4}` for depth tiers, `.vcite-thread`) — and
  stay distinct from the `.vcite-verify--*` machine-axis classes to keep the two axes visually separable.
- **Toggle overlay:** Pillar A's on/off is a body-level class (`.vcite-validation-on`) gating the opacity
  rule; off = the un-enhanced reading experience. A1 owns the CSS/JS; A5's contract is only that intensity
  binds to `validation.intensity` and never to colour alone.

> **Reuse verdict:** the renderer needs *additions* (new helper functions + CSS classes following an
> existing naming convention), **zero rewrites**, and **zero changes** to how it reads `enrichment`. ✅

### F4.4 — AI strictly at depth-0 (structural, not just policy)

Three independent guarantees, each grounded — and D1's key split makes #1 *stronger*:
1. **Weight 0 by construction (F3.1):** AI/tool signals live in a **different key entirely**
   (`enrichment.verification.status`/`match_*`); human validations live in `enrichment.validation.
   contributions[]`; `depth = Σ validation.contributions[].weight`. AI events are never appended to
   `validation.contributions[]` — there is no field for an AI vote to land in, *even if code is buggy*, and
   the two axes don't even share a sub-object. (Pre-assessment #5, realized + hardened by D1.) Mirrors APCG
   §6.2 "AI must never assign final source authority."
2. **Advisory sequencing (APCG §6.1):** AI analysis is shown to a human reviewer *only after* they submit
   their independent assessment (anti-automation-bias). The publisher therefore writes AI signals to
   `verification.status`, and the client gates their display behind the human's own submission.
3. **Framing suppressed on testimony (APCG §6.3, §5.2):** `enrich.py`'s strain/lexical signals MUST be
   suppressed for `evidence_type: lived_experience` comments — A2/A4 enforce; A5 notes the strain block
   already carries `"Lexical signal only — does not certify claim validity"` (renderer L501–503), the right
   epistemic disclaimer to reuse.

### F4.5 — Staleness (hashdb → APCG re-review trigger; G3 / APCG §5.3)

The F2 drift pipeline *is* the staleness mechanism. Mapping to APCG §5.3 triggers:
- **Source-level** (URL changed/404/Q-degrade): `hashdb.record_source` `is_drift=True` → publisher sets
  `enrichment.verification.status="source-drift"` and POSTs an APCG "flag for re-review" on each affected
  `citation.id`. Target: within 72h (G3) via the staleness cron.
- **Calendar-level** (`temporalScope` expired): APCG-side timer; writes a re-review flag the publisher
  surfaces as a badge state. (VCITE has no temporal-scope field — this lives in APCG, projected as a
  status, not a new VCITE field. Correctly service-side.)
- **External-change** (court ruling/restructure): a Steward action in APCG → forced re-review → may spawn a
  revision proposal (F3.3). No VCITE change until a *new* object is minted on acceptance.

---

## F5 — Thread continuity across an accepted text revision (resolves F1a)

The hard case: a passage's *wording* legitimately changes (source corrected, claim updated). New wording →
new hash → new `id`. How does the thread/validation survive? **≥2 options, with tradeoffs:**

- **Option F5-A — Lineage pointer (RECOMMENDED).** Mint the new citation object (new `id`); record
  `accepted[] = {supersedes_vcite_id: OLD, result_vcite_id: NEW}` (F3.3). APCG migrates the thread to the
  new `id` on acceptance and stamps the carry-over. *Tradeoff:* the join key changes, so the publisher must
  follow the lineage chain to assemble full history; but each object stays individually hash-verifiable and
  immutable (honors FROZEN + APCG §4.5 immutable history). The depth does **not** silently carry over —
  validations were of the *old* wording; APCG decides (governance question) whether to reset depth to 0 or
  carry a discounted depth. **Recommended because it preserves cryptographic integrity of both versions.**
- **Option F5-B — Stable surrogate anchor.** Give each passage a content-independent `anchor_id` (random
  UUID) stored in `enrichment` and in APCG, decoupled from the hash-derived `id`; the thread keys on
  `anchor_id`, so wording changes don't move the join key. *Tradeoff:* simpler thread continuity, but adds a
  second identifier with its own lifecycle, and a portable VCITE object now carries an opaque UUID that
  means nothing to a non-GeoPulse consumer (mild SPEC P5 portability smell). Also weakens the "the id *is*
  the fingerprint" property that makes VCITE legible.

**Recommendation: F5-A.** It keeps VCITE's "id ⇐ hash" invariant, keeps both wordings verifiable, and puts
the (genuinely governance-shaped) "does depth carry over?" decision where it belongs — in APCG, not baked
into the data model. F5-B is the fallback if GeoPulse finds lineage-chain assembly too costly at scale.

---

## F6 — Prior art: this spine is COMPLEMENTARY to an existing GeoPulse integration (not a rebuild)

⚠️ **Material discovery (triangulated):** GeoPulse already has `docs/design/VCITE_APCG_INTEGRATION.md`
(2026-04-22, 186 lines) **plus** a `PARTICIPATORY_GOVERNANCE_SPEC.md` technical spec. I read the integration
doc in full. It wires VCITE into APCG at **a different granularity than my charge**, and the two must be
explicitly positioned or they will look duplicative to the GeoPulse reviewer (BRIEF §8 "don't reinvent").

| | **Existing doc (VCITE_APCG_INTEGRATION.md)** | **This spine (A5, reader-selection layer)** |
|---|---|---|
| Granularity | Whole **case-study / compound-claim decomposition** (AI splits author prose into atomic claims via `decompose-claims.mjs`) | **Reader-selected arbitrary passage** in the rendered shell (Pillar C) |
| Who creates the VCITE object | `autoclimb` tool, `captured_by:"model"`/`"tool"` | The **reader's browser selection**, `captured_by:"author"` |
| Content-ID | `contentId: caseStudy:{file}:{line}` | `citation.id = vcite-<hash8>` (F1) — a finer sibling key |
| APCG surface fed | `ContentScore` 5-signal model (spec §3.3) | same APCG service, same read-only API, **new per-passage endpoints** (F4.2) |
| Status | Phase-1 editorial UI built; community UI deferred to APCG deploy | **This engagement's deliverable** |

**The bridge is already named in their doc:** §4 Phase 3 item 2 — *"Reviewer-contributed VCITE: community
members can add `{captured_by:"author"}` evidence for unsupported claims, not just accept/reject AI's."* That
is *exactly* my Pillar C reader-selection layer. So A5 is the realization of a future phase the GeoPulse team
already anticipated — I should **cite it as the parent design and slot beneath it**, not propose a parallel
universe. **Confirmations from their doc I reuse rather than re-derive:**
- Anti-automation-bias sequencing is a **hard API contract** there (`GET /apcg/content/:id/ai-analysis` →
  `403 REVIEWER_ASSESSMENT_REQUIRED`, spec §7.3), not just a policy. My F4.4 should reference that contract.
- Staleness via re-hashing `target.hash` on re-crawl (their Phase-2 item 3) == my F2/F4.5. ✅ Same design,
  independently reached.
- `captured_at` → `ageStaleness` signal (15%); accuracy = `supportedCount/totalCount`. These feed APCG's
  *confidence* score — which is **distinct from** the BRIEF's *assurance-weighted depth* (see ⚠️ tension below).

> ⚠️ **Tension I must flag (anti-sycophancy, MODERATE — two scoring systems):** APCG's `ContentScore`
> (5 weighted signals → Draft/Under-Review/Verified at ≥70%, includes 25% AI source-quality + 15% age
> decay) is **not the same** as the BRIEF §3 *assurance-weighted depth* (Σ human weights, AI=0, starts at 0).
> The badge (Pillar B) is specified by the BRIEF to show **depth**; APCG governance uses **confidence**.
> These must not be silently merged. My resolution: `enrichment.validation.depth` (D1's new key) carries the
> BRIEF's depth model (the badge); APCG `ContentScore.confidence` is the broader governance tier (the
> Draft/Under-Review/Verified label, projected as `enrichment.discussion.status`). They are *related views*
> (depth is one input to reviewActivity), not one number. **A2 owns reconciling depth↔confidence; I flag it
> as a real, unresolved modeling decision, not a settled fact.**

---

## F7 — Build sequence (Tier 0 → up, aligned to APCG bootstrap §4.2) + REUSE MAP

### Build sequence

| Tier | Builds | Depends on | APCG bootstrap alignment |
|---|---|---|---|
| **T0 — Static prototype (THIS engagement)** | GeoPulse-skinned `renderer.py` output over a sample doc; enrichment **baked in** (snapshot JSON-LD, no live service); validation overlay toggle; drawer with mock thread/depth/revisions | renderer.py + templates; F3 shapes; A1 shell | Pre-bootstrap (handoff artifact) |
| **T1 — Selection→target client** | Browser selection → `text_exact`/`before`/`after`/offsets/hash/`id`; client builds the same object `enhance.py` builds for docs | `hash.mjs` (✅ browser-ready), `fragment_url` logic ported to JS | — |
| **T2 — APCG read-only projection** | "Publisher" reads APCG read API by `citation.id`, writes `enrichment.{verification,discussion,revisions}` via `_merge_enrichment` pattern | APCG service live; F4.2 endpoints | "Editorial Stewardship" (mo 1-6): core team seeds depth |
| **T3 — Write path (signed contributions)** | POST signed validation/comment/proposal; per-passage pseudonym derivation (reuse APCG Web Crypto keypair, §3.2) | APCG write API; A3 identity model | "Supervised Elections" (mo 6-12) |
| **T4 — Re-anchoring + staleness cron** | `hashdb.record_source` drift → `verify.find_passage` relocate → status/revision-proposal (F2) | hashdb.py, verify.py (both ✅ exist) | §5.3 / G3 72h |
| **T5 — Forward-compat** | reputation scaling modulates within-tier weight of `reputation_bearing` (BRIEF §3 forward-compat); nothing else changes | GeoPulse reputation system | "Rotation Enforcement" (yr 2+) |

### REUSE MAP (concrete: reused vs built vs post-handoff)

| Capability | Existing VCITE tool (reuse) | Existing GeoPulse/APCG component (reuse) | NEW work (this engagement) | GeoPulse post-handoff |
|---|---|---|---|---|
| Passage fingerprint | `compute_hash` / `hash.mjs` ✅ (browser+node identical) | — | — | — |
| Doc-batch selection→target | `enhance.py._build_vcite_object` ✅ | — | switch live path to **hash-derived id** + emit `char_start/end` | — |
| Live selection→target | `fragment_url.py` logic | APCG Web Crypto context (`crypto.subtle`, §3.2) | **JS selection handler** (T1) | productionize in React |
| Re-anchoring engine | `verify.find_passage` (3-strategy fuzzy) ✅ | — | compose with drift (T4) | passage-scoped drift index (F2a) |
| Source-drift signal | `hashdb.record_source`/`drift_events` ✅ | `scripts/autoclimb/` (audit-sources, climb-sources) ✅ | wire cron (T4) | unify with autoclimb Q-score |
| Enrichment write (additive) | `enrich.py._merge_enrichment` ✅ | — | **publisher** uses same pattern (T2) | — |
| Badge/overlay/thread render | `renderer.py` (`_verification_badge`, `_enrichment_detail_block`, `.vcite-verify--*`) ✅ | DESIGN_SYSTEM tokens (`trust-verified/community/pending/official`, Fraunces/Lexend/Plex) ✅ | A1 helpers: `_validation_overlay_intensity`, `_discussion_block`, GeoPulse re-skin | WCAG/screenshot gate in GeoPulse |
| Governance score | `captured_at`, `target.hash` feed signals ✅ | APCG `ContentScore` 5-signal model + §3.3 spec ✅ | depth↔confidence reconciliation (A2) | reputation scaling (T5) |
| AI source-checking | `verify.py`, `enrich.py` (weight 0) ✅ | `autoclimb` Q0-Q8 ✅ | keep AI out of `contributions[]` (F3.1) | — |
| Identity / pseudonyms / Sybil | — | APCG §3.2–3.4 (Web Crypto, vouching, token budgets) ✅ | per-passage display projection (F4.4) | full reputation system |
| Anti-bias sequencing | — | APCG spec §7.3 `403 REVIEWER_ASSESSMENT_REQUIRED` ✅ | client gates AI display | — |
| Decomposition substrate (sibling layer) | — | `decompose-claims.mjs` + VCITE_APCG_INTEGRATION.md ✅ | position A5 beneath it (F6) | unify content-ID schemes |

**Headline:** the spine is **mostly assembly, not invention.** Every cryptographic, rendering,
re-anchoring, and additive-write primitive already exists and was read line-by-line. The genuinely NEW code
is: (1) a browser selection→target handler, (2) the APCG-read→enrichment publisher, (3) renderer additions
following an existing convention, (4) the drift→re-anchor cron composition. Identity/Sybil/governance is
entirely APCG's existing design.

---

## F8 — Where participatory data lives: options + tradeoffs (the decision, BRIEF §5.5)

Three coherent options. Each cited to the constraints it satisfies/violates.

### Option 1 — VCITE-enrichment-primary (everything in `enrichment.*`)
Comments, signatures, depth, revisions all authored and stored in the citation object's `enrichment`.
- **For:** maximally portable (SPEC P5); one artifact; trivially exportable (APCG §9 data sovereignty); no
  service needed for the static prototype.
- **Against (disqualifying):** breaks **per-passage unlinkability** (BRIEF §2.1, hard req) and **GDPR
  right-to-erasure** (APCG §3.6) — a portable JSON that embeds signatures + a stable pseudonym *is* a
  re-linkable identity graph the moment it's exported; you cannot "delete the pseudonym↔key map" if the map
  is the file. Also violates APCG §3.5 separation-of-concerns and G2 (the object becomes a PII carrier).
  Conflicts with append-only signed records living in a service. ✗

### Option 2 — APCG-service-only (nothing in `enrichment`)
All participatory data in the APCG MongoDB; `renderer.py` calls the service live for everything.
- **For:** cleanest identity isolation (APCG §3.5, G7); erasure trivial (delete from one store); no PII ever
  in portable VCITE.
- **Against:** the citation object is no longer self-describing — a VCITE object exported to a journalist
  (their Phase-3 item 3) carries *no* validation context; the "portable evidence chain" value evaporates.
  The static prototype (this engagement's deliverable) **cannot render** without a live service. Couples
  `renderer.py` to APCG, violating the clean seam it has today. Loses VCITE's P4 service-independence as a
  *display* property. ✗ for the prototype; partial for production.

### Option 3 — HYBRID: enrichment = public read-model, APCG = private write-model (RECOMMENDED)
Authoring + identity-linkable state live in APCG; a **bounded, de-identified projection** is published into
`enrichment.{verification,discussion,revisions}` by the publisher (F4.1). The portable object carries
*display handles + bodies + aggregates + immutable accepted-revision summaries* — never keys, signatures, or
cross-passage linkage.
- **For:**
  - Satisfies **per-passage unlinkability** (F4.4: handle is a per-`citation.id` projection, service can
    scope it) and **GDPR erasure** (APCG §3.6: delete the map in the service; re-publish the projection
    with the handle anonymized → `enrichment` updates additively). ✅
  - Preserves **portability** (SPEC P5) and **the "verification is the product" value** (their Phase-3
    item 1) — an exported object still shows depth, the thread summary, and revision history.
  - Keeps **`renderer.py` decoupled** (reads `enrichment.*` only, as today) and the **static prototype
    renders from a snapshot** with no service. ✅ (decisive for this engagement's deliverable)
  - Matches APCG §3.5 read-only API verbatim (it already returns "content IDs, confidence scores,
    pseudonyms, decision outcomes" — that *is* the projection) and §9 data-sovereignty exports (the
    projection *is* the weekly JSON export shape).
  - Keeps AI at weight 0 structurally (F3.1/F4.4).
- **Against (honest):** dual storage → a **projection-staleness window** (the `enrichment` snapshot lags the
  live thread until the next publish; mitigated by "load full thread" live calls for hot passages, and by
  re-publishing on write). Requires the **publisher** component (new, but small — it is `_merge_enrichment`
  + N read-API calls). Two representations of "the thread" must be kept consistent (the service is the
  source of truth; `enrichment` is a cache — standard read-model discipline).

**RECOMMENDATION: Option 3 (hybrid).** It is the only option that simultaneously honors the hard
unlinkability requirement, GDPR erasure, VCITE portability, the static-prototype constraint, and the
existing APCG service-separation design — and it is *already the shape APCG's read-only API + data-
sovereignty exports describe*, so it is the lowest-novelty path. The enrichment projection is the **public
read-model**; the APCG service is the **private, signed, erasable write-model**. This was my a-priori lean
(pre-assessment #4) and survived reading APCG §3.5/§3.6 and the prior integration doc — stated as a
prediction-then-confirmation so the agreement carries weight rather than looking like anchoring.

---

## Open questions (for orchestrator / GeoPulse handoff)

1. 🔎 **depth vs confidence reconciliation (F6 tension, → A2).** Does the Pillar-B badge show *only* the
   BRIEF's assurance-weighted depth, or depth *and* APCG's `ContentScore` tier? My read: badge = depth;
   `discussion.status` = APCG tier. Needs A2 ratification — this is the single biggest unresolved modeling
   decision and I have **not** silently merged the two.
2. 🔎 **`id` collision policy (F1).** 8 hex = 32 bits. Per-document fine; across a whole site the publisher
   must key on (full hash) or (id + doc) to avoid cross-document `id` collisions. Confirm the join key with
   the existing `contentId: caseStudy:{file}:{line}` scheme (F6) — likely `{contentId}#{vcite_id}`.
3. 🔎 **Depth carry-over on accepted revision (F5).** Reset to 0, or carry discounted? Genuinely a
   governance choice (APCG), not a data-model one. Flagged to the community board (APCG §10 open Q-style).
4. 🔎 **Offset canonicalizer agreement (F1).** Client selection offsets and server `source_fetch.html_to_text`
   must use the *same* plain-text projection or `char_start/end` won't round-trip. A1+A5 must pin one.
5. 🔎 **Projection-staleness SLA (F8).** How fresh must `enrichment.discussion` be? Re-publish-on-write is
   simplest; a TTL + live "load full thread" is cheaper. GeoPulse perf call, post-handoff.

## Independent pre-assessment scorecard (honesty check)

| Pre-assessment prediction | Outcome after reading all sources |
|---|---|
| #1 additivity needs `enrichment` nesting, not top-level | ✅ Confirmed (schema L42 vs L203); became F3.0 |
| #2 `enhance.py` lacks offsets | ✅ Confirmed (L61–65); became F1 step 3 + reuse-map "NEW" |
| #3 drift is doc-level; needs verify.py to relocate | ✅ Confirmed (hashdb L211 vs verify L104); became F2 |
| #4 hybrid data-locality (lean) | ✅ Confirmed against APCG §3.5/§3.6 + prior doc; became F8 rec |
| #5 AI-at-0 should be structural | ✅ Realized as F3.1/F4.4 — **hardened** by orchestrator D1: AI/human axes are now *different keys* (`verification` vs `validation`), not just different sub-fields, so there is provably no slot for an AI vote |

Nothing in the pre-assessment was contradicted by the sources; one item (#4) was a lean that hardened into a
recommendation. No manufactured problems; the two real frictions (depth↔confidence, offsets) are flagged at
MODERATE, capped per anti-sycophancy 2nd-order.

**Reconciliations after the pre-assessment (post-peer / orchestrator inputs):**
- **Orchestrator D1 (schema keys):** moved the participatory axis OUT of `enrichment.verification` into a
  NEW `enrichment.validation` key (canonical shape in F3.1). I independently *verified D1 is correct* —
  `enrichment.verification` is read by `renderer.py:387` + asserted in `test_renderer_enrichment.py`/
  `test_enrich.py` (would have collided), and `enrichment.validation` is grep-confirmed unused (clean). This
  is a *better* design than my original F3.1 and strengthens the AI-at-0 guarantee. Field names propagated
  document-wide; `verification` left untouched.
- **A1 anchoring flag (F2b added):** verified the orphaning study (arXiv:1512.06195) against its abstract;
  found A1's relayed figures ("27%/61%/22%") do not match the paper (~22%/53%/88%-of-orphans) and cited the
  source's own numbers, flagging the discrepancy for A6 (LOW). Conclusion unchanged: live-page anchoring is
  fragile (mitigated by capture-time `archive_url` + drift→relocate→propose); first-party content-addressed
  GeoPulse content is robust because it does not drift silently.

---

## Sources

Tiers: **T5** foundational/standards-track · **T4** peer-reviewed/official spec · **T3** primary project
design doc · **T2** reference implementation/code · **T1** reference UX.

1. **VCITE Specification 0.1-STABLE** — `/home/cgraziul/vcite/SPEC.md` (§4 data model, §5 hash FROZEN, §7
   integration "MUST be able to strip enrichment", §8 conformance). **T4** (project normative spec). Read in
   full; load-bearing for every additivity + hash-inertness claim.
2. **VCITE JSON Schema** — `/home/cgraziul/vcite/schema/vcite.schema.json` (`Enrichment` `additionalProperties:true`
   L203; top-level `additionalProperties:false` L42; Target `char_start/end` L118–127). **T2**. The mechanical
   proof of additivity.
3. **VCITE reference code** — `tools/{enhance,verify,hashdb,enrich,renderer,fragment_url}.py` +
   `implementations/javascript/src/hash.mjs`. **T2**. Verified: re-anchoring engine (`verify.find_passage`),
   additive-write (`enrich._merge_enrichment`), browser+node hash parity (`hash.mjs`).
4. **APCG Participatory Governance Design** — `/home/cgraziul/GeoPulse/docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md`
   (§3.5 service separation/read-only API, §3.6 GDPR erasure, §4.3 source authority, §4.4 sociocratic consent,
   §5.1 ContentScore, §5.5 revisions, §6 AI-in-the-loop, §9 data sovereignty). **T3**. The write-model half of
   the spine.
5. **VCITE↔APCG Integration (prior art)** — `/home/cgraziul/GeoPulse/docs/design/VCITE_APCG_INTEGRATION.md`
   (§3 anti-bias `403 REVIEWER_ASSESSMENT_REQUIRED`, §4 phases incl. Phase-3 reader-contributed VCITE, §5
   contradictions-checked). **T3**. Establishes A5 as the realization of an anticipated phase, not a rebuild.
6. **GeoPulse Design System** — `/home/cgraziul/GeoPulse/docs/standards/DESIGN_SYSTEM.md` (trust tokens
   `trust-verified #2D5943`/`community #2E7D96`/`pending #D4A15B`/`official #1A3A52`; Fraunces/Lexend/Plex).
   **T3**. The badge/overlay palette — must pair with non-colour cues (WCAG SC 1.4.1).
7. **W3C Web Annotation Data Model** — https://www.w3.org/TR/annotation-model/ (TextQuoteSelector fields
   `exact`/`prefix`/`suffix`; TextPositionSelector fields `start`/`end`; selector composition via §4.2.8
   RangeSelector + §4.2.9 `refinedBy`). **T5** (W3C Recommendation). ✅ **Verified against the live Rec
   2026-06-01:** VCITE's `text_exact`/`text_before`/`text_after` map to TextQuoteSelector
   `exact`/`prefix`/`suffix` (VCITE extends this per SPEC P6); `char_start`/`char_end` map to
   TextPositionSelector `start`/`end`; the Rec explicitly supports combining both selectors for one segment
   — exactly the F1 selection→target pattern.
8. **WICG Text Fragments** — https://wicg.github.io/scroll-to-text-fragment/ (`#:~:text=[prefix-,]start[,end][,-suffix]`).
   **T5** (WICG draft; multi-browser). Grounds `fragment_url.py` + client-side deep-link generation.
9. **WCAG 2.1** — https://www.w3.org/TR/WCAG21/ (SC 1.4.1 Use of Color, 1.4.3 Contrast). **T5**
   (W3C Rec). The validation overlay MUST pair intensity with badge + text/pattern cue, never colour alone.
10. **GeoPulse autoclimb** — `/home/cgraziul/GeoPulse/scripts/autoclimb/` (`audit-sources.mjs`,
    `climb-sources.mjs`, `decompose-claims.mjs`). **T2**. Existing source-quality/staleness substrate that
    APCG's AI signals reuse.
11. **Quantifying Orphaned Annotations in Hypothes.is** — Aturban, Nelson & Weigle (2015), arXiv:1512.06195.
    https://arxiv.org/abs/1512.06195. **T4** (peer-reviewed; presented TPDL 2015). ✅ **Verified against the
    abstract 2026-06-01:** n=20,953 Hypothesis annotations on live web pages; **~22% orphaned**, **~12% of
    orphans archive-recoverable (88% not)**, **53% of attached at-risk**. Grounds F2b anchoring-robustness;
    *corrects A1's relayed "27%/61%/22%" to the paper's own figures* (flagged for A6, severity LOW).

**Source-floor check (BRIEF §7, ≥6 for a design agent):** 11 sources, 5 of them T4/T5 standards/peer-reviewed
(VCITE SPEC, W3C Annotation, WICG Text Fragments, WCAG 2.1, Aturban et al. 2015), 6 primary project
designs/code (T2/T3). Floor met. Load-bearing citations verified by reading the relevant passage/abstract,
not the title: schema additivity against `vcite.schema.json` L42/L203 (#2), re-anchoring engine against
`verify.py` L104–138 (#3), browser/node hash parity against `hash.mjs` (#3), prior-art relationship against
the full text of VCITE_APCG_INTEGRATION.md (#5), W3C Annotation selector field names against the live Rec
(#7), and the orphaning figures against the arXiv abstract (#11, where I found and corrected a discrepancy
with A1's relay). No claim rests on a pattern-matched title.

