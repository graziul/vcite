# A4 — Participation Satisfaction + Micro-Contribution Scaffolding (Deep Research)

**Agent:** A4-research · **Team:** vcite-geopulse-participation · **Date:** 2026-06-01
**Owner/property:** Chris Graziul / IDEP. **VCITE is IDEP property — never attribute to University of Chicago.**
**Charge:** Maximize satisfaction of interacting with the annotation/validation/forum interface, and lower
the activation energy for valuable micro-contributions (select a passage, validate, comment, suggest a
source) — **without** crossing the framework's bright line. Every mechanism beneficiary-tested:
`scaffolding | forbidden` ("who benefits if the user complies?": user → scaffolding; platform metrics →
manipulation, FORBIDDEN). Four mandatory lenses (BRIEF §7): empirical HCI/CSCW; motivation psychology;
commons/peer production; design-justice & dark-patterns.

**Source-tier convention** (ResearchOr): T5 = foundational/seminal or systematic review; T4 = peer-reviewed
empirical or authoritative book; T3 = reputable secondary (industry research lab, established practitioner);
T2 = journalism/blog by a named expert; T1 = anonymous/marketing. Load-bearing claims are T4+ and
verified against the actual source passage where feasible.

---

## INDEPENDENT PRE-ASSESSMENT (written before reading peer deliverables A1/A2/A3/A5/A6)

My slice is the one the BRIEF itself flags as riskiest, and I think that framing is correct for a precise
reason: the words "incentivize" and "scaffold micro-contributions" describe a design *intent* that the
entire dark-patterns and overjustification literature exists to warn against. The honest version of my
deliverable is not a clever list of ways to get more clicks that happen to stay legal — it is a sharp,
source-grounded account of (a) which interface affordances genuinely lower friction and raise competence
without bribing or pressuring, (b) which superficially attractive mechanisms are actually the forbidden
ones in disguise, and (c) the places where the *right* answer is "do less than you could."

Three tensions I expect to surface and will not paper over:

1. **The depth/weight badge is itself an extrinsic reward surface.** Pillars A and B make assurance-weighted
   validation *depth* visible. Self-Determination Theory's overjustification literature (Deci, Koestner &
   Ryan 1999) predicts that making a salient, contingent, quantified reward for an intrinsically motivated
   behavior can *reduce* the underlying motivation. The badge is content-epistemic by design (BRIEF §2.2),
   but a contributor watching "their" depth-number move is exactly the failure mode. This needs a direct
   mitigation, not a hand-wave.

2. **"Lowering activation energy" and "manufacturing engagement" share a mechanism — friction reduction —
   and differ only in beneficiary.** Removing a pointless confirmation dialog is scaffolding; removing the
   friction that gave a user a moment to decide *not* to act is manipulation. The beneficiary test is the
   only thing separating them and I have to apply it per-affordance, not per-category.

3. **The 90-9-1 rule is real but is routinely misused as a target to "fix."** The empirically defensible
   claim is that participation inequality is structural and persistent (Nielsen 2006; van Mierlo 2014); the
   *unethical* move is treating the 90% lurkers as a conversion funnel. I expect the right recommendation is
   to *reduce friction and raise legibility of value* for those who already want to act — and to explicitly
   refuse "lurker activation" framings that benefit platform metrics over people.

My prior, stated honestly so it can be checked: I believe a defensible menu exists, but it is *smaller* than
the BRIEF's enthusiasm implies, and several attractive mechanisms (progress bars toward a depth target,
"your validation moved the needle" notifications, contributor streaks) will land on the forbidden side. If I
finish and the forbidden list is short, that is a signal I have been captured by completion bias, not a
signal the design is clean. I will treat a thin forbidden list as a red flag against my own work.

I have not yet read A1/A2/A3/A5/A6. This assessment is mine alone.

---

## LENS 1 — Empirical HCI/CSCW on participation

### F1.1 — Participation inequality (90-9-1) is structural, persistent, and NOT a conversion funnel

Nielsen (2006, NN/G) [T5 foundational, verified via NN/G mirror + secondary] proposed that in most online
communities **~90% lurk, ~9% contribute occasionally, ~1% account for most contributions**; plotting
activity per user yields a Zipf/power-law curve. He attributes the first in-depth study to Will Hill at
Bellcore (early 1990s). Two consequences he names matter for us: (a) the active 1% are **demographically
and attitudinally unrepresentative**, so treating their output as "the community's voice" is biased; (b)
the cure is *not* eliminating inequality (impossible) but **reducing the cost of contribution** and adding
low-effort participation rungs (he cites edit-don't-create, reputation systems, and making participation a
side-effect of use).

Replication note (anti-sycophancy — I checked whether the rule is overstated): the exact 90/9/1 split is a
**rule of thumb, not a constant**. van Mierlo (2014), "The 1% Rule in Four Digital Health Social Networks,"
*J Med Internet Res* 16(2):e33 [T4 peer-reviewed empirical, DOI 10.2196/jmir.2966] measured four health
networks (n≈63,000) and found the *superusers* (top 1%) generated ~73-78% of content — i.e. participation
inequality is **real and if anything more extreme** in some communities, but the precise ratios vary. So the
defensible load-bearing claim is: *steep, persistent participation inequality is the empirical default; the
specific percentages are not.* (Garfield 2020 and multiple practitioner audits [T2/T3] argue the literal
90-9-1 is "fact-ish, not law" — consistent with this.)

**Design consequence for our system (beneficiary-tested):** the ethical lever is *lowering the cost and
raising the legibility of value* for people who already want to act — `scaffolding` (the user gets a cheaper
path to an action they chose). The forbidden inversion is treating the 90% as a metrics funnel to "convert"
— `forbidden` (platform engagement is the beneficiary; see Lens 4). I flag now that BRIEF item-2's word
"incentivize" must be read strictly as the former.

### F1.2 — The reader→contributor transition is driven by usability + low-stakes first acts, not rewards

Preece & Shneiderman (2009), "The Reader-to-Leader Framework," *AIS Transactions on HCI* 1(1):13-32 [T5
foundational, **verified against the authors' own PDF** at cs.umd.edu]. Verified claims:

- People move along **Reader → Contributor → Collaborator → Leader** via *legitimate peripheral
  participation* (Lave & Wenger 1991): "modest first steps... reporting bugs... small edits... that become
  larger and more frequent **as their confidence grows and they feel empowered and appreciated**." This is a
  direct competence/relatedness mechanism (ties to Lens 2).
- Their **Table 1 usability factors that motivate reading** include, verbatim: "Clear navigation paths so
  that users have **a sense of mastery and control**"; "**Universal usability** to support novice/expert...
  and **users with disabilities**"; "Support for newcomers through tutorials... FAQs, help, mentors." This
  is foundational HCI grounding for both (a) SDT competence/autonomy affordances and (b) the WCAG floor — a
  *seminal* source naming accessibility as a participation prerequisite, not an add-on.
- **First contributions are tiny and correction-shaped**: "Contributors often start by making a correction
  on a wiki, tagging a photograph, or rating a film." Strong support for designing the *lowest* rung of our
  micro-contribution ladder as a one-tap, low-judgment act (validate / agree), not "write a comment."

**Anti-sycophancy caveat on this very source:** the same paper also endorses mechanisms I will tag
`forbidden` downstream — it approvingly cites "rating systems capitalize on... people's desire to **stand
out in a crowd**," prolific-contributor leaderboards, and MVP-style recognition tiers. A 2009 framework
predates the dark-patterns critique. I take its *usability/peripheral-participation* findings as load-bearing
and explicitly **reject its recognition-tier/leaderboard suggestions** under the beneficiary test (Lens 4).
This is the BRIEF §8 discipline: name what a borrowed source does well AND its failure mode.

### F1.3 — Evidence-based design: contribution responds to specificity, ease, and uniqueness of ask

Kraut & Resnick et al. (2012), *Building Successful Online Communities: Evidence-Based Social Design* (MIT
Press) [T5 foundational, ch. "Encouraging Contribution"]. The book translates social-science theory into
testable **design claims**, each with cited evidence. The contribution chapter's robust, repeatedly-cited
claims (verified via the published design-claim summaries; full text is paywalled — see negative-claim note):
specific, explicit, **easy** requests outperform vague ones; people contribute more when they believe their
contribution is **unique/needed** (public-goods/social-loafing theory — diffusion of responsibility
*reduces* contribution, so making a specific person's specific input feel non-redundant raises it); and
goals that are specific and challenging-but-attainable increase contribution. **Beneficiary-tested:** a
*specific, low-effort, clearly-needed* ask ("this passage has 0 validations — do you agree it's supported?")
is `scaffolding` (it lowers the user's effort and clarifies where their input matters). The same machinery
becomes `forbidden` if "uniqueness" is manufactured as artificial scarcity/pressure (Lens 4, Cialdini).

> Negative-claim triangulation (BRIEF §13): I could not retrieve the *full* Kraut & Resnick text (MIT Press
> paywall; Google Books/Amazon previews only). I rely on the book's widely-reproduced design-claim list and
> its abstract, which I *did* read. I therefore cap any Kraut-specific quantitative claim at MODERATE
> confidence and do not attribute specific effect sizes to it. The qualitative design claims above are
> corroborated independently by Ling et al. (2005), "Using social psychology to motivate contributions to
> online communities," *JCMC* 10(4) [T4] — same authors' empirical Wikipedia/MovieLens field experiments.

---

## LENS 2 — Motivation psychology (SDT + the overjustification effect)

### F2.1 — SDT: the three needs map directly to the system's affordances

Ryan & Deci (2000), "Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social
Development, and Well-Being," *American Psychologist* 55(1):68-78 [T5 foundational, 80,000+ citations].
Intrinsically motivated behavior is sustained when three **basic psychological needs** are met:
**autonomy** (actions are self-endorsed/volitional), **competence** (feeling effective, producing desired
outcomes), **relatedness** (meaningful connection to others). Crucially for the "incentive" question, SDT's
sub-theory **Cognitive Evaluation Theory** holds that external events affect intrinsic motivation *through
their effect on perceived autonomy and competence*: events experienced as **informational/competence-
supporting enhance** intrinsic motivation; events experienced as **controlling undermine** it. This is the
theoretical engine behind F2.2 and is the test I apply to every proposed affordance: *does it read as
information that supports the user's own competence (OK), or as control/contingency (risk)?*

### F2.2 — The overjustification effect, with exact effect sizes (the core of my charge)

Deci, Koestner & Ryan (1999), "A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic
Rewards on Intrinsic Motivation," *Psychological Bulletin* 125(6):627-668 [T5 foundational meta-analysis,
128 studies; **verified against the primary PDF**, DOI 10.1037/0033-2909.125.6.627]. Verified findings:

| Reward type | Effect on free-choice intrinsic motivation (Cohen's d) | Direction |
|---|---|---|
| **Expected tangible rewards** | **d = −0.36** (CI −0.42, −0.30) | UNDERMINES |
| Engagement-contingent | d ≈ −0.40 | UNDERMINES |
| Completion-contingent | d ≈ −0.36 | UNDERMINES |
| Performance-contingent | d ≈ −0.28 | UNDERMINES |
| Unexpected / task-noncontingent tangible | ~0 | no effect |
| **Verbal rewards / positive feedback** | **d = +0.33** (free-choice), +0.31 (interest) | **ENHANCES** |

Verbatim conclusions: tangible rewards "offered for engaging in, completing, or doing well at a task were
**deleterious to intrinsic motivation**"; but "strategies that focus primarily on the use of extrinsic
rewards do, indeed, run a serious risk of diminishing rather than promoting intrinsic motivation" — *while*
"**verbal rewards enhance** versus diminish intrinsic motivation" when experienced informationally.

**This single table is the most important result in my deliverable.** It draws the line precisely:
- **Forbidden direction:** any *expected, contingent, quantified* reward tied to the contribution act —
  points, depth-targets a user can chase, completion badges-as-trophies, streaks. These are exactly
  engagement/completion-contingent tangible rewards; the meta-analysis predicts they **crowd out** the
  intrinsic civic motivation (caring about accurate records of one's community) that we most want.
- **Scaffolding direction:** *informational, competence-supporting, non-contingent* feedback — "your
  validation was recorded," "3 people have now corroborated this passage," sincere context about *why*
  the contribution mattered. Positive feedback that is informational (not controlling) **enhances**
  intrinsic motivation (d = +0.33). This is the empirical license for the system to acknowledge
  contributions *without* rewarding them.

The design knife-edge (and the answer to BRIEF charge #3): the assurance-weighted depth badge is safe **iff
it is framed as information about the content's epistemic state, never as the contributor's score or as a
target to move.** More in F2.3 and the Synthesis.

### F2.3 — Overjustification, applied to the depth/weight badge (direct answer to charge #3)

The risk is concrete and CET-predicted: if a contributor perceives "my action made *the number* go up" as
the salient outcome, the validation act becomes **completion-contingent** on a quantified reward → d≈−0.36
crowding-out. Mitigations grounded in the same literature:

1. **Attribute the number to the content, not the actor.** The badge says "this passage: depth 2.1, corrob-
   orated by 2 peer-reviewed + 4 community" — a property of the *claim*. It must never say "you: 47 points"
   or surface a personal running total at the moment of action. (CET: keep it informational about the task,
   not controlling of the person.)
2. **No contingency cue at the point of action.** Do not show "+0.1 added!" animation tied to the user's
   click. Acknowledge with *informational* feedback ("recorded; this passage now shows 2 corroborations"),
   which is the d=+0.33 enhancing form, not the d=−0.36 contingent-reward form.
3. **No personal target/progress-to-reward.** No "2 more validations to reach Trusted." That is textbook
   completion-contingency.
4. **Self-only, non-comparative contribution log** (already in FRAMEWORK §7) — evidence of self-determined
   participation (PVEST emergent identity), not a leaderboard. SDT-consistent: supports competence narrative
   without inter-personal controlling comparison.

I will carry forward an **open tension** (not resolved here): even content-attributed depth can be *read*
as a personal scoreboard by a motivated user, and we cannot fully control reading. Best available answer is
(1)-(3) plus never ranking contributors; residual risk is real and I rate it MODERATE, not eliminated.

---

## LENS 3 — Commons / peer production

### F3.1 — Ostrom's eight principles: the validation layer is a common-pool resource and should be governed as one

Ostrom (1990), *Governing the Commons: The Evolution of Institutions for Collective Action* (Cambridge UP)
[T5 foundational, Nobel 2009; **eight principles verified verbatim** via canonical formulation]. The eight:
(1) clearly defined boundaries; (2) congruence between rules and local conditions; (3) **collective-choice
arrangements** — "most individuals affected by the operational rules can participate in modifying the
operational rules"; (4) monitoring by accountable monitors who are the appropriators; (5) **graduated
sanctions**; (6) **conflict-resolution mechanisms** — "rapid access to low-cost local arenas"; (7) minimal
recognition of rights to organize; (8) nested enterprises (polycentric).

**Why this matters for participation/satisfaction (not just governance):** Principles 3, 4, and 6 are
*participation-design* claims, not only governance claims. Ostrom's evidence is that commons where
participants **help write the rules** (3) and have **low-cost local conflict resolution** (6) sustain
contribution; those without them collapse to free-riding. Mapped to our system:
- The community setting the **weight ladder, category definitions, and review cadence** (FRAMEWORK §7,
  APCG §8.2) IS collective-choice arrangement (P3) — and it is also *the* motivational lever SDT calls
  autonomy. This is a rare case where the commons literature and motivation psychology converge on the same
  affordance: **letting participants shape the rules is simultaneously good governance (Ostrom P3) and the
  strongest non-extractive participation driver (SDT autonomy).** `scaffolding`.
- The per-passage **forum + accepted-revision history** (Pillar C) is the "low-cost local arena" for conflict
  resolution (P6). Designing it as restorative dialogue (per FRAMEWORK §5 / PVEST), not adjudication, keeps
  it floor-compatible. `scaffolding`.
- **Graduated sanctions (P5)** is a caution for us: Ostrom's sanctions are community-administered and
  *graduated*, not platform-automated punishment. Any moderation must be community-owned and restorative,
  never an automated reputation-decay penalty (which Lens 4 + PVEST forbid). I flag this as a constraint A3
  must honor.

### F3.2 — Benkler: commons-based peer production runs on intrinsic + social-psychological motivation, and is *spoiled* by money

Benkler (2006), *The Wealth of Networks: How Social Production Transforms Markets and Freedom* (Yale UP)
[T5 foundational; and Benkler & Nissenbaum (2006), "Commons-based Peer Production and Virtue," *J Political
Philosophy* 14(4) — T4]. Core verified claims: large-scale peer production (Wikipedia, FOSS) is coordinated
without price signals or managerial command, via **modular, fine-grained, low-cost-to-contribute** tasks
("granularity") and a **diverse motivational mix** (intrinsic pleasure, social-psychological reward,
reputation, belonging). Benkler explicitly warns that **introducing money/extrinsic rewards can *crowd out*
the social-psychological motivations** that drive peer production — converging independently with Deci-
Koestner-Ryan (F2.2) from the economics/legal side. Design consequences:
- **Granularity is the master friction lever.** The single most-supported cross-disciplinary finding here:
  break the contribution into the *smallest meaningful unit* (validate one passage; agree/disagree;
  one-line note). This is Benkler's granularity, Preece-Shneiderman's "modest first steps," Kraut's "easy
  specific ask," and Nielsen's "lower the cost" — four lenses, one conclusion. `scaffolding`.
- **Modularity:** independent contributions that don't require coordinating with others lower activation
  energy (you can validate a passage without joining a discussion). `scaffolding`.
- **No money / no monetized reward.** Benkler's crowding-out warning ratifies the framework's no-payment,
  no-monetized-trophy stance. `forbidden` to attach any monetary or monetizable reward to contribution.

### F3.3 — Sociocracy / consent: lower the bar from "agreement" to "no objection"

Sociocracy / Sociocracy 3.0 and consent-based decision-making (Buck & Villines 2007, *We the People*;
Rau & Koch-Gonzalez 2018, *Many Voices One Song*) [T4 practitioner-foundational]. The load-bearing
mechanism: decisions proceed by **consent ("no remaining objections") rather than consensus ("active
agreement")** — a *lower activation energy* for collective decision that is also less coercive. Applied to
our forum/revision layer: a proposed revision can advance on **"no objection within the window"** rather
than requiring active votes from everyone — but (critical, ties to FRAMEWORK §4) the window must be
**non-terminal** (a contest can be filed after), or "no objection" becomes manufactured time-pressure
(Lens 4 nagging). With the non-terminal fix: `scaffolding` (lowers the bar to collective progress while
preserving the right to object). Without it: `forbidden` (loss-aversion countdown).

---

## LENS 4 — Design-justice & dark-patterns critique (stress-testing my OWN recommendations)

### F4.1 — Gray et al.'s taxonomy: my recommendations checked against the five strategies

Gray, Kou, Battles, Hoggatt & Toombs (2018), "The Dark (Patterns) Side of UX Design," *CHI '18*
[T4 peer-reviewed, ACM; **definitions verified against the primary PDF**, DOI 10.1145/3173574.3174108].
Dark patterns are where "**user value is supplanted in favor of shareholder value**." Five strategies
(verbatim): **Nagging** (redirection of expected functionality persisting beyond one+ interactions);
**Obstruction** (making a process harder than it needs to be, to dissuade an action); **Sneaking** (hiding/
delaying info relevant to the user); **Interface Interference** (manipulating the UI to privilege certain
actions — *includes Preselection, Aesthetic Manipulation, **Toying with Emotion**, **False Hierarchy***);
**Forced Action** (requiring an action to access functionality — **and the paper explicitly lists
*Gamification* and *Social Pyramid* under Forced Action**).

**This is the stress-test the BRIEF demanded I run on myself. Two findings cut against my own slice:**

1. **Gray et al. classify *Gamification* as a Forced-Action dark-pattern technique.** This is a direct hit
   on any reading of "incentivize micro-contributions" as points/levels/streaks. It is *primary-source
   evidence* that the gamified-engagement reading of BRIEF item-2 is a documented dark pattern. My forbidden
   list (below) must explicitly name gamification, and I rate the risk of accidentally importing it HIGH if
   the depth badge is allowed to drift into a contributor score (links to F2.3).
2. **The Uber "income targeting" nagging example is structurally identical to a naive validation window.**
   Gray et al.'s nagging exemplar: Uber prompts a driver trying to stop to "continue to reach an arbitrary
   goal," exploiting income-targeting. A validation window that says "contest closes in 48h — act now" is
   the *same lever* (loss-aversion toward an arbitrary deadline). This independently confirms FRAMEWORK §4's
   own self-critique. The non-terminal-window fix (F3.3) is what moves it from `forbidden` to borderline.

### F4.2 — Mathur et al.: the asymmetry/covertness test, and a caution on "social proof"

Mathur, Acar, Friedman, Lucherini, Mayer, Chetty & Narayanan (2019), "Dark Patterns at Scale: Findings from
a Crawl of 11K Shopping Websites," *PACM HCI / CSCW* [T4 peer-reviewed, Princeton; verified via arXiv
1907.07032]. From ~53K product pages they found **1,818 dark-pattern instances, 15 types in 7 categories**,
and offer a **diagnostic taxonomy** of *attributes*: **asymmetric, covert, deceptive, information-hiding,
restrictive** (and whether it exploits a known cognitive bias). This gives me an operational test to run on
each affordance: *is it asymmetric (opting in easier than opting out)? covert (hidden mechanism)? deceptive?
information-hiding? restrictive?* If yes to any → `forbidden`. Specific cautions for our system:
- **"Social proof"** (e.g., "12 people validated this") is one of Mathur et al.'s flagged categories when it
  manufactures activity. Verdict is **conditional**: showing *true* corroboration counts as content-epistemic
  information is `scaffolding` (it's the depth signal itself); showing it to *pressure* a user to conform
  ("join 12 others") is `forbidden`. The line is framing + truthfulness, exactly Mathur's covert/deceptive
  test.
- **Low-stock / scarcity / countdown** equivalents → `forbidden` (this is the validation-window trap again).
- **Confirmshaming** (guilt-tripping the "no" option) → `forbidden`; ties to PVEST "not right now = zero-
  penalty, no explanation field."

### F4.3 — Costanza-Chock: who designs, who benefits, and the matrix of domination

Costanza-Chock (2020), *Design Justice: Community-Led Practices to Build the Worlds We Need* (MIT Press)
[T5 foundational, open-access]. The Design Justice network principles center **those who are normally
marginalized by design**, treat community members as **experts**, and judge design by whether it
**sustainably heals or reproduces the matrix of domination**. Two load-bearing applications:
- **The beneficiary test IS a design-justice test.** "Who benefits if the user complies?" is the operational
  form of Costanza-Chock's "who participates, who benefits, who is harmed?" My entire `scaffolding|forbidden`
  tagging is grounded here. `scaffolding` mechanisms route benefit to the user/community; `forbidden` ones
  route it to platform metrics — Design Justice principle that design should be **led by and benefit the
  community**.
- **Accessibility is a justice issue, not a checkbox.** Costanza-Chock (a nonbinary, disabled scholar)
  centers disabled users; this grounds the BRIEF's WCAG 2.1 AA floor as a *participation-equity* requirement:
  an inaccessible validation overlay *excludes* exactly the marginalized reviewers the system claims to
  center. Pairs with Preece-Shneiderman's "universal usability" (F1.2). Every affordance in my menu must
  meet WCAG 2.1 AA (esp. 1.4.1 use-of-color: never intensity/opacity alone; 1.4.3 contrast; 2.1.1 keyboard;
  4.1.2 name/role/value for the badge and selection control). `scaffolding` floor; non-negotiable.

> Anti-sycophancy check on Lens 4: I deliberately used this lens to attack my own deliverable, and it landed
> two real hits (gamification-is-a-dark-pattern; window-is-income-targeting). That is the BRIEF §5 discipline
> working as intended — not manufactured, since both trace to verified primary-source definitions.

### F4.4 — Recent (2023-2025) dark-patterns evidence: manipulation works even when users notice it

Gray, Mathur, et al. and the NSF dark-patterns workshops (2023-2024) [T4, CHI '23 Extended Abstracts, DOI
10.1145/3544549.3583173; *Internet Policy Review* 2024]. The load-bearing recent finding (verified via the
ACM/IPR abstracts): users report being **"definitely manipulated, even when aware of it"** — dark patterns
**override awareness and autonomy**, so "the user could have noticed" is *not* a defense. Regulatory bodies
(FTC 2022 staff report; EU DSA Art. 25; California CPRA) now treat dark patterns as actionable. **Implication
for our design:** transparency alone does not neutralize a manipulative mechanism — if the *structure* is
loss-aversive or asymmetric, disclosing it does not make it `scaffolding`. This kills the tempting defense
"the countdown is fine because we tell users it's non-binding." The fix must be structural (non-terminal
window), not a disclosure label. Recent + directly stress-tests my own menu → satisfies BRIEF §7 recency.

---

## PRIOR ART (BRIEF §8) — what each does well + its named failure mode

### F5.1 — Community Notes / Birdwatch: bridging is brilliant; coverage and latency are the failure modes

*From Birdwatch to Community Notes... four years of community-based content moderation* (arXiv 2510.09585,
v2 2025/2026) [T4, systematic review + curated dataset; **figures verified against the paper HTML**]; X's
own published algorithm description [T3 primary-operator].

**What it does well (borrow this):** **bridging-based ranking** — a note is shown "helpful" only if rated
helpful by contributors who **normally disagree** (placed on an opinion spectrum by rating history). This is
the single best anti-Sybil, anti-brigading idea in the prior art: it rewards *cross-perspective* agreement
instead of majority/popularity, which is exactly what an assurance-weighted validation layer wants (it
resists a faction inflating depth). Highly relevant to Pillars B/C.

**Documented failure modes (verified, must be named per BRIEF §8):**
- **Coverage is low:** only **8.3% of all notes** ever reach "helpful"; **87.7% stay in "Needs More
  Ratings."** Only 13.55% of posts with a proposed note ever get a helpful one.
- **Latency:** ~**15h median to publish** (post has reached ~80% of its audience by then); ~75.5h to attach,
  by which **96.7% of reposts already occurred.** Bridging is *slow* because it needs cross-group ratings.
- **Polarization gameability/failure:** "the more polarising the content... the less likely accurate notes
  are to receive helpful status" — **74% of accurate 2024 US-election notes were never shown.**

**Lesson for our system (beneficiary-tested):** adopt bridging as the *weighting* principle (cross-tier /
cross-perspective corroboration raises depth more than same-group piling-on) — `scaffolding`. But **do NOT
replicate the binary published/not-published gate** that produces 87.7% invisibility; our overlay shows
*graduated* depth (faint→solid), so a passage with low cross-perspective agreement still shows *some* signal
rather than vanishing. And **never** add speed-pressure to compensate for bridging latency — that reintroduces
the countdown dark pattern. The coverage problem also tempers BRIEF charge #4: even the best-resourced
bridging system converts a *small* fraction; our realistic target is modest (see Synthesis §C).

### F5.2 — Other passage-level / deliberation prior art (concise; each with failure mode)

[T3/T4 mix — operator docs + secondary literature; not all independently re-verified, capped MODERATE]
- **Hypothes.is** (W3C-Annotation, open). *Does well:* standards-based passage anchoring (the model VCITE
  targets extend). *Failure mode:* thin native reputation/quality signal — annotations are flat; no
  assurance weighting. We add the weighting it lacks.
- **Stack Overflow** (reputation + close/flag). *Does well:* graduated privileges earn trust; specific,
  answerable asks. *Failure mode:* reputation becomes a **sticky elite** (FRAMEWORK §2.5 fork-ii) and
  newcomer-hostile gatekeeping; gamified rep drives status-chasing — the overjustification risk made real.
  We take "earn trust by current work," reject the permanent-elite leaderboard.
- **PubPeer** (post-publication peer critique). *Does well:* pseudonymous, evidence-first critique culture.
  *Failure mode:* can skew adversarial/"gotcha"; low positive-contribution affordances. We pair critique
  with restorative framing (FRAMEWORK §5).
- **Wikipedia talk pages + immutable edit history.** *Does well:* transparent, durable revision provenance
  (model for Pillar C's accepted-revision history). *Failure mode:* talk-page norms are opaque to newcomers
  (high activation energy) and coverage gaps reflect who shows up (90-9-1 bias). We keep the history, lower
  the entry bar.
- **Pol.is / vTaiwan** (already in FRAMEWORK §1A). *Does well:* surfaces consensus across divides
  (bridging-adjacent, predates Community Notes). *Failure mode:* needs facilitation + critical mass; cold-
  start is hard. Relevant as the deliberation analogue, not the per-passage unit.
- **C2PA / Content Credentials** (provenance UX). *Does well:* makes provenance legible without scoring
  people. *Failure mode:* provenance ≠ truth (a faithfully-recorded false claim still shows valid
  provenance); adoption/tooling friction. Model for "show the chain, don't rank the person."

---

## DELIVERABLE 2 — SDT autonomy/competence/relatedness → specific UI affordances in THIS system

Mapping Ryan & Deci's three needs (F2.1) to the concrete surfaces named in the BRIEF: the **selection
action**, the **badge** (Pillar B), the **validation-layer overlay** (Pillar A), the **per-passage forum**
(Pillar C). Each affordance is beneficiary-tagged. (Citations: SDT = Ryan & Deci 2000; CET = DKR 1999;
granularity = Benkler 2006; collective-choice = Ostrom 1990 P3.)

| SDT need | What satisfies it (theory) | Concrete affordance in THIS system | Tag |
|---|---|---|---|
| **Autonomy** (self-endorsed, volitional) | Choice, no coercion, control over engagement | **Reader freely selects ANY passage** (not a forced queue); "Not right now" = one penalty-free click; validation is an opt-in toggle; **community sets the rules** (weight ladder, categories) = Ostrom P3; persistent opt-outs | `scaffolding` |
| **Competence** (feeling effective) | Optimal challenge, **informational** feedback, visible effect | **Granular first rung** (one-tap "agree this is supported"); *informational* confirmation ("recorded; passage now shows 2 corroborations" — the d=+0.33 form, NOT a contingent reward); clear navigation = "sense of mastery and control"; tooltips that teach the badge | `scaffolding` |
| **Relatedness** (connection, mattering) | Belonging, being seen by a community one identifies with | **Per-passage forum** as low-stakes dialogue; seeing that *real people who care about the same neighborhood* corroborated a passage (community-testimony source); restorative (not adversarial) revision discussion | `scaffolding` |

**The CET guardrail across the whole table:** every feedback element must read as *information about the
content state*, never as *control of the person*. The same "2 corroborations" string is `scaffolding` when
framed as the passage's epistemic state and `forbidden` when reframed as "you're 1 away from a badge."
Framing is the entire difference (F2.2), and it is *why* a depth signal can exist at all without triggering
overjustification — informational competence-support, not contingent reward — **provided** charge #3's
mitigations (F2.3) hold.

**Relatedness has a hard limit here:** per-passage pseudonymity is a HARD requirement (BRIEF §2.1), so
relatedness must be built **without persistent cross-passage identity**. Durable relatedness (recognizing
the same person over time) is the usual mechanism, and we forbid it. The floor-compatible substitute is
*content-centered* relatedness (connection to the shared object — the neighborhood's record — and to the act
of caring for it), not *person-centered* relatedness. I rate content-centered relatedness as a participation
driver UNCERTAIN (MODERATE confidence): weaker than reputational relatedness, but the only version compatible
with the pseudonymity requirement. A3 owns the identity model; flagged as a cross-deliverable dependency.

---

## DELIVERABLE 1 — THE MENU (every mechanism beneficiary-tested: `scaffolding | forbidden`)

Beneficiary test (FRAMEWORK §1B/§6; Costanza-Chock 2020): **who benefits if the user complies?** User/
community wellbeing → `scaffolding`. Platform activity metrics → `forbidden`. Unverified items capped MODERATE.

### Group 1 — Lower activation energy for the FIRST micro-contribution (select / validate / suggest)

| # | Mechanism | Beneficiary → Tag | Reason + citation |
|---|---|---|---|
| M1 | **One-tap "agree this is supported / corroborate"** on a selected passage (lowest rung) | User → `scaffolding` | Granularity / peripheral participation; smallest meaningful act. (Benkler 2006; Preece-Shneiderman 2009; Nielsen 2006) |
| M2 | **Selection-as-target frictionless**: highlight → lightweight popover (validate · comment · suggest source) | User → `scaffolding` | Removes pointless friction from a chosen action; specific easy ask. (Kraut & Resnick 2012; Ling 2005) |
| M3 | **Informational confirmation after acting** ("recorded — passage now shows 2 corroborations") | User → `scaffolding` | Competence-supporting *verbal* feedback, the d=+0.33 enhancing form. (DKR 1999; Ryan & Deci 2000) |
| M4 | **"Needs corroboration" surfacing** — depth-0 passages gently discoverable, framed as "where input is needed," never a quota | User/community → `scaffolding` | Specific + non-redundant ask raises contribution. (Kraut & Resnick 2012) |
| M5 | **Worked-example / first-run tooltip** teaching what validation means + what the badge encodes | User → `scaffolding` | Support-for-newcomers usability factor; competence. (Preece-Shneiderman 2009, Table 1) |
| M6 | **Suggest-a-source** as a structured low-effort field (paste URL/DOI → auto-resolve via VCITE) | User/community → `scaffolding` | Lowers effort on a high-value act; reuses VCITE tooling. (Benkler granularity) |

### Group 2 — Maximize *satisfaction* of interacting with the interface

| # | Mechanism | Beneficiary → Tag | Reason + citation |
|---|---|---|---|
| M7 | **Fast, legible, WCAG 2.1 AA interface** (keyboard-navigable selection, screen-reader-labeled badge, never color/opacity alone) | User → `scaffolding` (floor) | Universal usability = participation prerequisite + justice issue. (Preece-Shneiderman 2009; Costanza-Chock 2020; WCAG 1.4.1/1.4.3/2.1.1/4.1.2) |
| M8 | **Sense of mastery/control**: clear navigation, ToC scroll-spy, predictable drawer behavior | User → `scaffolding` | "Clear navigation paths so users have a sense of mastery and control." (Preece-Shneiderman 2009) |
| M9 | **Make the depth signal genuinely informative** (tier breakdown; what corroborated it) so reading it is *useful* | User → `scaffolding` | Satisfaction from real epistemic information; competence. (Ryan & Deci 2000) |
| M10 | **Restorative, well-facilitated forum tone** (templates that invite evidence, not combat) | User/community → `scaffolding` | Relatedness + psychological safety. (Edmondson 1999; Tronto 1993; FRAMEWORK §5) |

### Group 3 — Make value LEGIBLE (recognition without reward) — the highest-risk group

| # | Mechanism | Beneficiary → Tag | Reason + citation |
|---|---|---|---|
| M11 | **Self-only contribution log** ("what you've contributed," never ranked) | User → `scaffolding` | Emergent-identity evidence of self-determined participation. (PVEST C4; FRAMEWORK §7) |
| M12 | **Content-attributed depth badge** (property of the passage, never "your score") | Content/community → `scaffolding` *iff F2.3 holds* | Informational, not contingent reward. (DKR 1999; CET) — **conditional**; drifts to `forbidden` if personalized. |
| M13 | **Bridging-weighted depth** (cross-perspective corroboration counts more than same-group piling-on) | Community → `scaffolding` | Anti-brigading; rewards genuine cross-view agreement. (Community Notes 2025 — borrow mechanism, not its binary gate) |

### Group 4 — FORBIDDEN (benefit platform metrics; named so they are not accidentally built)

| # | Mechanism | Beneficiary → Tag | Reason + citation |
|---|---|---|---|
| F-a | **Points / XP / levels / contributor scores** | Platform → `forbidden` | Engagement/completion-contingent reward; crowds out intrinsic motivation (d≈−0.36); gamification is a documented dark pattern. (DKR 1999; Gray et al. 2018 "Forced Action: Gamification") |
| F-b | **Leaderboards / top-contributor rankings** | Platform → `forbidden` | Controlling social comparison; sticky-elite (SO failure mode); violates PVEST no-leaderboard. (Ryan & Deci 2000; FRAMEWORK §7) |
| F-c | **Streaks / daily-login / decay timers** | Platform → `forbidden` | Loss-aversion variable reward; PVEST forbids; "no-decay-on-absence." (Brignull; FRAMEWORK §6-7) |
| F-d | **Countdown / "act now" validation-window pressure** | Platform → `forbidden` | Income-targeting nagging (Uber exemplar); loss aversion. Fix = non-terminal window. (Gray et al. 2018; FRAMEWORK §4) |
| F-e | **Confirmshaming / friction-padded exit** | Platform → `forbidden` | Confirmshaming + obstruction; violates one-click "not right now." (Mathur et al. 2019; PVEST) |
| F-f | **"Join 12 others who validated" social-proof pressure** | Platform → `forbidden` | Manufactured social proof to drive conformity (vs. truthful corroboration *count* = M12). (Mathur et al. 2019; Cialdini 1984) |
| F-g | **Variable-ratio rewards / surprise unlocks** | Platform → `forbidden` | Slot-machine reinforcement; canonical manipulation. (Brignull; Schüll 2012) |
| F-h | **Notification guilt** ("you haven't validated in 5 days") | Platform → `forbidden` | Nagging + guilt; exploits relatedness against the user. (Gray et al. 2018; FRAMEWORK §7) |
| F-i | **Personal progress-to-reward bars** ("2 more to reach Trusted") | Platform → `forbidden` | Completion-contingency — the exact overjustification trigger. (DKR 1999) |

---

## DELIVERABLE 3 — Does the depth/weight badge risk overjustification? (direct answer)

**Yes, it is a real risk, and it is the central design hazard of this entire feature.** The mechanism (F2.3):
Cognitive Evaluation Theory predicts that if a contributor experiences "my action moved *the number*" as the
salient, contingent outcome, the intrinsically-motivated civic act (caring about an accurate record of one's
community) becomes a completion-contingent quantified reward → DKR 1999 predicts crowding-out at d≈−0.36.

**Recommended mitigations (ranked; all grounded in CET/DKR):**
1. **Content-attribution, not actor-attribution.** The number is always a property of the passage ("this
   passage: depth 2.1") — never "you: 47." (Highest-leverage; without it, M12 flips to `forbidden`.)
2. **No contingency cue at the moment of action.** Informational confirmation ("recorded; now 2
   corroborations"), never a "+0.1!" reward animation tied to the click. (Turns the d=−0.36 form into the
   d=+0.33 form.)
3. **No personal target/progress-to-reward.** Ban "2 more to reach Trusted" (F-i).
4. **Never rank contributors** against each other (no leaderboard, F-b).
5. **Self-only log framed as "what you contributed," not "what you owe."** (PVEST C4.)

**Residual risk (honest):** even content-attributed depth *can be read* as a personal scoreboard by a
motivated user, and reading cannot be fully controlled. The mitigations reduce but do not eliminate this. I
rate residual overjustification risk **MODERATE** (not eliminated). The kill-test signal A6/the pre-mortem
should watch for: contributors talking about "their" depth or gaming validations to move numbers — if that
appears, the badge has drifted to the forbidden side and should be de-personalized further or made less
prominent at the point of action.

---

## DELIVERABLE 4 — The 90-9-1 reality: what is *ethically* achievable

**The honest frame (F1.1):** steep participation inequality is the structural default (Nielsen 2006; van
Mierlo 2014 found top-1% generating 73-78% in health communities). It is **not** a defect to "fix" by
conversion-funneling the 90% — that framing makes platform metrics the beneficiary (`forbidden`).

**What is ethically achievable (and what is not):**
- **Achievable — lower friction for those who already want to act.** Granularity (M1), frictionless
  selection (M2), informational feedback (M3) measurably ease the reader→contributor step (Preece-Shneiderman
  2009; Benkler 2006). This shifts the *margin* — some occasional-9% and a few lurkers act once — without
  manipulation. Realistic magnitude: **modest.** Even Community Notes, heavily resourced, gets only 8.3% of
  notes to "helpful" (F5.1). I will not promise a dramatic ratio shift; claiming one would be the
  manufactured-success anti-pattern.
- **Achievable — make value legible so the act feels worthwhile** (M9, M11): competence/relatedness support,
  not reward.
- **Achievable — autonomy via collective-choice** (Ostrom P3): communities that co-author the rules
  participate more *and* more legitimately. This is the strongest ethical lever and it is the same one SDT
  and Ostrom both name.
- **NOT the goal — maximizing the contribution count.** The framework's beneficiary test and the
  overjustification evidence both say: optimize for *quality, safety, and self-determined participation*, not
  volume. A smaller number of genuine, safe, cross-perspective validations beats a large number of
  pressure-driven ones (and bridging, F5.1, explicitly values cross-perspective over volume).
- **Two options with tradeoffs** (BRIEF §5 convergence):
  - *Option A — minimal-nudge:* only friction-reduction + informational feedback (M1-M3, M7-M9). **Tradeoff:**
    safest on the bright line; slowest coverage growth; depth may stay sparse (the 87.7%-invisible risk).
  - *Option B — minimal-nudge + active "needs-corroboration" surfacing (M4) + bridging-weighted depth (M13).*
    **Tradeoff:** better coverage of under-validated passages and better resistance to brigading; M4 must be
    framed as "where input is needed" not a quota or it risks nagging. **Recommended: Option B**, because the
    coverage problem (F5.1) is real and M4/M13 address it without crossing the line — *provided* M4's framing
    is audited (A6) and the window stays non-terminal.

---

## DELIVERABLE 5 — CONVERGENCE: ranked shortlist + explicit forbidden list

### Ranked scaffolding shortlist (do these; ordered by leverage × safety)

1. **Granular one-tap first rung (M1) + frictionless selection (M2).** Highest cross-disciplinary support
   (four lenses agree); lowest bright-line risk. The core of "lower activation energy."
2. **WCAG 2.1 AA + mastery-supporting navigation (M7, M8).** Participation-equity floor; non-negotiable;
   also a satisfaction driver.
3. **Community-authored rules = autonomy (Ostrom P3 / SDT autonomy).** Strongest *legitimate* participation
   lever; doubles as governance.
4. **Informational (non-contingent) confirmation (M3) + genuinely informative depth signal (M9).** The
   d=+0.33 enhancing form; satisfaction without reward.
5. **Content-attributed, bridging-weighted depth badge (M12 + M13), with F2.3 mitigations.** Conditional;
   the feature's value *and* its central hazard — ship only with the de-personalization guardrails.
6. **Self-only contribution log (M11) + restorative forum (M10).** Emergent-identity + relatedness within
   the pseudonymity limit.
7. **"Needs-corroboration" surfacing (M4) + structured suggest-a-source (M6).** Coverage levers; M4 framing
   must be audited.

### Explicit FORBIDDEN list (do NOT build; the bright line)

Points/XP/levels/scores (F-a) · leaderboards/rankings (F-b) · streaks/login-decay timers (F-c) · countdown/
"act-now" window pressure (F-d) · confirmshaming/friction-padded exit (F-e) · manufactured social-proof
pressure (F-f) · variable-ratio/surprise rewards (F-g) · notification guilt (F-h) · personal
progress-to-reward bars (F-i). **Unifying rule:** any mechanism whose beneficiary is platform activity, or
that exploits loss aversion / variable reward / social comparison / guilt, regardless of framing — because
disclosure does not neutralize a manipulative *structure* (F4.4).

### Tradeoffs carried forward (not papered over)

- **Pseudonymity vs. relatedness/reputation** — content-centered relatedness is weaker than person-centered;
  accepted cost of the hard pseudonymity requirement (A3's domain).
- **Coverage vs. bright line** — bridging is slow and low-coverage (F5.1); graduated overlay + M4 mitigate
  but cannot fully solve without crossing into pressure.
- **Depth badge: value vs. overjustification** — the same feature that makes validation legible is the one
  that can crowd out intrinsic motivation; MODERATE residual risk after mitigations.

---

## OPEN QUESTIONS (for orchestrator / A6 / second-round)

1. **Empirical magnitude of the ethical ratio shift is unknown for THIS context.** No source measures
   friction-reduction effects on civic policing-data validation specifically. Treat all "shifts the margin"
   claims as MODERATE; the §6 kill-test is the real evidence.
2. **Can content-centered relatedness sustain participation without persistent identity?** UNCERTAIN; weaker
   than reputational relatedness; depends on A3's per-passage display design.
3. **Does M4 ("needs corroboration") cross into nagging at scale?** Framing-dependent; A6 should audit the
   exact copy and surfacing frequency against the Gray et al. nagging definition.
4. **Bridging weighting needs a concrete formula** that resists Sybil/brigading without the binary-gate
   coverage collapse — A2/A5 integration question; F5.1 gives the design constraint, not the formula.
5. **Calibration of the weight ladder** (BRIEF §3) interacts with overjustification: if "reputation-bearing"
   weight becomes a visible personal target, it re-imports F-i. Cross-check with A2/A3.

---

## SOURCES (Author, Year — tier — link; ✓ = load-bearing claim verified against the source passage)

**Tier-5 foundational / systematic review (≥2 required — 8 present):**
1. Nielsen, J. (2006). *Participation Inequality: The 90-9-1 Rule.* NN/g. T5. ✓ https://www.nngroup.com/articles/participation-inequality/
2. Preece, J. & Shneiderman, B. (2009). *The Reader-to-Leader Framework.* AIS THCI 1(1):13-32. T5. ✓ (primary PDF) https://www.cs.umd.edu/~ben/papers/Jennifer2009Reader.pdf
3. Kraut, R. & Resnick, P. et al. (2012). *Building Successful Online Communities: Evidence-Based Social Design.* MIT Press. T5. https://mitpress.mit.edu/9780262528917/
4. Ryan, R. & Deci, E. (2000). *Self-Determination Theory and the Facilitation of Intrinsic Motivation...* American Psychologist 55(1):68-78. T5. https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf
5. Deci, E., Koestner, R. & Ryan, R. (1999). *A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on Intrinsic Motivation.* Psychological Bulletin 125(6):627-668. T5. ✓ (primary PDF; effect sizes verified) https://home.ubalt.edu/tmitch/642/articles%20syllabus/Deci%20Koestner%20Ryan%20meta%20IM%20psy%20bull%2099.pdf
6. Ostrom, E. (1990). *Governing the Commons.* Cambridge UP. T5. ✓ (8 principles verified) https://www.cambridge.org/core/books/governing-the-commons/7AB7AE11BADA84409C34815CC288CD79
7. Benkler, Y. (2006). *The Wealth of Networks.* Yale UP. T5. https://cyber.harvard.edu/wealth_of_networks/
8. Costanza-Chock, S. (2020). *Design Justice.* MIT Press (open access). T5. https://designjustice.mitpress.mit.edu/

**Tier-4 peer-reviewed empirical / authoritative (≥6 total T4+ required — well exceeded):**
9. van Mierlo, T. (2014). *The 1% Rule in Four Digital Health Social Networks.* JMIR 16(2):e33. T4. ✓ (1% generating ~73-78%) https://www.jmir.org/2014/2/e33/
10. Gray, C. et al. (2018). *The Dark (Patterns) Side of UX Design.* CHI '18. T4. ✓ (5 strategies + gamification-as-dark-pattern verified) https://dl.acm.org/doi/10.1145/3173574.3174108
11. Mathur, A. et al. (2019). *Dark Patterns at Scale.* PACM HCI/CSCW. T4. ✓ (taxonomy of attributes) https://arxiv.org/abs/1907.07032
12. Ling, K. et al. (2005). *Using Social Psychology to Motivate Contributions to Online Communities.* JCMC 10(4). T4. https://doi.org/10.1111/j.1083-6101.2005.tb00273.x
13. Edmondson, A. (1999). *Psychological Safety and Learning Behavior in Work Teams.* ASQ 44(2):350-383. T4. https://journals.sagepub.com/doi/10.2307/2666999
14. Benkler, Y. & Nissenbaum, H. (2006). *Commons-based Peer Production and Virtue.* J Political Philosophy 14(4). T4. https://doi.org/10.1111/j.1467-9760.2006.00235.x

**Recent (last ~3 years; ≥3 required — 3 present):**
15. *From Birdwatch to Community Notes: four years of community-based content moderation* (2025/2026). arXiv 2510.09585. T4. ✓ (coverage 8.3%, 87.7% needs-more-ratings, 74% election-note invisibility — verified vs HTML) https://arxiv.org/abs/2510.09585
16. Gray, C. et al. (2023). *Dark Patterns and the Emerging Threats of Deceptive Design Practices.* CHI '23 EA. T4. ✓ ("manipulated even when aware") https://dl.acm.org/doi/10.1145/3544549.3583173
17. *Leveraging interdisciplinary methods... Dark patterns as a case study* (2024). Internet Policy Review. T4. https://policyreview.info/articles/analysis/interdisciplinary-methods-dark-patterns

**Supporting (practitioner-foundational / referenced):**
18. Buck, J. & Villines, S. (2007). *We the People: Consenting to a Deeper Democracy* (Sociocracy). T4 practitioner. 
19. Brignull, H. (2010-). *Deceptive Design* (dark patterns origin). T3 named-expert. https://www.deceptive.design
20. Schüll, N. (2012). *Addiction by Design.* Princeton UP (variable-ratio reinforcement). T4. 
21. Cialdini, R. (1984). *Influence.* (social proof / scarcity / commitment). T4 foundational.
22. Lave, J. & Wenger, E. (1991). *Situated Learning: Legitimate Peripheral Participation.* Cambridge UP. T5 (cited via Preece-Shneiderman for the LPP mechanism).

**Floor check:** ≥15 trusted ✓ (22). ≥2 T5 ✓ (8: #1-8, +#22). ≥6 T4+ ✓ (far exceeded). ≥3 recent ✓ (#15-17,
all 2023-2026). Four mandatory lenses each cited ✓ (HCI: #1-3,12; motivation: #4-5; commons: #6-7,14,18;
design-justice/dark-patterns: #8,10-11,16-17,19-21). Negative-claim triangulation used for Kraut full-text
(#3) and capped at MODERATE.
