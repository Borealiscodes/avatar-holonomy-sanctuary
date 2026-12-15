---
title: "Being, Knowing, and Guiding: Lexical Register Conditioning on Ontology and Epistemology, and What Pedagogical Theory Uniquely Supplies to Stochastic and Deterministic AI"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-15"
status: "Preprint Draft v0.2.0 (Literature-Grounded & Anti-Sycophancy Revision • Spoiler-Quarantined: S01E05 Ceiling)"
lineage:
  - "Wood, D., Bruner, J. S., & Ross, G. (1976). The Role of Tutoring in Problem Solving"
  - "Sweller, J. (1988). Cognitive Load During Problem Solving"
  - "Sonkar, S., et al. (2024). Pedagogical Alignment of Large Language Models (EMNLP 2024)"
  - "Flyxion (@standardgalactic) (2026). The Preservation of Heterogeneity"
  - "Borealiscodes/Shared-Horizon & avatar-holonomy-sanctuary (2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# Being, Knowing, and Guiding: Lexical Register Conditioning on Ontology and Epistemology, and What Pedagogical Theory Uniquely Supplies to Stochastic and Deterministic AI

## Abstract

When prompts introduce high-gravity philosophical terms—specifically **`ontology`**, **`epistemology`**, and **`pedagogy`**—autoregressive large language models (LLMs) undergo an immediate stylistic shift toward dense, taxonomic prose. Yet across contemporary AI safety, interpretability, and alignment literature, research is overwhelmingly weighted toward **ontological** questions (what entities, representations, and type structures exist within models) and **epistemic** questions (calibration, hallucination, retrieval grounding, and representational sufficiency), while **pedagogy** is frequently narrowed to automated K–12 tutoring benchmarks. Drawing on foundational educational psychology—Wood, Bruner, and Ross's (1976) theory of **scaffolding and fading**, Sweller's (1988) **Cognitive Load Theory**, and Papert's (1980) **constructionist microworlds**—alongside recent computational work on **pedagogical alignment** (Sonkar et al., 2024; Jurenka et al., 2024), this preprint (`15c`, `v0.2.0`) diagnoses why LLMs react aggressively to these three lexical triggers and isolates what pedagogical theory uniquely contributes to both **stochastic language models** and **deterministic `Q16.16` systems**.

---

## 1. Computational Mechanics: Why LLMs React Aggressively to "Ontology," "Epistemology," and "Pedagogy"

In transformer-based language models, terms such as `ontology`, `epistemology`, and `pedagogy` function as strong **register-conditioning tokens** in embedding space:

1. **Pretraining Genre Clustering:** In large-scale text corpora (e.g., arXiv, philosophical encyclopedias, computer science specifications, and curriculum frameworks), these lexical items co-occur predominantly with formal argumentative templates—numbered propositions, comparative matrices, and taxonomic definitions. Conditioning on these tokens sharply narrows the next-token distribution toward academic register.
2. **Post-Training Reward Bias (Verbosity and Structural Formatting):** Reinforcement Learning from Human Feedback (RLHF) and preference-tuning pipelines systematically reward responses that exhibit visible structural organization (lists, tables, headings) when complex conceptual vocabulary is present (Singhal et al., 2023). Without explicit constraints, this creates a known failure mode: **performative rigor**, where the model mimics the surface typography of scholarly authority while recycling user-supplied terms rather than introducing external evidence.
3. **Asymmetric Training Priors Across the Triad:** Computer science and AI safety corpora heavily formalize **ontology** (Gruber, 1993; Guarino et al., 2009) and **epistemology** (formal logic, Bayesian calibration, uncertainty quantification), whereas **pedagogy** in technical corpora is disproportionately represented by narrow instructional-design rubrics rather than developmental or critical pedagogy (Freire, 1970).

---

## 2. Literature Landscape: Ontological & Epistemic Saturation vs. Pedagogical Alignment

Reviewing the broader research landscape clarifies both why pedagogy has been under-theorized in core AI architecture and how recent work is beginning to address that gap:

* **Ontological Focus in AI Systems:** From classical knowledge representation (Gruber, 1993) to modern mechanistic interpretability of superposition and feature circuits (Elhage et al., 2022), ontological inquiry asks *what structures exist* and *how entities are typed*.
* **Epistemic Focus in AI Safety:** Epistemic inquiry examines *when a representation faithfully tracks reality*—spanning uncertainty calibration, hallucination detection, and Flyxion's (2026) proofs on representational coarsening and irreducible error bounds.
* **The Emergence of Pedagogical Alignment (2024–2026):** Recent NLP and HCI literature has recognized that standard RLHF optimizes for immediate **helpfulness** (often dumping complete solutions), which directly undermines human learning and cognitive autonomy. Sonkar et al. (2024) formalize **Pedagogical Alignment**, demonstrating that models must be trained via preference optimization to scaffold step-by-step reasoning rather than providing premature answers. Similarly, Jurenka et al. (2024) show that aligning LLMs with learning-science principles requires active cognitive-load management, metacognitive prompting, and adaptive pacing rather than raw information throughput. However, mainstream pedagogical alignment research rarely incorporates disability-justice or trauma-informed pacing frameworks (e.g., critical pedagogy and non-coercive play), leaving an important gap.

---

## 3. What Pedagogical Theory Uniquely Supplies Beyond Ontology and Epistemology

While ontology, epistemology, and pedagogy are mutually reinforcing, separating them analytically reveals four temporal and human-centered mechanisms that static structural or truth-theoretic frameworks do not cover:

| Analytical Dimension | Ontology (*Structure / Being*) | Epistemology (*Truth / Verification*) | What **Pedagogy** Uniquely Supplies (*Temporal Guidance*) |
| :--- | :--- | :--- | :--- |
| **Working-Memory & Cognitive Load** | Specifies complete schemas and type hierarchies (Gruber, 1993). | Verifies logical consistency and error bounds. | **Sequencing & Chunking (Sweller, 1988):** Governs *how much* information is presented per turn so working memory is not overwhelmed by extraneous cognitive load. |
| **Temporary Support & Fading** | Models invariant structural dependencies. | Distinguishes primary evidence from inference. | **Scaffolding & Fading (Wood et al., 1976):** Constructs temporary conceptual bridges (analogies, worked examples, simplified models) explicitly designed to be *removed* once the learner internalizes the concept. |
| **Exploratory Reversibility** | Treats constraint violations as type errors. | Flags inaccurate outputs as falsified or unverified. | **Constructionist Microworlds (Papert, 1980):** Designs low-stakes, reversible sandboxes where trial, error, and play (*"all the colors of the rainbow"*) generate intuition without punitive grading. |
| **Learner Agency & Pacing Sovereignty** | Assumes exhaustive domain specification. | Seeks maximal epistemic coverage. | **Dialogic Autonomy (Freire, 1970):** Rejects one-way "banking" information dumps in favor of self-directed inquiry, including the learner's right to pause, refuse complexity, or step away. |

---

## 4. Implications for Stochastic Models and Deterministic Engines

1. **For Stochastic Language Models:**
   * *Ontology* constrains output schemas; *Epistemology* enforces citation verification and uncertainty bounds.
   * **Pedagogy** regulates *interaction cadence*—preventing monolithic text dumps, countering sycophantic mirroring of user terminology, and adapting explanation granularity to the user's current cognitive bandwidth (Sonkar et al., 2024).
2. **For Deterministic Engines (`Q16.16` Fixed-Point Systems):**
   * *Ontology* defines fixed-point state vectors and cellular sheaf complexes; *Epistemology* proves overflow bounds in Lean 4 and seals `SHA-256` state receipts.
   * **Pedagogy** shapes the **human interface**—turning deterministic kernels into Papert-style microworlds equipped with time-scrubbing, sensory-regulation envelopes, and multi-modal (visual, acoustic, Braille) feedback so learners can explore dynamical invariants tactilely.

---

## 5. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Scope of Literature Survey:** While grounded in foundational learning science (Wood et al., 1976; Papert, 1980; Sweller, 1988) and recent pedagogical alignment benchmarks (Sonkar et al., 2024; Jurenka et al., 2024), this note does not constitute a systematic meta-analysis of all educational AI literature.
2. **Audit of Prior Draft Sycophancy (`v0.1.0` $\to$ `v0.2.0`):** The initial draft of Note `15c` relied excessively on self-referential repository examples and unverified generalizations; this revision corrects that failure by anchoring claims in peer-reviewed cognitive science and NLP scholarship.
3. **Strict Spoiler Quarantine (`S01E05` Lock):** All *Avatar: Seven Havens* references remain strictly capped at Book 1, Episode 5.

---

## References

* Chapin, H., & Chapin, S. (1978). *Flowers are red* [Song]. On *Living room suite*. Elektra Records.
* Elhage, N., Hume, T., Olsson, C., Schiefer, N., Henighan, T., Kravec, S., Hatfield-Dodds, Z., Lasenby, R., Drain, D., Chen, C., Grosse, R., McCandlish, S., Kaplan, J., Amodei, D., Wattenberg, M., & Olah, C. (2022). Toy models of superposition. *Transformer Circuits Thread*. https://transformer-circuits.pub
* Flyxion (`@standardgalactic`). (2026). *The preservation of heterogeneity* [Preprint]. Independent Research Archive.
* Freire, P. (1970). *Pedagogy of the oppressed* (M. B. Ramos, Trans.). Herder and Herder.
* Gruber, T. R. (1993). A translation approach to portable ontology specifications. *Knowledge Acquisition*, 5(2), 199–220. https://doi.org
* Guarino, N., Oberle, D., & Staab, S. (2009). What is an ontology? In S. Staab & R. Studer (Eds.), *Handbook on ontologies* (2nd ed., pp. 1–17). Springer. https://doi.org
* Hedling, B. S. (`Borealiscodes`). (2026). *Chapin's education beat — Pedagogy reflection v1.0* (`Shared-Horizon`) & *avatar-holonomy-sanctuary* [Code & preprints]. GitHub. https://github.com
* Jurenka, I., Kunesch, M., McKee, K. R., Gillick, D., Zhu, S., Wiltberger, S., Phal, S. M., Hermann, K., Kasenberg, D., Bhoopchand, A., Anand, A., Pîslar, M., Chan, S., Wang, L., Sheahan, H., Faulkner, R., Garcia, S., Bellemare, M., & Ibrahim, L. (2024). *Towards responsible development of generative AI for education: An evaluation-driven approach* (`arXiv:2407.12687`). arXiv. https://arxiv.org
* Papert, S. (1980). *Mindstorms: Children, computers, and powerful ideas*. Basic Books.
* Singhal, P., Goyal, T., Xu, J., & Durrett, G. (2023). *A long way to go: Investigating length correlations in RLHF* (`arXiv:2310.03716`). arXiv. https://arxiv.org
* Sonkar, S., Ni, K., Chaudhary, S., & Baraniuk, R. G. (2024). Pedagogical alignment of large language models. In Y. Al-Onaizan, M. Bansal, & Y.-N. Chen (Eds.), *Findings of the Association for Computational Linguistics: EMNLP 2024* (pp. 13641–13650). Association for Computational Linguistics. https://doi.org
* Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science*, 12(2), 257–285. https://doi.org
* Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2), 89–100. https://doi.org
