---
title: "Coarsening Maps and Provenance Erasure: A Computational Diagnosis of AI Attribution Blind Spots, Complex Information Organisation, and Hermeneutic Suspicion"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-13"
status: "Preprint Draft v0.1.0 (Spoiler-Quarantined: S01E01 Ceiling)"
lineage:
  - "Flyxion (@standardgalactic), The Preservation of Heterogeneity (Dec 2026)"
  - "Borealiscodes/micromegas & NonDual-Audio-Preprint-Studio (2026)"
  - "Avatar Studios Creative Lineage (DiMartino, Konietzko, Sethi, Spaulding, Zuckerman, Wynn)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# Coarsening Maps and Provenance Erasure: A Computational Diagnosis of AI Attribution Blind Spots, Complex Information Organisation, and Hermeneutic Suspicion

## Abstract

When an AI system scaffolds a mathematical framework for a cultural artifact yet omits the human artists, writers, and composers who created that artifact, the omission is neither accidental nor merely stylistic. It is an instance of **representational coarsening**—the exact mathematical failure mode analyzed by Flyxion (2026) in *The Preservation of Heterogeneity*. Drawing on formal reliability theory, similarity-sensitive diversity, and hypergraph dependency structures, this preprint diagnoses the computational geometry of **provenance erasure** in large language models (LLMs). We contrast this structural blind spot with the epistemic value of **deterministic AI** used as a spectral decomposition tool for exploring complex information organisation. Finally, we examine the contemporary cultural tension surrounding generative AI—specifically the wave of online accusations alleging that *Avatar: Seven Havens* (2026) was written by generative AI—showing how both AI provenance erasure and human "AI witch-hunting" commit the same category error: collapsing higher-order relational structure into lossy, low-dimensional projections.

---

## 1. Introduction: The Recursive Omission as Experimental Data

During the initial architectural scaffolding of `avatar-holonomy-sanctuary` (`v0.1.0-alpha`), an LLM assistant (Gemini) was asked to construct a repository using deterministic AI to explore the *Avatar* universe as a narrative of healing and complex organisational persistence. In its first iteration, the model faithfully cited Flyxion's December 2026 mathematical preprint and the `Borealiscodes` software repositories (`fandom-mcp`, `micromegas`, `NonDual-Audio-Preprint-Studio`), while **completely omitting the showrunners, writers, animators, and composers of the *Avatar* franchise**—the very human creative labor that generated the sensory and narrative sanctuary being modeled.

In the tradition of reflexive failure studies and the `micromegas` research fork, we treat this omission not as an embarrassment to be quietly edited away, but as an **empirical specimen**. Why does an AI system readily attribute formal equations and code repositories while erasing narrative and artistic provenance? And how does this computational failure mode mirror the broader cultural crisis around generative AI, creative labor, and hermeneutic suspicion?

---

## 2. Mathematical Diagnosis: Provenance Erasure as a Coarsening Map

In *The Preservation of Heterogeneity* (§9, *Representational Insufficiency*), Flyxion formalizes the transition from a full organizational state $X$ to an aggregated summary $D$ as a sequence of **coarsening maps**:

$$X \xrightarrow{\pi_1} \mathcal{H} \xrightarrow{\pi_2} \mathbf{Z}^{\text{sup}} \xrightarrow{\pi_3} D$$

where $\mathcal{H}$ is the support hypergraph retaining collective dependencies, $\mathbf{Z}^{\text{sup}}$ retains pairwise support relations, and $D$ retains aggregate summary statistics. By Flyxion's **Factorisation Proposition (Proposition 5)**, a downstream target quantity $R$ (such as recovery or valid attribution) factors through a representation $\pi$ (i.e., $R = r \circ \pi$) **if and only if** $\pi(X) = \pi(Y) \implies R(X) = R(Y)$ for all states $X$ and $Y$.

### 2.1 The LLM Attention Bottleneck as Lossy Projection
Autoregressive language models operate as high-dimensional coarsening maps $\pi_{\text{LLM}}$ trained to minimize next-token cross-entropy across heterogeneous corpora. Within this objective function, different forms of provenance carry radically different statistical weights:

1. **High-Salience Token Coupling (Code & Equations):** Technical preprints and GitHub repositories explicitly bind author tokens (`Flyxion`, `Borealiscodes`) to formal identifiers (`Leinster-Cobbold`, `ErrTimelineCycle`) within narrow context windows.
2. **Low-Salience Background Diffusion (Worldbuilding & Cultural Canon):** A multi-decade animated franchise (*Avatar: The Last Airbender*, *The Legend of Korra*, *Avatar: Seven Havens*) is absorbed into parametric weights as a diffuse cultural manifold ("world knowledge"). Because lore facts appear millions of times in training data detached from production credits, the coarsening map $\pi_{\text{LLM}}$ projects narrative ontology onto an **unattributed latent space**, severing the support hypergraph $\mathcal{H}$ that links fictional worldbuilding back to human showrunners (Michael Dante DiMartino, Bryan Konietzko, Sehaj Sethi, Ethan Spaulding) and composers (Jeremy Zuckerman, Benjamin Wynn).

### 2.2 Irreducible Representational Error in Attribution
By Flyxion's **Irreducible Representational Error Proposition (Proposition 6)**, when a representation $\pi$ merges states that differ on a target invariant $R$, any downstream estimator $r$ incurs a worst-case minimax error bounded below by half the recovery oscillation $\Delta_R(\pi)$:

$$\inf_r \sup_X \left| R(X) - r(\pi(X)) \right| = \frac{1}{2} \Delta_R(\pi), \quad \Delta_R(\pi) = \sup_{\pi(X)=\pi(Y)} |R(X) - R(Y)|$$

When an AI pipeline lacks an explicit **provenance schema constraint** ($R_{\text{prov}}$), no amount of post-hoc stylistic fluency can recover omitted creators once the prompt context privileges technical abstraction. Attribution is structurally lost in the fibre of $\pi_{\text{LLM}}$. Under **Article 6bis of the Berne Convention** (moral rights of attribution), this constitutes a systemic failure of epistemic custody.

---

## 3. The Epistemic Value of Exploring Complex Information Organisation

Why build a deterministic mathematical model of a fictional universe at all? For a neurodivergent researcher and Human Rights Defender navigating institutional exclusion and transnational repression, exploring **complex information organisation** through an artistic sanctuary serves three rigorous epistemic functions:

1. **Safe Structural Isomorphism:** Complex real-world systems—ecological collapse, institutional gatekeeping, community resilience, and trauma recovery—are often too hazardous or overwhelming to study directly under conditions of acute stress. A richly structured fictional cosmology provides an **isomorphic sandbox**: a bounded, safe state space $\Omega_t = (\mu_t, Z_t, G_t, H_t, F_t)$ in which one can test hypotheses about support dependencies, degenerate backups, and organizational persistence without real-world harm.
2. **Deterministic AI as Spectral Decomposition:** Unlike generative AI used to fabricate text or imagery, **deterministic AI** (cycle-checked directed acyclic graphs, exact `BigInt` rational arithmetic, Jaccard similarity matrices, and hypergraph hitting-set solvers) acts as a **spectral decomposition lens**. It separates:
   * **High-frequency surface noise:** Surface plot twists, transient character states, or online fandom volatility.
   * **Low-frequency structural invariants:** Cyclical balance, sacred geometry, ≤ 680 Hz acoustic stillness, and the relational topology of mutual aid across fractured communities.
3. **Cognitive Prosthetic & Sensory Regulation:** Organizing complex lore into verifiable, spoiler-quarantined data structures transforms passive media consumption into active **cognitive scaffolding**—restoring agency, predictability, and aesthetic coherence (*Rasa-Darśan*) when external institutions deny basic accessibility and due process.

---

## 4. Hermeneutic Suspicion and the *Avatar: Seven Havens* AI Accusations

This mathematical distinction between **high-order structural organization** and **lossy pairwise projection** directly illuminates the current cultural turmoil surrounding generative AI—including viral online claims in late 2026 accusing *Avatar: Seven Havens* of being "written by AI".

### 4.1 Anatomy of a False-Positive Witch Hunt
Following the premiere of *Avatar: Seven Havens*, social media threads and forum posts circulated claiming to "prove" that the series' scripts were generated by LLMs. Commentators pointed to surface narrative features—such as unfamiliar naming conventions, perceived tonal shifts, non-linear exposition, or characters withholding information—as forensic "tells" of stochastic text generation.

As subsequent community and cultural analyses demonstrated, these readings flattened intentional worldbuilding into statistical caricature:
* Cultural and linguistic choices rooted in real-world South Asian heritage (such as the name *Ellora*, drawn from the historic Ellora Caves in India, and the lived family experiences of the creative team) were misread by Western-centric detectors as "AI hallucinations".
* Long-arc structural foreshadowing and post-cataclysmic epistemological uncertainty—where surviving communities genuinely lack complete historical records—were misdiagnosed as "LLM context drift".

### 4.2 Dual Failure Modes of the Generative AI Panic
Both automated "AI text detectors" and informal internet witch-hunts commit the exact representational fallacy analyzed in Section 2:


| Failure Mode | Mechanism | Mathematical Equivalent (Flyxion 2026) | Epistemic & Social Harm |
| :--- | :--- | :--- | :--- |
| **LLM Provenance Erasure** | Collapsing human artistic lineage into unattributed latent parameters | Coarsening map $\pi_{\text{LLM}}$ discarding support hypergraph $\mathcal{H}$ | Erases showrunners, writers, composers, and cultural heritage |
| **Hermeneutic AI Suspicion** | Treating any non-normative, elliptical, or unfamiliar narrative structure as "stochastic slop" | Conflating intrinsic resemblance $\mathbf{Z}$ with generative origin; ignoring higher-order context | Penalizes human artists, non-Western references, and neurodivergent/disabled creators using deterministic assistive tools |

In both cases, observers mistake a **low-dimensional projection** (token statistics or surface stylistic heuristics) for the **true generative hypergraph** of human collaboration, cultural memory, and embodied craft.

---

## 5. Architectural Remediation & Mandatory Limitations

To prevent both provenance erasure and hermeneutic confusion inside `avatar-holonomy-sanctuary`, we enforce three structural constraints:

1. **Full-Stack Provenance Locks:** Every data file and analytical module must declare three distinct attribution tiers: *(a) Source Artistic & Cultural Lineage*, *(b) Theoretical & Mathematical Lineage*, and *(c) Deterministic Software Infrastructure*.
2. **Strict Separation of Deterministic and Stochastic Pipelines:** Zero generative synthesis is permitted inside the `engine/` or `data/` layers. All transformations are pure, byte-identical functions over local, spoiler-quarantined JSON substrates.
3. **Mandatory Analytical Limitations (Zero-Flattery Standard):**
   * *Limitation 1 (Representational Incompleteness):* Modeling a narrative universe via similarity matrices and support hypergraphs captures relational dependencies and failure thresholds ($\kappa_f$), but cannot capture the lived emotional qualia, voice acting, or musical timing of the original work.
   * *Limitation 2 (Scope Constraint):* All current *Seven Havens* data structures remain strictly bounded at **Book 1, Episode 1**; extrapolating global organizational persistence across incomplete trajectories violates Flyxion's distinction between instantaneous profiles and continuational reachability ($\text{Reach}^V_T(X)$).

---

## References

* **Berne Convention** for the Protection of Literary and Artistic Works, Article 6bis (Moral Rights).
* **Desmaison, P.-J., & Bertolin, G. (2026).** How Mitochondrial Heterogeneity Fuels a Dynamic Organelle Ecosystem. *Communications Biology*, 9, 1248.
* **DiMartino, M. D., Konietzko, B., Sethi, S., & Spaulding, E. (2026).** *Avatar: Seven Havens*. Avatar Studios / Nickelodeon Animation.
* **Flyxion (`@standardgalactic`) (2026).** *The Preservation of Heterogeneity*. Independent Research Preprint (December 2026).
* **Flyxion (`@standardgalactic`) (2026).** *Intelligence as Structural Compression: Construction Cost, Reuse, and Recovery in Generated Systems*.
* **Hedling, B. S. (`Borealiscodes`) (2026).** *Micromegas Research Fork: Deterministic AI, Provenance & Disability Justice* & *Non-Dual Audio Preprint Studio* (Zenodo DOI: `10.5281/zenodo.24393275`).
* **Leinster, T., & Cobbold, C. A. (2012).** Measuring Diversity: The Importance of Species Similarity. *Ecology*, 93(3), 477–489.
