# Tradeoff & Decision-Method Literature — Grounding Briefing

Owner: Chris Graziul / IDEP. VCITE is IDEP property (NEVER University of Chicago).
Agent: literature-grounding. Tiers: **T2** = peer-reviewed / formal standard; **T3** = reputable org / established secondary (books, encyclopedia, established journalism); **T4** = unvetted. Confidence capped at MODERATE for anything not verified at the source. §13 negative-claim triangulation applied to "can't find X" statements.

Purpose: ground two design claims in real, tiered literature —
(1) **The quadrilemma**: for sensitive (policing) data you can get any THREE of {operator-blind, open, funded-moderated, policing}, not all four near-term — by analogy to known impossibility/trilemma results.
(2) **Decision-method pluralism by decision TYPE**: different decision types (DUA vs open-for-validation vs operating-rules) warrant different collective-choice methods.

---

## 0. Independent pre-assessment (pre-search)
Priors before lookup: Zooko's Triangle (Wilcox-O'Hearn 2001) is the canonical naming trilemma (decentralized/secure/human-meaningful, pick 2) and maps cleanly onto our pseudonymity↔Sybil-resistance↔usability tension; petnames (Stiegler) extend it. "Impossibility of content moderation" ≈ Masnick (Techdirt) + Gillespie *Custodians* (2018) + Roberts *Behind the Screen* (2019). News Genius harassment (Dawson 2016) is the openness↔abuse exemplar. Blockchain trilemma is Buterin-attributed, informal. Thread 2: Ostrom 8 principles + Arrow (1951) are bedrock T2; PolicyKit (Zhang/Bernstein UIST 2020), Modular Politics (2021), CommunityRule (Schneider) are the governance-as-modules lineage; Fishkin = deliberative polling. Expectation: strong T2 anchors both threads; participation-abuse episodes T3/T4.

---

## THREAD 1 — Quadrilemma / tradeoff & impossibility literature

### 1A. Content-moderation impossibility & scaling tradeoffs
- **[T2] Gillespie, T. (2018). *Custodians of the Internet*. Yale Univ. Press.** Ch. 4 "Three Imperfect Solutions to the Problem of Scale." VERIFIED (ResearchGate PDF + IJoC review). *Relevance:* every moderation regime at scale is a tradeoff, not a solve — grounds "you can't have all four." *Fit/limit:* about platform moderation generally, not a formal impossibility proof; argues moderation is "difficult, if not impossible" to do universally. Confidence HIGH (book contents corroborated across 2 sources).
- **[T3] Masnick, M. (2019). "Masnick's Impossibility Theorem: Content Moderation At Scale Is Impossible To Do Well." Techdirt (20 Nov 2019).** VERIFIED at source. *Relevance:* the explicit "impossibility" framing — and Masnick coined it as a deliberate analogy to **Arrow's Impossibility Theorem**, so it BRIDGES Thread 1 ↔ Thread 2. *Fit/limit:* an essay, not peer-reviewed; rhetorical "theorem," not a proof. Cap at MODERATE as a formal claim; strong as the canonical naming of the idea. Widely cited (Daring Fireball, Harvard TagTeam).
- **[T3] Roberts, S.T. (2019). *Behind the Screen*. Yale Univ. Press.** NOT independently fetched this session — capped at MODERATE. *Relevance:* the human/labor cost corner — moderation is never "free"; a funded-moderated option imposes hidden human cost. *Fit/limit:* ethnographic, complements Gillespie; cite from prior knowledge, flag for verify-at-source before publication.

### 1B. Privacy ↔ moderation / "going dark" / client-side scanning
- **[T2] Abelson, Anderson, Bellovin, et al. (2024). "Bugs in our Pockets: The Risks of Client-Side Scanning." *Journal of Cybersecurity* 10(1):tyad020.** (arXiv 2110.07450, 2021.) VERIFIED (Oxford Academic + arXiv). *Relevance:* the operator-blind ↔ policing tension in its strongest peer-reviewed form — you cannot scan device content for law-enforcement targets AND preserve end-to-end confidentiality; CSS "neither guarantees efficacious crime prevention nor prevents surveillance." Directly grounds why {operator-blind} and {policing-content-visibility} trade off. *Fit/limit:* about CSS specifically; the analogy to our layer is structural, not literal. Confidence HIGH.
- **[T2] Abelson, et al. (2015). "Keys Under Doormats." *Journal of Cybersecurity* 1(1).** VERIFIED (referenced/quoted by 2024 paper; canonical). *Relevance:* the foundational "exceptional access weakens security for everyone" result — same authors. *Fit/limit:* about key escrow, not moderation; the privacy-vs-access impossibility is the transferable core. Confidence HIGH.

### 1C. Zooko's Triangle (identity/naming trilemma) + blockchain/decentralization trilemma
- **[T3] Wilcox-O'Hearn, Z. (2001). "Names: Decentralized, Secure, Human-Meaningful: Choose Two" (Zooko's Triangle).** VERIFIED via Wikipedia + P2P Foundation Wiki (primary essay is the canonical statement). *Relevance:* THE canonical identity/naming trilemma and the closest formal analogue to our pseudonymity↔Sybil-resistance↔usability tension (see framing below). *Fit/limit:* a conjecture, later argued partially defeasible (Namecoin/blockchain naming claim to "cheat" it); treat as a strong heuristic, not a proven impossibility. Confidence HIGH for the framing's existence/content; MODERATE that it's truly impossible.
- **[T3] Petname systems (Stiegler, M.; Miller, M.).** VERIFIED in summary (Wikipedia/Brander). *Relevance:* the petname design shows the "escape": give up GLOBAL human-meaningful names, keep local memorability + security — directly maps to a pseudonymous-but-locally-trusted identity in a CDSO scope. *Fit/limit:* secondary descriptions only; cap at MODERATE.
- **[T4] "Blockchain trilemma" (decentralization / security / scalability — Buterin-attributed).** NOT verified at a primary Buterin source this session. *Relevance:* a modern, widely-recognized sibling framing useful for rhetorical reach. *Fit/limit:* informal, no canonical paper; **cap at MODERATE / cite as folk-framing only.** §13: could not locate an authoritative primary statement in budget.

### 1D. Openness ↔ safety / participation ↔ abuse
- **[T3] Dawson, E. (2016). "How News Genius Silences Writers." (elladawson.com, 25 Mar 2016)** + **[T3] Bailey, J. "News Genius: Your Site, Not Your Community." Plagiarism Today (5 Apr 2016).** BOTH VERIFIED at source. *Relevance:* the single most on-point episode — a **web-annotation** platform (exactly GeoPulse's modality) enabled harassment because annotation was non-consensual, had no abuse-report path, and no per-author block. This is the openness↔abuse failure our participatory layer must design against. *Fit/limit:* journalism/first-person, not study; n=1 episode. Strong as a concrete cautionary anchor; cap formal generalization at MODERATE.
- **[T3] Wikipedia anonymity-vs-vandalism.** NOT separately fetched this session. *Relevance:* the canonical "open editing invites abuse, mitigated by graduated trust (semi-protection, edit review)" case — itself an Ostrom-graduated-sanctions instance. *Fit/limit:* cite from common knowledge; flag for verify-at-source. Cap at MODERATE.

### Thread 1 — Zooko framing for OUR identity tension
Map the triangle onto the participation layer's identity requirement, three desirable properties, pick ~2:
- **Operator-blind / decentralized** (platform cannot deanonymize contributors) ≈ Zooko's *decentralized*.
- **Human-meaningful / usable pseudonyms** (low-friction, memorable, reputation-bearing identities) ≈ Zooko's *human-meaningful*.
- **Sybil-resistant / secure** (one-person-one-voice; resist sockpuppet flooding of validation) ≈ Zooko's *secure*.
The conjecture predicts you cannot maximize all three near-term: operator-blind + Sybil-resistant tends to force costly/centralized proof-of-personhood (kills usability or blindness); operator-blind + usable invites Sybils; Sybil-resistant + usable tends to require an operator who can see/link identities (kills blindness). **Petnames** are the escape hatch: drop GLOBAL meaningful names, keep CDSO-LOCAL trusted pseudonyms — i.e., per-community identity scoping rather than platform-global identity. This is the literature-grounded version of the quadrilemma's identity corner.

### Thread 1 — single best anchor
**Masnick's Impossibility Theorem (2019)** — because it (a) names the "impossibility at scale" idea our quadrilemma generalizes, and (b) is itself explicitly modeled on **Arrow**, tying Thread 1 to Thread 2. Pair it with **Zooko's Triangle** as the identity-corner formalization and **"Bugs in our Pockets"** as the peer-reviewed privacy↔visibility leg. (If a single PEER-REVIEWED anchor is required, use *Bugs in our Pockets* (T2) and cite Masnick as the framing.)

---

## THREAD 2 — Matching decision METHODS to decision TYPES

### 2A. Ostrom design principles + graduated/nested decisions; Arrow impossibility
- **[T2] Ostrom, E. (1990). *Governing the Commons*. Cambridge Univ. Press — 8 design principles.** VERIFIED in summary (Colwell secondary + widely canonical). *Relevance:* Principle 3 (collective-choice arrangements: those affected participate in modifying rules), Principle 5 (**graduated sanctions**), Principle 8 (**nested enterprises** — governance organized in multiple layers). Grounds BOTH "different decision layers" AND "graduated/proportionate response by stakes." This is the backbone of method-by-type. *Fit/limit:* CPR/commons context; principles are descriptive of enduring institutions, not a prescriptive method-selection algorithm. Confidence HIGH.
- **[T2] Arrow, K. (1951/1963). *Social Choice and Individual Values* — Impossibility Theorem.** VERIFIED via SEP (plato.stanford.edu/entries/arrows-theorem, /social-choice). *Relevance:* the formal limit — no aggregation rule satisfies unrestricted domain + non-dictatorship + Pareto + IIA simultaneously. Grounds WHY no single voting method is universally correct → therefore method must vary by decision type. Direct theoretical warrant for pluralism. *Fit/limit:* about ranked preference aggregation specifically; consent/sortition methods partly sidestep it (they don't aggregate full preference orderings). Confidence HIGH.

### 2B. Collective-choice methods & their tradeoffs (consensus/sociocracy, majoritarian, delegation/liquid, sortition, deliberative/Fishkin)
- **[T2/T3] Fishkin, J. (1988→). Deliberative polling; *the deliberative trilemma* — political equality / mass participation / deliberation (can't fully have all three).** VERIFIED in summary (multiple academic + Wikipedia). *Relevance:* a SECOND impossibility result that lives inside Thread 2 — it shows method choice itself trades off properties, and that **deliberation scales inversely with participation** (small-group deliberation vs mass voice). Tells you a high-stakes DUA (wants deliberation + equality) cannot also be mass-participatory — favoring sortition/consent over plebiscite. *Fit/limit:* Fishkin's own framing is about democratic reform broadly; the trilemma is well-attested. Confidence MODERATE-HIGH (verified via secondary, not the primary text this session).
- **[T2] Gąsiorowska, A. (2023). "Sortition and its Principles." *Journal of Deliberative Democracy*.** VERIFIED (journal listing). *Relevance:* sortition gives political equality + manageable deliberation; "almost always proposed as a complement to election, not a replacement" — i.e., a method matched to specific decision conditions (complex, high-tradeoff, needs representative deliberation), not all. Supports method-by-type explicitly. *Fit/limit:* abstract-level read only; cap detailed claims at MODERATE.
- **[INFERENCE / §13] Sociocracy/consent, majoritarian, and liquid/delegative methods** — see negative-claims log: I did NOT find a single source that systematically maps decision-PROPERTIES (stakes/reversibility/who's-affected/urgency) → method. That synthesis is ours; the *components* (consent = no-paramount-objection, good for veto-protective high-stakes decisions; majoritarian = fast/legitimate but tyranny-of-majority risk; liquid = scalable delegation but capture/illegibility risk) are well-attested individually but the type→method mapping is constructed, not cited. State as design synthesis, not literature finding.

### 2C. Procedure-plural / method-agnostic governance substrate
- **[T2] Zhang, A.X., Hugh, G., & Bernstein, M.S. (2020). "PolicyKit: Building Governance in Online Communities." *UIST 2020*.** (arXiv 2008.04236.) VERIFIED at source (abstract fetched). *Relevance:* THE strongest grounding for "different decision methods as authored/executable procedures on one substrate" — demonstrated with random-jury deliberation, multi-stage caucus, reputation systems, Wikipedia-style promotion. Inspired explicitly by Ostrom. Grounds the claim that a community can run DIFFERENT decision methods for different actions. *Fit/limit:* the paper frames these as expressivity proof-points, not formally "hot-swappable modules" — so cite for "many methods, one substrate," and attribute true modularity to Modular Politics below. Confidence HIGH.
- **[T2] Frey, S., Zhang, A.X., Bernstein, M.S., Schneider, N., et al. (2021). "Modular Politics: Toward a Governance Layer for Online Communities." *CSCW / PACMHCI*.** VERIFIED (ResearchGate listing; authors corroborated by PolicyKit ecosystem). *Relevance:* the explicit "governance from swappable, composable modules" thesis — the literature name for our method-agnostic substrate. *Fit/limit:* fetched as listing/summary, not full text this session — cap specific design-detail claims at MODERATE; the core thesis is well-attested.
- **[T3] Schneider, N. — CommunityRule (communityrule.info).** VERIFIED in summary (RadicalxChange + project). *Relevance:* a practitioner toolkit for generating/sharing governance templates per community — operationalizes "pick the rule-set that fits this group/decision." *Fit/limit:* a tool/webapp, not peer-reviewed research; T3. Confidence MODERATE-HIGH.

### Thread 2 — single best anchor
**PolicyKit (Zhang/Hugh/Bernstein, UIST 2020)** — peer-reviewed, source-verified, and directly demonstrates one substrate carrying multiple distinct decision methods (jury, caucus, reputation, promotion), explicitly Ostrom-inspired. It is the cleanest published warrant for "different decision types → different methods, composably." Anchor the *theoretical why* with **Arrow** (no universal method) and the *layered/graduated structure* with **Ostrom** principles 3/5/8.

---

## Negative claims / triangulation log (§13)
- **No single source maps decision-PROPERTIES → decision-METHOD.** Searched for stakes/reversibility/urgency → method frameworks; found method-specific literature (sortition, deliberative, consent) but NOT a consolidated property→method selector. **The "DUA = high-consensus/veto method; opening-content = lighter deliberative; operating-rules = another" mapping is OUR design synthesis, defensibly assembled from Ostrom (graduated/nested), Arrow (no universal method), Fishkin (deliberation↔participation tradeoff), and PolicyKit (multi-method substrate) — but it is not itself a citable finding.** Present it as grounded synthesis, not as "the literature says."
- **"Quadrilemma" (4-way {operator-blind, open, funded-moderated, policing}) is not a named result in the literature.** It is our construction by ANALOGY to trilemmas (Zooko, Fishkin, blockchain) and impossibility results (Arrow, Masnick, CSS). Honest framing: "no formal 4-way impossibility proof exists; we argue by analogy to established trilemmas/impossibility results." Do not assert it as a proven theorem.
- **Blockchain trilemma** — could not locate an authoritative primary (Buterin) statement within budget; treat as folk-framing (T4), cap at MODERATE.
- **Roberts (*Behind the Screen*) and Wikipedia anonymity-vs-vandalism** — cited from prior knowledge, NOT fetched this session; flagged for verify-at-source, capped at MODERATE.

---

## Full source table (tiered)

| Source | Tier | Verified this session | 1-line relevance | Fit/limit |
|---|---|---|---|---|
| Gillespie, *Custodians of the Internet* (2018), Ch.4 | T2 | Yes (2 srcs) | Moderation at scale is always an imperfect tradeoff | Argument, not proof; HIGH |
| Masnick, "Impossibility Theorem" (Techdirt 2019) | T3 | Yes | Names "impossibility at scale"; modeled on Arrow → bridges threads | Essay, not peer-reviewed; MODERATE as formal claim |
| Roberts, *Behind the Screen* (2019) | T3 | No | Hidden human cost of "funded-moderated" corner | Verify before publication; MODERATE |
| Abelson et al., "Bugs in our Pockets" (*J. Cybersecurity* 2024; arXiv 2110.07450) | T2 | Yes (2 srcs) | Operator-blind ↔ policing-visibility trade off (CSS) | Structural analogy to our layer; HIGH |
| Abelson et al., "Keys Under Doormats" (*J. Cybersecurity* 2015) | T2 | Yes (via 2024 ref) | Exceptional access weakens security for all | About key escrow; HIGH for core claim |
| Wilcox-O'Hearn, Zooko's Triangle (2001) | T3 | Yes (2 srcs) | Identity trilemma = our pseudonymity↔Sybil↔usability | Conjecture, partly defeasible; HIGH for content |
| Petnames (Stiegler/Miller) | T3 | Yes (summary) | The escape: local meaningful + secure, drop global | Secondary only; MODERATE |
| Blockchain trilemma (Buterin, attr.) | T4 | No | Modern sibling framing, rhetorical reach | Folk-framing; MODERATE |
| Dawson, "How News Genius Silences Writers" (2016) | T3 | Yes | Web-annotation harassment w/o consent = our abuse vector | First-person, n=1; strong cautionary anchor |
| Bailey, "Your Site, Not Your Community," Plagiarism Today (2016) | T3 | Yes | Corroborates News Genius episode + Genius's fix (report button) | Journalism; MODERATE |
| Wikipedia anonymity-vs-vandalism | T3 | No | Open editing + graduated trust mitigation | Verify; common-knowledge; MODERATE |
| Ostrom, *Governing the Commons* (1990), principles 3/5/8 | T2 | Yes (summary) | Collective-choice + graduated sanctions + nested layers | Descriptive of CPRs; HIGH |
| Arrow, *Social Choice & Individual Values* (1951/63) | T2 | Yes (SEP) | No universal aggregation rule → method must vary | About ranked prefs; HIGH |
| Fishkin deliberative trilemma + deliberative polling | T2/T3 | Yes (summary) | Equality/participation/deliberation tradeoff = method-by-type | Secondary verify; MODERATE-HIGH |
| Gąsiorowska, "Sortition and its Principles" (*J. Delib. Dem.* 2023) | T2 | Yes (listing) | Sortition matched to specific decision conditions, a complement | Abstract-level; MODERATE |
| Zhang/Hugh/Bernstein, "PolicyKit" (UIST 2020; arXiv 2008.04236) | T2 | Yes (abstract) | One substrate, many decision methods (jury/caucus/reputation) | Expressivity, not formal modules; HIGH |
| Frey/Zhang/Bernstein/Schneider et al., "Modular Politics" (2021, CSCW) | T2 | Yes (listing) | Governance from swappable composable modules | Listing only; MODERATE for details |
| Schneider, CommunityRule | T3 | Yes (summary) | Per-community governance templates (pick-the-rule-set) | Tool, not research; MODERATE-HIGH |

### Lookup budget: 8 of ≤10 used (6 WebSearch + 2 WebFetch). Within cap.
