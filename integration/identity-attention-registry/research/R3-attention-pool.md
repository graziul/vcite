# R3 — THE ATTENTION POOL: Does a non-manipulative "pool of public attention" exist?

**Axis:** The attention-pool DESIGN + its manipulation / equity risk (the riskiest design axis).
**Owner:** Chris Graziul / IDEP. **VCITE is IDEP property — NOT a University of Chicago project.**
**Date:** 2026-06-02. **Effort:** max. **Status:** in progress.

**The core question.** The owner wants the identity registrar to double as a "POOL OF PUBLIC
ATTENTION" — a cross-project directory/feed of projects-in-progress and activity. Does a
**NON-MANIPULATIVE** pool of public attention exist — and if so, what does it look like? If not,
say so honestly.

**Scope (what THIS file owns).** The attention-pool design space (chronological directory vs
bridging-ranked surfacing vs the forbidden engagement-feed); Community Notes/Birdwatch with eyes
open as a *non-feed* surfacing mechanism; the Matthew-effect / advantage-amplification stress test
(who self-selects OUT as a named measured outcome); a dark-patterns / Design-Justice audit of my
OWN proposed design; and a VERDICT (a concrete beneficiary-tested design OR an honest null).
**Out of scope (do NOT duplicate):** R1 owns the prior-art system catalog; R2 owns the
architecture/threat fork + the membrane's *shape/direction*; R4 owns adoption strategy. I treat the
attention pool only as a separate `[FEED]` component reached by R2's one-directional bounded
membrane, and I never wire engagement back into validation.

**Two binding constraints (load-bearing for THIS axis above all).**
1. The attention pool is ARCHITECTURALLY DECOUPLED from the identity/validation layer — two
   subsystems; engagement-optimization must NOT contaminate legitimacy-optimization. The only
   coupling is R2's deliberate, bounded, one-directional transfer membrane (Round-3 §4.4: "an
   off-ramp that rents a narrow on-ramp it does not let into the building"; failure modes =
   register whiplash + polysemy leakage).
2. "Virality = legitimacy" is REJECTED. Success of the attention pool is measured as REACH /
   discovery, NEVER as legitimacy of the validation work. No leaderboard / engagement metric may
   become a legitimacy signal.

**The beneficiary test (the bright line, R0/FRAMEWORK:51).** *"who benefits if the user complies?
Reviewer's wellbeing → scaffolding; platform's activity → manipulation, regardless of form."* This
is a function test, not a category test. Every candidate mechanism below is run through it, plus the
PVEST floor (G7: no streaks/points/decay/countdowns/leaderboards), the placebo-null gate (R2:
referent-backed not metric-backed; success = coordination-change, never engagement volume), and the
Matthew-effect lens (R0: a uniform participation layer amplifies pre-existing advantage; who
self-selects OUT is a named, measured outcome).

**Citation tiers (ResearchOr).** T5 foundational/canonical (seminal paper, W3C Rec); T4
peer-reviewed / primary spec; T3 reputable secondary; T2 named-author blog; T1 anon
(triangulate-only). External claims web-verified. Internal corpus cited `file:line` (R0 abbreviations
+ Round-3 corpus `R3C:` for `~/idep-strategy/absurdity-research/round3/`).

---

## PRE-ASSESSMENT (written before any external web read; my independent prior)

Recorded so the post-research verdict can be checked against the prior for confirmation drift.
Anti-sycophancy both directions: I will not bless a feed that fails the beneficiary test; I will not
manufacture doom if an opt-in chronological directory genuinely passes.

**The question restated.** Is there a "pool of public attention" — a cross-project surface that
helps people FIND in-progress work — whose beneficiary is the *user's* discovery/wellbeing rather
than the *platform's* activity, that honors the PVEST floor, survives the placebo-null gate, and does
not amplify the Matthew effect?

**My prior, stated as falsifiable claims:**

- **P1 — A non-manipulative pool EXISTS, but ONLY in its weakest form: an opt-in, chronological /
  curated, unranked DIRECTORY.** PRIOR CONFIDENCE: HIGH. The moment you add a ranking that orders
  attention by *predicted engagement*, the beneficiary flips to the platform (the mechanism's job
  becomes maximizing time/clicks), and it fails the test. A pure "what's in progress" board ordered
  by recency or hand-curation has no engagement-optimization loop to flip — its beneficiary is the
  searcher who wants to find work. The cost is that it is *boring* and low-reach (the Round-3 hedonic
  finding: the sober quadrant is less pleasant, which is exactly why the regime out-competes it,
  R3C:90). So "non-manipulative" and "high-reach" pull in opposite directions; the honest pool is the
  low-reach one.

- **P2 — Bridging-ranked surfacing (Community Notes/Birdwatch) is NOT a clean fit for a discovery
  feed, even though it is the right architecture for the *validation core*.** PRIOR: HIGH. The
  Round-3 corpus already settles that bridging's *elevation* half is statistically null without a
  *downranking* half (R3C:88), that coverage is ~13.55% with ~15h latency (R3C:101-102), and that
  prosocial feeds can make users feel *worse* (−0.038 SD, R3C:88). Bridging answers a different
  question ("which CLAIM survives cross-cluster decoding") than a discovery directory asks ("what
  work is in progress that I should know about"). I expect bridging to survive ONLY as an internal
  validation-consensus mechanism (R2's identity/validation layer), NOT as the attention pool's
  ranker. Importing it into the feed would re-couple the two subsystems the owner explicitly
  decoupled.

- **P3 — Every metric-backed ranking amplifies the Matthew effect; this is structural, not tunable.**
  PRIOR: HIGH. A cross-project attention pool surfaces the already-visible. Any ranking that orders by
  attention-received (views, follows, "activity") is a cumulative-advantage engine by construction
  (R0 Matthew, WLO:273): it lowers the activation threshold uniformly on unequal baselines, widening
  the absolute gap. The only orderings that *don't* amplify advantage are ones that do NOT order by
  attention-received — recency (advantage-neutral on its face but still surfaces whoever posts most,
  a softer Matthew channel), random/rotational, or explicit equity-weighted surfacing (lift the
  least-visible). I expect "who self-selects OUT" to be the load-bearing measured outcome: low-resource
  projects/contributors will not post into a pool that rewards polish and frequency.

- **P4 — A leaderboard / follower-count / virality metric is FORBIDDEN with no salvageable version.**
  PRIOR: HIGH (near-certain). These fail the beneficiary test (beneficiary = platform activity), the
  PVEST floor (explicitly named: no leaderboards), and convert reach into a legitimacy signal
  (constraint #2). There is no non-manipulative version of a leaderboard.

- **P5 — The single most dangerous failure is not the feed's ranking but the MEMBRANE.** PRIOR:
  MODERATE-HIGH. Round-3 §4.4 names register whiplash (carnival on-ramp → sober roadway → churn) and
  polysemy leakage (affective framing contaminates the unambiguous validation product) as the
  load-bearing, *unbuilt* risk (R3C:194-198). For the attention pool specifically, the danger is that
  a discovery feed optimized for reach develops its own affective register, and the membrane leaks it
  into the validation layer — OR, worse, that engagement signals flow *backward* across the membrane
  and become legitimacy. I expect the verdict to hinge on whether the membrane can be kept
  one-directional and register-clean.

**Net prior on the core question.** Before research I expect: **CONDITIONAL YES** — a non-manipulative
pool of public attention exists, but only as an **opt-in, chronological-or-curated, unranked (or
equity-weighted, never engagement-ranked) cross-project DIRECTORY**, decoupled from the validation
layer by a one-directional membrane, with NO leaderboard / follower-count / virality metric, and with
"who self-selects OUT" instrumented as a named outcome. The bridging machinery stays in the validation
core, not the feed. The honest cost: this pool is low-reach by construction (it cannot manufacture
attention without becoming manipulative), so it is a *discovery convenience*, not an adoption engine —
which means R4's adoption thesis cannot lean on it. I will hold P1/P3 to the negative-case probe: I
will actively look for (a) a credible non-manipulative ranked feed (to test whether "ranked ⇒
manipulative" is too strong), and (b) evidence that a chronological directory ALSO amplifies advantage
(to test whether even the weak form escapes Matthew).

**Confirmation-drift watch.** P1 is the prior most at risk of being a comfortable answer. The probe is:
is there ANY ranked attention surface whose beneficiary is genuinely the user? (Bridging-with-downrank
is the strongest candidate — but IDEP owns no feed to downrank, and downranking other projects in a
discovery directory is a different and more fraught act than downranking toxic content.)

---

## FINDING A — The design space (the spectrum, run through the beneficiary test)

The "pool of public attention" is not one thing; it is a spectrum of surfacing rules. I lay out the
spectrum from least to most manipulative and run each through *who benefits if the user engages?*

**The foundational fact (why this axis is the riskiest).** Attention is the scarce resource: "a
wealth of information creates a poverty of attention and a need to allocate that attention
efficiently" (Simon, 1971, **T5**, via *Designing Organizations for an Information-Rich World*). Any
"pool of public attention" is, by definition, an *allocator of a scarce resource* — so the design
question is *by what rule, and for whose benefit* the allocation runs. The bright line is the
beneficiary test (R0/FRAMEWORK:51), which is the same line the dark-patterns literature draws
independently: "A nudge helps people do what they genuinely want to do; a dark pattern steers them
towards choices that benefit the designer at the user's expense" (Brignull, *Deceptive Design*, 2010–,
**T5** originator; restated by Gray et al. 2018, **T4**). The beneficiary test and the
nudge/dark-pattern line are the *same test* arrived at from two literatures.

### A.(i) — Opt-in CHRONOLOGICAL / curated directory (the "what's in progress" board, no ranking)

- **Mechanism.** A cross-project board listing projects-in-progress and recent activity, ordered by
  recency or by transparent hand-curation. No predictive ranking, no engagement score, no
  personalization-for-retention. The user pulls (browses/searches) rather than being pushed an
  optimized stream.
- **Beneficiary test.** **Beneficiary = the user/searcher** who wants to discover in-progress work.
  There is no engagement-optimization loop whose objective is the platform's activity. PASS
  (scaffolding). The chronological-feed field evidence supports this directly: switching *from*
  algorithmic *to* chronological removed the engagement/political-shift effects with "no comparable
  effects" the other way (Guess et al. on X's feed algorithm, *Nature* 2026, **T4**; Meta 2020-election
  studies, *Science* 2023, **T4**) — i.e., a chronological surface is the empirically *neutral*
  baseline, not an optimization engine.
- **PVEST floor (G7).** PASS by construction — no streaks/points/decay/countdowns/leaderboards; a
  recency list has no shame surface (Spencer, 1997, **T5**: feedback from the environment shapes
  self-perception; a non-ranking list emits no comparative feedback that triggers a stress response).
- **Placebo-null gate (R2).** PASS / N/A — a chronological directory makes no "the community validated
  this" claim; it is a discovery convenience, not a legitimacy signal. Random/bot micro-acts cannot
  manufacture coordination structure because there is no structure being claimed (success ≠ engagement
  volume by construction).
- **Matthew-effect.** PARTIAL PASS — see Finding C. Recency is advantage-neutral *on its face* but
  still surfaces whoever posts most/most-polished (a softer cumulative-advantage channel). Mitigable
  with equity-weighted surfacing; NOT clean by default.
- **Cost (honest).** Low reach, "boring." This is the price of non-manipulation: the Round-3 hedonic
  finding is that the sober surface is *less pleasant*, which is exactly why engagement-optimized
  surfaces out-compete it (R3C:90, prosocial feeds −0.038 SD). A chronological directory will not
  manufacture attention — which is the point, and also why R4's adoption thesis cannot lean on it.

### A.(ii) — BRIDGING-RANKED surfacing (Community Notes / Birdwatch matrix factorization)

- **Mechanism.** Surface an item only if it earns positive ratings from raters who *normally disagree*
  on the model's learned latent factors — matrix factorization fits each rater and item a
  polarity/latent vector + intercept; an item surfaces on its **intercept (broad helpfulness after
  polarity is accounted for)**, not by piling same-side votes (Wojcik et al., *Birdwatch*, arXiv
  2210.15723, 2022, **T4** peer-reviewed; Ovadya & Thorburn, *Bridging Systems*, Knight First Amendment
  Inst. / arXiv 2301.09976, 2023, **T4**). It surfaces "only what survives cross-cluster decoding."
- **Beneficiary test.** CONDITIONAL. As a *validation-consensus* mechanism (does this CLAIM survive
  cross-cluster agreement?) the beneficiary is the reader's informed weighting — PASS, and this is why
  R2 keeps bridging in the identity/**validation** layer. As an *attention-feed ranker* (which PROJECT
  do I show you?) the beneficiary tilts back toward whoever controls/pays the feed, and it answers the
  wrong question. See Finding B for the full eyes-open analysis.
- **Critical decoupling note.** Bridging is the right architecture for the validation CORE (R2's layer),
  NOT for the attention POOL. Importing it as the feed ranker would re-couple the two subsystems the
  owner explicitly decoupled (constraint #1) — and the Round-3 evidence shows its *elevation* half is
  statistically null without a *downranking* half IDEP cannot perform (R3C:88). PROVISIONAL: survives
  only as a NON-feed surfacing filter (a "has this in-progress work earned cross-cluster interest?"
  badge a user can opt to sort by), never as a push ranker. Detailed in Finding B.

### A.(iii) — The FORBIDDEN algorithmic engagement-feed / leaderboard / follower-count / virality metric

- **Mechanism.** A personalized stream ordered by predicted engagement (clicks, dwell, reshares), a
  ranked leaderboard of projects/contributors, public follower counts, or a virality metric.
- **Beneficiary test.** **FAIL — beneficiary = the platform's activity.** This is the textbook
  dark-pattern case: engagement-ranking is documented to amplify "emotionally charged, out-group
  hostile content that users say makes them feel worse" (Milli et al., *Engagement, User Satisfaction,
  and the Amplification of Divisive Content*, Knight First Amendment Inst., 2023, **T4**; corroborated
  by Guess et al., X feed algorithm, *Nature* 2026, **T4** — algorithmic feed increased engagement AND
  shifted opinion, chronological did not). The objective function *is* the platform's activity; user
  wellbeing is at best incidental.
- **PVEST floor (G7).** FAIL — leaderboards/follower-counts/virality metrics are *explicitly* the named
  forbidden mechanics (R0 G7, WLO:42), and they manufacture comparative social-evaluative feedback,
  the precise PVEST stressor (Spencer, 1997, **T5**).
- **Constraint #2.** FAIL — a leaderboard/virality metric *converts reach into a legitimacy signal* (a
  high-attention project reads as a validated one), the exact "virality = legitimacy" hinge the owner
  rejected. There is **no non-manipulative version** of a leaderboard/follower-count/virality metric.
  This is the one place the spectrum has a hard wall, not a dial.

**Design-space verdict (preliminary, refined by C/D/E).** The spectrum has a clean PASS at one end
(opt-in chronological/curated directory), a hard FAIL at the other (engagement-feed/leaderboard/
virality), and a CONDITIONAL middle (bridging) that belongs in the validation layer, not the feed. The
non-manipulative pool, if it exists, lives at A.(i) — possibly with an opt-in bridging *filter*
borrowed carefully from A.(ii), and never anything from A.(iii).

---

## FINDING B — Community Notes / Birdwatch with eyes OPEN (what survives as a NON-feed surfacing mechanism)

The Round-3 corpus already establishes the disconfirming evidence; I cite and EXTEND it with the
freshest primaries, then ask the question THIS axis owns: does any of bridging survive as a surfacing
mechanism for a *discovery directory* (as opposed to the *validation core*, which R2 owns)?

**What bridging IS (mechanism, verified).** A note surfaces only if it earns "Helpful" from raters who
*normally disagree* on the model's learned latent factors: matrix factorization fits each rater and
note a polarity vector + intercept; a note is surfaced on its **intercept (broad helpfulness after
polarity is accounted for)**, NOT by same-side vote-piling (Wojcik et al., arXiv 2210.15723, 2022,
**T4**; abstract verified — "appeal broadly across heterogeneous user groups," "Republicans found the
notes… helpful," "improvement upon… supermajority voting"). It is, mechanically, "a device that refuses
to surface a claim unless its meaning survives decoding by both sides" (R3C:98). This is the
*polysemy-collapsing* property that makes it the right kin for a *validation* mission.

**The disconfirming evidence (cited + EXTENDED with the freshest sources):**

1. **Coverage is dismal.** Over four years only **~13.55%** of posts with ≥1 proposed note ever became
   publicly visible; for health misinformation **87.9%** of notes stay indefinitely in "Needs More
   Ratings" (LLM-augmented Community Notes study, arXiv 2510.11423, 2025, **T4**; R3C:101).
2. **Latency misses the window.** Notes arrive a median **~15h** after a tweet, after **~80%** of
   reposts have already happened; only ~13.5% appear inside the ~6h half-life, so *cumulative* repost
   reduction is **only −15.3%** (arXiv 2307.07960; 2409.08781, 2024, **T4**; R3C:102).
3. **When notes DO appear, they work** — visible notes cut reposts **~50–62%** and roughly double
   deletion odds (arXiv 2409.08781, 2024, **T4**; R3C:103). So *quality* is high; *coverage + speed*
   are the failure.
4. **Root cause = rater effort-aversion — and the NEW finding sharpens it against IDEP.** Wack & Warren,
   *The Laziness of the Crowd* (arXiv 2603.11120, Mar 2026, **T4**; web-verified) show, on 18 months of
   vaccine Community Notes (2,250 posts, 382 raters), that **claims perceived as harder to fact-check
   are significantly less likely to receive a "helpful"/public note** — i.e., "crowdsourced moderation
   may systematically fail to address the forms of plausible misinformation which are most likely to
   deceive." **This EXTENDS the corpus:** it is not just that coverage is low; coverage is *adversely
   selected* — the hardest, most-deceptive (and, for IDEP, the most contested-policing) cases are the
   *least* likely to be surfaced. The bridging filter is weakest exactly where IDEP needs it most.
5. **The elevation-only half is statistically NULL.** Upranking constructive/bridging content ALONE
   produced NO significant depolarization; only *combined with downranking toxic content* did bridging
   work (Prosocial Ranking Challenge, N=9,386, arXiv 2603.19626, **T4**; R3C:88). And pooled across all
   prosocial arms, **participants reported worse experiences (−0.038 SD, p<0.01)** (R3C:88). IDEP owns
   no feed to downrank, so it can only operate the *elevation* half — the half the evidence shows is
   null on its own.

**The bridging primary's OWN eyes-open warnings (extending with Ovadya & Thorburn directly).** The
*Bridging Systems* authors themselves flag, in their open-problems section (Knight First Amendment
Inst. / arXiv 2301.09976, 2023, **T4**; fetched and verified):
- **Gaming:** "adversaries are likely to try to use fake or manipulated accounts in order to influence
  bridging-based ranking" — they ask "What would 'bridging-bait' content look like?" (collides with R2
  placebo-null: a Sybil that can fake cross-cluster agreement breaks the referent-backing).
- **Differential burden (a Matthew finding from inside the bridging literature):** "some groups do much
  more 'internal bridging work' than others" and "some groups may be less willing or able to change than
  others." This is the advantage-amplification risk surfacing *within* the mechanism that is supposed to
  be the equitable one — directly relevant to Finding C.
- **Harmful bridges:** "bridges can form around ideologies or opinions that are considered harmful."
- **Discovery vs correction (the decisive structural point for THIS axis):** their *only* concrete
  deployed example, Community Notes, "operates as a **correction layer** to existing content… rather
  than fundamentally altering initial ranking." Bridging-as-*initial-discovery* "remain[s] limited to
  supplementary mechanisms" — i.e., bridging is empirically a *correction/annotation* device, NOT a
  validated *discovery/surfacing* engine. This confirms P2: there is no battle-tested "bridging-ranked
  discovery feed" to adopt; importing bridging into the attention pool would be using it off-label.

**What survives of bridging for the attention pool (the honest answer).** **Almost nothing as a FEED
ranker; a narrow opt-in FILTER at most.** Reasoning:
- Bridging belongs in the **validation core** (R2's identity/validation layer), where it answers the
  question it is built for ("does this CLAIM survive cross-cluster agreement?") and where R2/Round-3
  already place it (R3C:225). Putting it in the attention POOL re-couples the two decoupled subsystems
  (constraint #1 violation) and imports the elevation-only-is-null + adverse-coverage failure into the
  discovery surface.
- The ONLY defensible attention-pool use is a **passive, opt-in, sort-by FILTER**, never a push ranker:
  a user browsing the chronological directory MAY choose to sort/filter by "in-progress work that has
  drawn cross-cluster interest from validators." Even this is provisional: it inherits the ~13.55%
  coverage and adverse-selection problems (most in-progress work would show *no* bridging signal,
  effectively a sparse and advantage-skewed surface), and it must be instrumented for who-it-excludes
  (Finding C). It is a discovery *convenience*, not a legitimacy claim, and it must never feed back
  across the membrane (constraint #2).
- **Verdict on B:** bridging is the right machine for the wrong layer (for the attention pool). Adopt it
  in the validation core per R2; in the attention pool, at most an opt-in filter, eyes open to coverage,
  latency, adverse-selection, gaming, and differential-burden — and never as the feed's default order.

---

## FINDING C — The Matthew-effect / advantage-amplification stress test

**The mechanism (foundational).** The Matthew effect is "the accruing of greater increments of
recognition… to scientists of considerable repute and the withholding of such recognition from
scientists who have not yet made their mark" (Merton, *The Matthew Effect in Science*, *Science*
159(3810), 1968, **T5**). Cumulative advantage: "those who possess advantages tend to accumulate even
more, while those with fewer resources fall further behind." A cross-project **attention pool**
surfaces the already-visible — so it is, *by default*, a Matthew engine. R0 names this the
substrate's #1 risk: a uniform participation layer "lowers the activation threshold uniformly on
unequal baselines," WIDENING the absolute gap; **"who self-selects OUT is a named, measured outcome of
every rung"** (WLO:273; DEVPSYCH.md:99).

**Does any ranking avoid amplifying pre-existing advantage? (the per-rule audit):**

| Surfacing rule | Amplifies Matthew? | Why |
|---|---|---|
| **Engagement-ranked** (predicted clicks/dwell/reshares) | **YES — maximally; structural** | Recsys popularity bias: "popular items are recommended more and become even more popular through the Matthew Effect… biases amplify over time due to… feedback loop" (*Survey on Popularity Bias in RecSys*, Springer UMUAI 2024, **T4**; arXiv 2308.01118). The objective function *is* cumulative advantage. |
| **Follower-count / leaderboard / virality** | **YES — by construction** | Surfaces by attention-already-received; a visible-rich-get-richer counter. PVEST-forbidden (G7). |
| **Bridging-ranked** | **PARTIALLY — softer but present** | The bridging primary itself warns "some groups do much more 'internal bridging work' than others" and "may be less willing or able to change" (Ovadya & Thorburn, 2023, **T4**) — differential capacity to earn cross-cluster approval. PLUS adverse coverage selection (Wack & Warren 2026, **T4**): the hardest cases are least surfaced. Less rich-get-richer than engagement, but not advantage-neutral. |
| **Reverse-chronological** | **SOFTER channel, not zero** | Advantage-neutral *on its face* (no attention-received input), but surfaces whoever posts **most / most often / most polished** — and posting frequency tracks resources/time. Participation inequality: ~1% of users create the vast majority of content; on Wikipedia the top ~1,000 users make ~two-thirds of edits, lurkers ~99.8% (Nielsen, *Participation Inequality*, 2006, **T3**; empirically the lurker share varies, ~70–25–5 in specialized communities, but "the steep Zipf curve… is almost always present"). So even recency favors the high-frequency, higher-resource poster. |
| **Random / rotational** | **NO (but destroys discovery utility)** | Equal expected exposure regardless of advantage — but a random sort is not a useful directory; it surfaces noise. Useful only as a *fairness floor* mixed into another order. |
| **Equity-weighted surfacing** (actively lift the least-visible) | **NO — actively counteracts** | Inverts the default by giving exposure weight to under-surfaced projects/contributors. This is the only ordering that *reduces* the gap rather than merely not-widening it. RecSys mitigation literature confirms popularity-bias is correctable by re-weighting (EquiRate, PMC 2025, **T4**), at a cost to "relevance"/engagement metrics — the tradeoff is real and must be owned. |

**Who self-selects OUT (the named, measured outcome — the heart of this finding).** A cross-project
pool will, by default, be populated by the *already-resourced, already-visible, high-frequency*
projects and contributors. Who is NOT in the pool, by self-selection:
- **Low-resource / under-staffed projects** that lack the time to post polished in-progress updates
  (the participation-inequality 1% are not representative; the 90%+ "lurkers" include those who cannot
  afford the contribution cost).
- **Contributors whose work is contested or hard-to-decode** — exactly the ones a bridging filter
  *adversely* drops (Wack & Warren 2026). For IDEP's domain (contested policing data), this is "exactly
  the wrong skew" (R0 ORIENT:79: "the participants who show up may be the already-resourced").
- **Communities with prepaid devices / intermittent connectivity / WCAG needs** (the design-justice
  inversion, R0 G7) who cannot keep pace with a recency-ordered firehose.

**THE INSTRUMENT (the measured outcome I would build).** Make non-participation a first-class metric,
not an afterthought. Concretely, instrument and publish **continuously**:
- **A participation-Gini / concentration index over the pool**: what share of surfaced exposure goes to
  the top decile of projects/contributors vs the bottom half. Rising concentration = the pool is
  Matthew-amplifying; treat a rising index as a HALT-review trigger (parallel to R2's live-HALT).
- **A self-selection-out cohort**: of projects/contributors *eligible* to appear (have VCITE
  citations), what fraction never post into the pool, segmented by a resource/visibility proxy (project
  size, prior visibility, device/connectivity signal where ethically available). The owner's design
  question is answered by watching this cohort: if the under-resourced are systematically absent, the
  pool is failing its equity test *regardless of its engagement numbers*.
- **Coverage-equity of any bridging filter**: the % of in-progress work that ever shows a bridging
  signal, segmented the same way — to catch the adverse-selection drop (the Birdwatch ~13.55% problem
  realized at the equity layer).

**Verdict on C.** No *attention-received* ranking avoids amplifying advantage; engagement-ranking
amplifies it maximally and structurally; bridging softens but does not eliminate it (and adversely
drops the hardest cases); reverse-chronological is advantage-neutral on its face but still favors the
high-frequency poster. **The only ordering that actively counteracts Matthew is equity-weighted
surfacing**, at an owned cost to "relevance." Therefore a non-manipulative pool must (a) default to
recency/curation, NOT attention-received ranking; (b) consider an equity-weighted lift for the
under-surfaced; and (c) **instrument who-self-selects-out as a published, HALT-gating metric** — the
single measured outcome this axis most insists on.

---

## FINDING D — Dark-patterns / Design-Justice audit of MY OWN proposed design (no exemption)

I now stress my own recommendation (the opt-in chronological/curated directory with optional
equity-weighting and an optional bridging filter) against the dark-patterns taxonomy, the
hypernudge/autonomy line, the Design Justice principles, and PVEST. Anti-sycophancy applied to my own
output: I do not exempt it.

**(D.1) Mathur et al. dark-pattern taxonomy (5 families).** (Mathur et al., *Dark Patterns at Scale*,
Proc. ACM HCI/CSCW 2019, **T4**: Nagging, Obstruction, Sneaking, Interface Interference, Forced
Action.) Audit of my design:
- **Nagging** (repeated interruption toward a platform goal): a discovery directory has no nag if there
  are NO notifications/re-engagement prompts. **RISK if** a "new activity in projects you follow" push
  is added — that is nagging in service of the platform's activity. **Mitigation:** pull-only by
  default; any digest is opt-in, calendar-fact cadence (FRAMEWORK:51 permits "calendar-fact cadences"),
  user-set frequency, no variable-ratio timing.
- **Obstruction** (making an action hard, e.g. roach-motel): **RISK** that leaving/opting out of the
  pool is harder than joining. **Mitigation:** one-click penalty-free exit + no-decay-on-absence (R0 G7;
  FRAMEWORK:51 permits "free exit, persistent opt-outs, no-decay-on-absence"). Symmetric join/leave.
- **Sneaking** (hiding/disclosing-late information relevant to the decision): **RISK** that appearing in
  the pool quietly exposes more than the user expects (e.g. activity becomes cross-project visible).
  **Mitigation:** explicit per-context consent to be surfaced (mirrors R2's per-context token consent,
  D.4 of R2); the user sees exactly what is surfaced before opting in. No silent inclusion.
- **Interface Interference** (visual tricks privileging one option): **RISK** that "boost visibility"
  or a prominent join CTA is styled to pressure. **Mitigation:** neutral presentation; honest-status
  posture (R0 G7: neutral, never red/alarm styling); no confirmshaming on the leave path.
- **Forced Action** (gating a desired thing behind an unrelated action): **HARD LINE** — being in the
  attention pool MUST NOT be required to use VCITE, to validate, or to gain assurance tier. The pool is
  a decoupled, optional `[FEED]` (constraint #1). If discovery-pool participation ever became a
  precondition for anything in the validation layer, that is Forced Action AND a constraint-#1 breach.

**(D.2) The hypernudge / autonomy line (the sharpest self-test).** A manipulative system is one that is
"transparent (in the meaning of non-seeable)" and "bypass[es] or subvert[s] the target's rational
capacities," continuously reconfiguring a personalized choice architecture via a feedback loop
(Lavazza & Giorgi / Frontiers in AI, 2023, **T4**; building on Brignull's nudge-vs-dark-pattern line,
**T5**, and Fogg's captology, whose own thin ethics treatment is a documented critique, **T3**). My
design is on the SAFE side IFF it has **no personalized engagement-optimizing feedback loop**:
- A **chronological/curated** directory has a *fixed, seeable* ordering rule (recency / published
  curation criteria) — the opposite of a per-person reconfiguring architecture. PASS.
- The moment any **personalization-for-retention** is added (reordering per-user to maximize their
  dwell/return), the design becomes a hypernudge by this definition — invisible, per-individual,
  loop-driven. **This is the bright line my own design must never cross.** I flag it as the single
  most likely way a well-intentioned "make discovery more relevant" feature degrades into manipulation.
- Disclosure rule (autonomy-preserving): the surfacing rule must be *seeable* — published, plain, and
  the same for everyone — so users can perceive and reason about why they see what they see. A
  legitimate nudge "can be perceived"; a dark pattern cannot. My directory's order must be perceivable.

**(D.3) Design Justice principles (Costanza-Chock, 2020, **T5**; Design Justice Network Principles).**
Audit:
- **Principle 3 — "prioritize design's impact on the community over the intentions of the designer."**
  My *intent* is benign discovery; the **impact** test is Finding C's instrument (who self-selects out).
  If the measured impact is advantage-amplification, the benign intent does not save the design. This
  principle is precisely why C's who-is-excluded metric is mandatory, not optional.
- **Principle 2 — "center the voices of those directly impacted."** The pool's surfacing rule and the
  equity-weighting decision should be set *with* the under-surfaced communities (the CDSO scope, R2
  Finding E), not designed for them by the operator. A designer-set ranking over a marginalized
  population is the universalist-erasure pattern Costanza-Chock names.
- **Principle 8 — "sustainable, community-led and -controlled outcomes"** + **Principle 10 — "look for
  what is already working."** Favors a per-CDSO, community-curated directory over a global
  operator-ranked feed; and favors *adopting* the chronological-directory pattern (battle-tested,
  boring, safe) over *inventing* a novel ranked surface. My recommendation aligns; a centrally-ranked
  feed would violate both.

**(D.4) PVEST floor (Spencer, 1997, **T5**).** The directory emits no comparative social-evaluative
feedback (no scores/ranks/streaks/counts), so it does not manufacture the identity-threat /
stress-and-coping trigger PVEST models. PASS by construction — *provided* the equity-weighting, if
built, is never surfaced as a per-user "you are behind" signal (which would re-introduce the stressor).
The equity lift must be invisible-to-the-ranked and visible only as aggregate published metrics.

**Residual risks I cannot design away (disclosed, not solved).**
1. **The directory still has a soft Matthew channel** (recency favors high-frequency posters; C). Not
   eliminable without equity-weighting, which has its own owned cost to discovery utility.
2. **An opt-in bridging filter inherits adverse coverage selection** (B) — most work shows no signal,
   and the hardest cases are dropped. Disclosed; mitigated only by treating it as a sparse convenience,
   never a default.
3. **Membrane back-flow is a permanent temptation** (P5; Round-3 §4.4) — there will always be pressure
   to let "what's getting attention" inform "what's validated." The one-directional membrane (R2) is a
   *standing discipline*, not a one-time build; it must be enforced mechanically (R2's coarse-outward-
   only rule) and audited.
4. **The honest cost remains** — a non-manipulative pool is low-reach (R3C:90 hedonic finding). I cannot
   design away the fact that the safe surface is less compelling than the manipulative one; I can only
   refuse to close that gap by manipulation.

**Verdict on D.** My recommended design PASSES the audit *conditionally and narrowly*: it is
non-manipulative only as long as it stays pull-based, fixed/seeable-ordering, personalization-free,
symmetric-exit, consent-to-surface, and instruments its own equity impact. Each of those is a
load-bearing constraint whose removal flips the beneficiary. The design is defensible; it is also one
feature-creep step (per-user engagement reordering, or a re-engagement push) away from becoming the
forbidden thing. That fragility is itself a finding.

---

## FINDING E — VERDICT

**Does a non-manipulative "pool of public attention" exist?** **CONDITIONAL YES** — but only in a
narrow, low-reach form, and NOT in the form the word "feed" usually denotes. The non-manipulative
version is an **opt-in, pull-based, chronological-or-curated cross-project DIRECTORY** with a
**fixed/seeable ordering rule**, decoupled from validation by R2's one-directional membrane, with **no
engagement ranking, no leaderboard, no follower-count, no virality metric, no per-user
retention-optimizing personalization, and no re-engagement push** — and with **who-self-selects-OUT
instrumented as a published, HALT-gating metric**. This is a discovery *convenience*, not an adoption
*engine*; its honest cost is low reach, which it may not close by manipulation.

**Why this is a real "yes," not a hedge (the positive-case probe succeeded).** The non-manipulative
discovery surface is an active, evidenced design field, not a void:
- **It is the empirically neutral baseline.** Chronological/non-engagement ordering is what the feed
  field-experiments use as the *control* that does NOT produce the engagement/opinion-shift harms;
  switching *to* algorithmic caused them, switching *back* did not (Guess et al., X feed algorithm,
  *Nature* 2026, **T4**; Meta 2020-election, *Science* 2023, **T4**).
- **It has live prior art.** "Better Feeds: Algorithms That Put People First" (Georgetown Knight–
  Georgetown Inst., 2025, **T3/T4**) argues feeds should optimize *stated preferences / long-term
  value* with *transparency + user control* instead of engagement; BONSAI (intentional feeds, CHI 2026,
  **T4**) shows users can "disentangle engagement from intent"; the Prosocial Design Network maintains a
  curated "what's working" library organized by **New_Public's Civic Signals** (Center for Media
  Engagement / Stanford PACS; 20,000 users; 14 signals across Welcome / Connect / Understand / Act,
  **T3/T4**). A "what's-in-progress" board ordered by recency/curation and built to *Welcome / Connect /
  Understand* (not *maximize-time*) is squarely within this evidenced, non-manipulative design space.

**The single design that best passes the beneficiary test (concrete spec):**

> **"The Workbench" — an opt-in, per-CDSO-scoped, chronological cross-project directory of
> work-in-progress, with a published ordering rule, an optional equity-weighted lift, an optional
> opt-in bridging *filter*, and a hard one-directional membrane to the validation layer.**

- **What it surfaces.** Projects/contributors who have **explicitly opted to be surfaced** (consent-to-
  surface, D.1 Sneaking mitigation): in-progress VCITE-bearing work, recent activity, and "looking for
  input" calls. Pull-based (the user browses/searches/subscribes); no push stream by default.
- **By what rule (the order).** **Default = reverse-chronological or transparent editorial curation**,
  with the rule *published and identical for everyone* (D.2 autonomy: seeable, not per-person). An
  **optional equity-weighted lift** may give exposure weight to under-surfaced projects (Finding C; the
  only Matthew-counteracting order), surfaced to users as an honest "newcomer/under-seen" lane, never as
  a "you are behind" signal. An **optional opt-in bridging FILTER** ("sort by: drawn cross-cluster
  validator interest") is available but NEVER the default, eyes-open to ~13.55% coverage + adverse
  selection (Finding B).
- **What is explicitly NOT built.** No engagement/predicted-click ranking; no leaderboard; no
  follower/subscriber *counts* shown as status; no virality/trending metric; no streaks/points/decay/
  countdowns (G7); no per-user retention-optimizing personalization (the hypernudge line, D.2); no
  re-engagement notifications beyond an opt-in calendar-cadence digest; no signal flowing *back* across
  the membrane into validation (constraint #2).
- **How the membrane to the identity/validation layer is bounded.** **One-directional, coarse, outward
  only** (R2 Finding A/E): the validation layer MAY publish a coarse non-identifying signal *to* the
  directory (e.g. "in-progress work exists on topic T"); the directory MUST NOT feed engagement signals
  *into* validation as inputs to tier/legitimacy. Enforced mechanically (R2's coarse-outward-only rule)
  and audited as a standing discipline — because membrane back-flow is a permanent temptation (P5;
  Round-3 §4.4 register-whiplash + polysemy-leakage). Register-clean: the directory's surfaces carry no
  ironic/affective framing that could leak into the sober validation UI (Round-3 §4.4 mitigation).
- **The mandatory instrument (Finding C).** A **published participation-concentration index** (share of
  exposure to the top decile vs bottom half) and a **self-selection-out cohort** (eligible-but-absent,
  segmented by a resource/visibility proxy), both treated as **HALT-review triggers** if concentration
  rises or the under-resourced are systematically absent. *Success is measured as REACH/discovery
  breadth + equity of who-gets-seen, NEVER as engagement volume and NEVER as legitimacy of validation*
  (constraint #2; R2 placebo-null posture).

**The Matthew-effect measured-outcome I would instrument (the one this axis most insists on):** the
**self-selection-out cohort** — *of all VCITE-citation-bearing projects/contributors eligible to appear,
the fraction that never opt into / never get surfaced in the directory, segmented by a
resource/visibility proxy, tracked over time alongside the exposure-concentration (Gini) index.* If the
under-resourced are systematically absent or the index climbs, the pool is amplifying advantage
*regardless of its raw reach numbers*, and that is the HALT signal. (This mirrors R0's directive that
"who self-selects OUT is a named, measured outcome," WLO:273, and R2's live-HALT posture.)

**Where a non-manipulative version does NOT exist (the honest negative half — triangulated).** A
**high-reach engagement engine** that bootstraps adoption by manufacturing attention does **not** have a
non-manipulative version. I looked across: (a) the dark-patterns taxonomy (engagement ranking is the
canonical Interface-Interference/Sneaking family, Mathur 2019, **T4**); (b) the hypernudge/autonomy
literature (per-user engagement reordering is "non-seeable" autonomy-bypassing manipulation by
definition, Lavazza/Frontiers 2023, **T4**); (c) the attention-economy foundations (an engine that
harvests-and-resells attention is the "attention merchant" model, Wu 2016, **T4/T5**; Simon 1971,
**T5**); (d) the feed field-experiments (engagement ranking produces opinion-shift + worse-feeling +
divisive amplification, Milli 2023 / Guess 2026, **T4**). **Null result:** none of these yields a
beneficiary-passing engagement-feed/leaderboard/virality metric. **Positive-case probe:** the only
attention surfaces that *do* pass are the non-engagement-optimized ones above (chronological/curated +
Civic-Signals/Better-Feeds design) — and they are, by every account, **low-reach**. So the honest
two-part verdict: a non-manipulative *directory* exists (yes); a non-manipulative *adoption-engine feed*
does not (no). The owner can have the first; the second is the forbidden thing wearing a friendly name.

**Confirmation-drift check (against PRE-ASSESSMENT).** P1 (non-manipulative pool exists only as opt-in
chronological/curated directory) **HELD**, and the negative-case probe *strengthened* rather than
softened it: I looked for a credible non-manipulative *ranked* feed and found none — bridging-with-
downrank is the closest, but IDEP owns no feed to downrank and the elevation-only half is null (B). P2
(bridging belongs in validation core, not the feed) **HELD** and was reinforced by Ovadya & Thorburn's
own statement that bridging is deployed as a *correction layer*, not initial discovery. P3 (every
attention-received ranking amplifies Matthew; only equity-weighting counteracts) **HELD**, confirmed by
the recsys popularity-bias survey (**T4**). P4 (leaderboard forbidden, no salvage) **HELD**. P5
(membrane is the deepest risk) **HELD** — promoted into the verdict as a standing discipline. No
material drift; the prior was not a comfortable answer, it was the supported one.

---

## SOURCE LEDGER (this file)

**Foundational / canonical (T5):**

| # | Source | Tier | Used for |
|---|---|---|---|
| 1 | Simon, H., *Designing Organizations for an Information-Rich World* (1971) — attention as the scarce resource | **T5** | A (foundational), E |
| 2 | Merton, R., *The Matthew Effect in Science*, *Science* 159(3810) (1968) — cumulative advantage | **T5** | C (foundational) |
| 3 | Costanza-Chock, S., *Design Justice* (MIT Press, 2020) + Design Justice Network Principles | **T5** | D.3 |
| 4 | Spencer, M.B., PVEST, *Development & Psychopathology* 9 (1997) — identity / stress-and-coping / environmental feedback | **T5** | A, D.4 |
| 5 | Brignull, H., *Deceptive Design / Dark Patterns* (2010–) — nudge-vs-dark-pattern beneficiary line | **T5** (originator) | A, D.2 |

**Peer-reviewed / primary (T4):**

| # | Source | Tier | Used for |
|---|---|---|---|
| 6 | Mathur et al., *Dark Patterns at Scale* (Proc. ACM HCI / CSCW, 2019) — 5-family taxonomy | **T4** | D.1 |
| 7 | Wojcik et al., *Birdwatch: Crowd Wisdom and Bridging Algorithms* (arXiv 2210.15723, 2022) | **T4** | A.(ii), B |
| 8 | Ovadya & Thorburn, *Bridging Systems* (Knight First Amendment Inst. / arXiv 2301.09976, 2023) — incl. their own open-problems/warnings | **T4** | A.(ii), B, C |
| 9 | Wack & Warren, *The Laziness of the Crowd: Effort Aversion…* (arXiv 2603.11120, Mar 2026) — adverse coverage selection | **T4** | B, C |
| 10 | *Prosocial Ranking Challenge* (N=9,386, 6 mo; arXiv 2603.19626) — elevation-only null; −0.038 SD worse | **T4** | A.(iii), B |
| 11 | Milli et al., *Engagement, User Satisfaction, and the Amplification of Divisive Content* (Knight First Amendment Inst., 2023) | **T4** | A.(iii) |
| 12 | Guess et al. / *The political effects of X's feed algorithm* (*Nature*, 2026) — algorithmic↑engagement+opinion-shift; chronological neutral | **T4** | A.(i), A.(iii), E |
| 13 | Meta 2020-election feed studies (*Science*, 2023) — chronological as control | **T4** | A.(i), E |
| 14 | LLM-augmented Community Notes coverage/latency (arXiv 2510.11423, 2025) — ~13.55% / 87.9% NMR | **T4** | B |
| 15 | Community-based fact-checking efficacy/latency (arXiv 2409.08781; 2307.07960, 2024) — ~50–62% / −15.3% cumulative | **T4** | B |
| 16 | *A Survey on Popularity Bias in Recommender Systems* (Springer UMUAI, 2024; arXiv 2308.01118) — Matthew amplification via feedback loop | **T4** | C |
| 17 | EquiRate / popularity-bias mitigation (PMC, 2025) — re-weighting counteracts, at a cost | **T4** | C |
| 18 | Lavazza & Giorgi, *Persuasive Technology… hypernudging out of mental self-determination* (Frontiers in AI, 2023) | **T4** | D.2 |
| 19 | Piccardi et al., *Reranking partisan animosity…* (*Science*, 2025) — downrank works; elevation-alone weak | **T4** | B (corpus) |
| 20 | BONSAI: *Intentional and Personalized Social Media Feeds* (CHI 2026) — disentangle engagement from intent | **T4** | E (positive-case) |

**Reputable secondary (T3):**

| # | Source | Tier | Used for |
|---|---|---|---|
| 21 | Wu, T., *The Attention Merchants* (2016) — harvest-and-resell attention model | **T3/T4** | A, E |
| 22 | *Better Feeds: Algorithms That Put People First* (Knight–Georgetown Inst., 2025) — optimize stated/long-term value, transparency, user control | **T3/T4** | E (positive-case) |
| 23 | New_Public *Civic Signals* (Center for Media Engagement / Stanford PACS) — 14 signals, Welcome/Connect/Understand/Act; 20,000 users | **T3/T4** | E (positive-case) |
| 24 | Nielsen, J., *Participation Inequality (90-9-1)* (NN/g, 2006) + empirical refinements | **T3** | C |
| 25 | Fogg, B.J., captology + its thin-ethics critiques (Stanford Persuasive Tech; secondary reviews) | **T3** | D.2 |

**Source-floor check (riskiest axis — STRICT).** ≥15 trusted: **25 distinct sources**, MET. ≥2 T5
foundational: **5** (Simon, Merton, Costanza-Chock, Spencer, Brignull), MET. ≥6 T4+: **~20 at T4/T5**,
MET. ≥3 from last ~3 years: **Ovadya&Thorburn 2023, Wack&Warren 2026, Prosocial RC, Milli 2023, Guess
2026, Meta/Science 2023, LLM-aug 2025, recsys survey 2024, EquiRate 2025, Lavazza 2023, Piccardi 2025,
BONSAI 2026, Better Feeds 2025** (≈13), MET. Round-3 corpus cited `R3C:` throughout; R0/WLO/FRAMEWORK
internal cites `file:line`.

**Negative-claim triangulation (the verdict's negative half: "no non-manipulative engagement-engine
feed exists").** Where I looked: dark-patterns taxonomy (#6), hypernudge/autonomy (#18), attention-
economy foundations (#1, #21), feed field-experiments (#11, #12, #13). Null result: none yields a
beneficiary-passing engagement-feed/leaderboard/virality metric. Positive-case probe: the surfaces that
DO pass are the non-engagement-optimized directory designs (#12/#13 control, #20, #22, #23) — confirming
the non-manipulative thing exists but is low-reach, so the null is specifically about the
*adoption-engine* feed, not about discovery surfaces in general.

**LLM-affect note.** Watched for completion bias at the verdict (the pull to declare a clean "yes"
because an opt-in directory is comforting) — ran the negative-case probe *against* P1 before settling,
and held the honest two-part split (directory yes / engine no). Watched for scope creep into R4's
adoption strategy — bounded E to "this pool is a discovery convenience, NOT an adoption engine" and
explicitly handed the adoption question to R4 rather than answering it. Watched for course-correction
recoil away from bridging (the corpus is hard on it) — kept the narrow opt-in-filter survival rather
than over-rejecting, because the evidence supports a *scoped* survival, not zero.

**Status: COMPLETE.** Core question answered (conditional yes, with honest negative half); design
specified (components, what's surfaced, by what rule, what's NOT built, membrane bound); Matthew-effect
measured-outcome named (self-selection-out cohort + concentration index, HALT-gating); all five tasks
(A–E) addressed; source floor cleared; file non-empty.
