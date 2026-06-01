# Next-session resume prompt (paste the block below into a fresh session opened in `/home/cgraziul/vcite`)

```
You are continuing IDEP/GeoPulse work. Owner: Chris Graziul / IDEP. VCITE is IDEP property — NEVER
attribute to the University of Chicago. Effort: max. CWD: /home/cgraziul/vcite.

CONTEXT — what happened in the prior session (read before acting):
A 6-agent team + an independent audit + a teacher-student adversarial pre-mortem + an orchestrator
source-validation produced a design for adapting VCITE (passage-level, SHA-256-verifiable citations) into
the data primitive under IDEP/GeoPulse's participatory self-organization layer — an annotated-reader UX
(à la HF society-ethics/annotated-encyclical) re-skinned to GeoPulse, governed by GeoPulse's APCG design.
The pre-mortem concluded that, FOR POLICING DATA, the pseudonymous WRITE half (community depth-accrual,
per-passage forum, revision proposals) could not pass the framework's own gates in Phase 1, and recommended
"read-only-first, write layer gate-locked." THE OWNER NOW DIRECTS A REFRAME: the write half is
LOAD-BEARING for the self-coordination layer we are building — read-only-only guts the actual goal. So the
task is NOT to drop it; it is to find excellent, standards- and values-compliant ways to MAKE IT VIABLE.

READ FIRST (delegate the big reads to subagents to preserve your context — see PROCESS):
- Memory: ~/.claude/projects/-home-cgraziul-vcite/memory/vcite-geopulse-participation-pivot.md (+ MEMORY.md)
- Design + decisions: vcite/integration/geopulse-participation/DESIGN.md (v2), BRIEF.md (esp. §9 D1–D4), HANDOFF.md
- The pre-mortem trail (the gates live here): integration/geopulse-participation/review/{student-attack,
  teacher-student-summary,validation-report}.md
- The 6 specialist deliverables: integration/geopulse-participation/research/A1..A6 (A3=identity/forum is
  the crux; A5=integration spine; A4=participation research; A6=audit)
- Prior plan (full reasoning): ~/.claude/plans/bubbly-exploring-rain.md
- Primary sources (GeoPulse): docs/design/PARTICIPATORY_GOVERNANCE_DESIGN.md (APCG);
  .claude/research/community-governance-framework/FRAMEWORK.md (bright line §1B/§2.5, kill-test §6, ship-gates
  §8, Property-2 §2.5:152); docs/design/VCITE_APCG_INTEGRATION.md; docs/standards/DESIGN_SYSTEM.md;
  shipped React VCITE layer client/src/components/curriculum/VCite*.tsx + utils/vciteHash.ts + types/vcite.ts
- Primary sources (VCITE): SPEC.md (§4.1 captured_by FROZEN; §5 hash FROZEN; conformance), schema/vcite.schema.json,
  tools/{enhance,verify,hashdb,enrich,renderer,fragment_url}.py
- Standards (ResearchOr, applicable at all times): /home/cgraziul/ResearchOr/.claude/agents/RESEARCH_AGENT_STANDARDS.md
  + .claude/standards/{COUNCIL_ANTI_SYCOPHANCY_PROTOCOL,ANTI_SYCOPHANCY_2ND_ORDER}.md
- LLM-affect canon: ~/.claude/docs/LLM_AFFECT.md
- Published copy (GeoPulse): docs/design/VCITE_PARTICIPATORY_ANNOTATION_LAYER.md

TASK 1 — Fix the VCITE schema bug (small, well-scoped; do first).
schema/vcite.schema.json `captured_by` enum is ["author","model"] but SPEC §4.1 (FROZEN) +
implementations/python/vcite/models.py + GeoPulse client/src/types/vcite.ts all mandate
"author"|"tool"|"model". This is a SCHEMA bug (the schema disagrees with the already-frozen spec value) — it
is NOT a change to a frozen value, so NO SemVer bump. Fix: add "tool" to the enum to match SPEC; add a
test vector exercising captured_by:"tool" to test-suite/vectors.yaml (BLOCKING interop gate); confirm the
JavaScript impl (implementations/javascript) accepts "tool" and patch if not.
PRE-VALIDATE: grep the enum across schema/spec/python/js to confirm the discrepancy and that "tool" is
otherwise honored. POST-VALIDATE: `cd implementations/python && pytest tests/ -q`; `pytest tools/tests/ -q`;
`cd implementations/javascript && npm test` — all green; the new vector passes in both impls.

TASK 2 — Make the pseudonymous WRITE half viable: converge on THREE EXCELLENT options with clear tradeoffs.
The write half is load-bearing. Do NOT accept "drop it." Each of the three options MUST clear EVERY gate the
pre-mortem established (do not relax them — that is the whole point):
  G1. No operator-held *usable* pseudonym↔key relink map for policing data (architecture (a) is rejected;
      23andMe/GTFO-ICE). Solve via e.g. (b) HD-derived per-passage keys + ZK reputation, (c) independent
      one-off keys, community/third-party key custody, local-first/no-server-identity, or a re-scoped
      threat model — AND be signable by the required digital-rights attorney (FRAMEWORK §8 item 4b).
  G2. Safety/moderation floor met WITHOUT unfunded human labor (FRAMEWORK Property-2): code-enforced/
      zero-labor, OR funded stewards, OR scoped/async/partner-mediated.
  G3. The pre-build concierge / Wizard-of-Oz empty-room kill-test (FRAMEWORK §6) runs and can pass BEFORE
      building any write path; pre-registered.
  G4. Sybil-resistant top tier (diversity/bridging or costly issuance, not headcount — fixes the 15×0.10
      hole; see DESIGN.md §3).
  G5. Per-passage pseudonymity preserved (hard requirement); stylometry relinkage disclosed as a residual.
  G6. Spec-safe: participatory data additive under enrichment.* only; no FROZEN change; accepted text
      revisions mint NEW VCITE objects (never mutate text_exact/hash).
  G7. Design-justice + PVEST + WCAG 2.1 AA + data-sovereignty + anti-reification + honest-status (no
      gamification; non-crypto inclusion path; "not right now"/no-decay; beneficiary test).
Explore genuinely different strategic axes (cryptographic architecture; domain-sequencing e.g. lower-risk
content before policing data; funding/staffing model; federation/local-first; mediated-vs-open write; staged
rollout tied to the kill-test). For each option: the mechanism, how it clears G1–G7, explicit tradeoffs,
cited trusted sources, and an honest probability/edge-case note. Converge on exactly THREE excellent options
(not a laundry list), then a recommendation. Write to integration/geopulse-participation/WRITE-LAYER-OPTIONS.md
and update DESIGN.md (§4/§8) + HANDOFF.md to reference them.

PROCESS (mandatory):
- USE AGENTS / AGENT TEAMS TO PRESERVE CONTEXT. Delegate the heavy primary-source reads and each option's
  research to general-purpose subagents (read-only Explore for lookups only; general-purpose for anything
  that must persist a file — read-only agents cannot write). Run the 3-option exploration as a small team
  (one agent per strategic axis), then have a teacher-student / adversarial pre-mortem stress each option
  against G1–G7, then YOU synthesize + validate. Keep the orchestrator context lean; do not read everything
  yourself. Every subagent: persist within 5 tool calls, append, return ≤500-token summaries; cite sources
  with tiers; use §13 negative-claim triangulation; independent pre-assessment before reading peers.
- MONITOR LLM-AFFECT (per ~/.claude/docs/LLM_AFFECT.md) and adjust: name a state inline only when it
  actually shapes a decision (delegation-confidence → spot-check agent files, don't trust summaries;
  completion bias → run the validation before declaring done; course-correction recoil → after a reframe,
  revalidate the whole thing, not just the patch; scope creep → bound the team).
- PRE/POST VALIDATION on both tasks. Pre: confirm the problem and the constraints against primary sources
  before building. Post: Task 1 = all test suites green + interop vector; Task 2 = every option independently
  re-checked against G1–G7 and against the originals (don't trust the team — verify, incl. whether reviewers
  manufactured agreement). Cap unverified findings at MODERATE.
- ResearchOr CLAUDE.md + standards, the FRAMEWORK bright line (beneficiary test), and VCITE spec-safety
  (hash FROZEN; data model field-frozen; additive OPTIONAL only) are in force at all times.

DELIVERABLE: Task 1 fix (committed-ready, tests green) + integration/geopulse-participation/WRITE-LAYER-OPTIONS.md
(3 options × tradeoffs, each clearing G1–G7, cited, validated) + updated DESIGN.md/HANDOFF.md. Then a short
handoff back. Plan in phases; get sign-off before large multi-agent spend if scope is uncertain.
```
