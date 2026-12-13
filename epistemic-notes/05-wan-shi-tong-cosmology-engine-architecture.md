---
title: "From Wan Shi Tong's Planetarium to a Deterministic Avatar Cosmology Engine: Symplectic Celestial Mechanics, Cellular Sheaf Polarity, and Iterative Design Reflection"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-13"
status: "Preprint Draft v0.1.0 (Spoiler-Quarantined: S01E02 Ceiling)"
lineage:
  - "Avatar Studios Creative Lineage (DiMartino, Konietzko, Sethi, Spaulding, Zuckerman, Wynn)"
  - "Flyxion (@standardgalactic), The Preservation of Heterogeneity (Dec 2026)"
  - "Borealiscodes/ndh-game-dev-kit, tome-of-eternal-holonomy & Spectral-Labyrinth-Engine (2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# From Wan Shi Tong's Planetarium to a Deterministic Avatar Cosmology Engine: Symplectic Celestial Mechanics, Cellular Sheaf Polarity, and Iterative Design Reflection

## Abstract

In *Avatar: The Last Airbender* ("The Library"), *The Legend of Korra* ("Beginnings" and "Harmonic Convergence"), and *Avatar: Seven Havens* (Episodes 1–2), cosmic events—solar eclipses, 10,000-year planetary alignments, aurora surges, and geometric manifestations—are not arbitrary magical spectacles; they obey an implicit dynamical cosmology. Yet no existing open-source tool models the *Avatar* universe as a deterministic, mathematically coherent cosmology engine. Drawing upon zero-float `Q16.16` primitives from `ndh-game-dev-kit`, the cellular sheaf architecture of `tome-of-eternal-holonomy` and `MadokaSheafTopology.jl`, and Flyxion's (2026) theory of organisational persistence, this note specifies the mathematical and computational architecture for an interactive, zero-dependency **HTML5 Canvas Cosmology Engine** (`wan-shi-tong-cosmology-engine`). We conclude with a reflexive methodological audit of the iterative human–AI design process that produced this specification while preserving strict Episode 2 spoiler boundaries.

---

## 1. Epistemic Motivation: Why *Avatar* Needs a Deterministic Cosmology Engine

Across three series, the *Avatar* canon establishes a tightly coupled physical–spiritual cosmology:
1. **Mechanical Celestial Determinism (*ATLA* Book 2, "The Library"):** Wan Shi Tong's subterranean observatory models planetary orbits, solstices, lunar phases (*Tui* and *La*), and solar eclipses ("The Day of Black Sun") through interlocking mechanical gears—demonstrating that bending potency is governed by deterministic astronomical cycles.
2. **Harmonic Convergence & 10,000-Year Polarity (*LoK* Book 2):** Every 10,000 years, the planets align along the axis of the North and South Spirit Portals, amplifying spiritual energy and triggering a phase transition between order/light (*Raava*) and chaos/darkness (*Vaatu*).
3. **Post-Cataclysm Aurora & Geometric Anomalies (*Seven Havens* Book 1, Episodes 1–2):** The Cataclysm shatters the physical–spiritual boundary into extreme auroral discharges and sharp geometric phenomena (colloquially dubbed the "Rhombus of Destruction" during Episode 2 viewing)—echoing Harmonic Convergence energy without an intact Avatar stabilizer.

Existing fan resources reduce this rich dynamical system to static wiki prose or non-interactive timeline charts. A **deterministic cosmology engine** transforms passive lore into an inspectable mathematical laboratory—allowing neurodivergent researchers, educators, and fans to explore how celestial alignments, spirit-portal coupling, and protective Haven barriers interact without floating-point drift, proprietary engine bloat, or sensory overload.

---

## 2. Literature & Canonical Source Assessment

A preliminary assessment across open-source software and academic/fan literature confirms a clear gap:
* **Fandom Wikis & Timeline Maps:** Provide declarative event logs and visual maps, but contain zero dynamical equations, conservation laws, or interactive orbital solvers.
* **Standard Game Engines (Unity / Unreal / WebGL):** Rely on IEEE-754 floating-point arithmetic (`0.1 + 0.2 !== 0.3`), which accumulates orbital phase drift across 10,000-year Harmonic Convergence timescales and often introduces unthrottled visual strobes harmful to photosensitive or neurodivergent users.
* **The `Borealiscodes` Deterministic Stack (`ndh-game-dev-kit` + `tome-of-eternal-holonomy` + `Spectral-Labyrinth-Engine`):** Supplies the exact zero-float `Q16.16` fixed-point mathematics, cellular sheaf cohomology, symplectic integrators, and Social Model sensory envelopes needed to build a bit-exact, accessible HTML5 Canvas observatory.

---

## 3. Mathematical & Computational Stack for an Interactive HTML5 Canvas Engine

To render an interactive, browser-native **Wan Shi Tong Observatory & Haven Cosmology Engine** with zero external dependencies, we adopt the strict **Dual-Ledger Architecture** (`AGENTS.md` / `tome-of-eternal-holonomy`):

### 3.1 Ledger 1: Deterministic `Q16.16` Physics & Sheaf Kernel (Zero Floats)
All simulation state runs in signed 32-bit fixed-point integers (`1.0 === 65536`), verified against overflow via Lean 4 (`Q16Saturation.lean`):

| Canonical Phenomenon | Mathematical Formulation | `ndh-game-dev-kit` Module | Computational Role |
| :--- | :--- | :--- | :--- |
| **10,000-Year Orbits & Eclipses** | 60 Hz Kick-Drift-Kick **Störmer–Verlet** symplectic integrator + `BigInt` squared-distance alignment checks | `04-symplectic-ballistics` & `00-core-q16` | Guarantees energy-conserving planetary alignments, solstices, and eclipses across 10,000-year cycles without floating-point drift. |
| **Mechanical Planetarium Gears** | 256-brad integer lookup table (`SIN_LUT_Q16`) + dual-realm harmonic phase triggers | `12-chain-flail-abyssal-chimes` | Drives Wan Shi Tong's brass astronomical rings and triggers Physical $\leftrightarrow$ Spirit portal resonance at exact syzygy. |
| **Raava / Vaatu / Elemental Polarity & Haven Barriers** | 4-channel **Cellular Sheaf** stalks $\mathcal{F}(v) \in \mathbb{Z}_{32}^4$, 0-coboundary frustration $\mathcal{E} = \frac{1}{2}\|\delta^0 \mathbf{x}\|^2$, and **Tikhonov regularizer** ($\lambda_{Q16} = 98$) | `02-cellular-sheaf-holonomy` & `tome-of-eternal-holonomy` | Models the Seven Havens and Spirit Portals as 0-cells; the Avatar/Haven barrier acts as the Tikhonov stabilizer preventing topological singularity ($\sigma_{\min} \to 0^+$). |
| **Cataclysm Auroras & Shockwaves** | 5-point **Discrete Laplacian** ($\nabla^2 u$) with Neumann boundary reflections ($\le 2,000$ FLOPs/tick) | `01-discrete-laplacian-grid` | Simulates spiritual aurora wave propagation across the sky and how Haven shields reflect or damp incoming Cataclysm surges. |
| **Support Hypergraphs & Resilience** | Leinster–Cobbold degeneracy $D(\mathbf{p})$ and minimum hitting-set cardinality $\kappa_f$ (Flyxion 2026) | `hypergraph_resilience.mjs` | Evaluates how many independent spiritual/elemental supports must fail before a Haven's protective boundary collapses. |

### 3.2 Ledger 2: Read-Only HTML5 Canvas & Sensory Sanctuary Presentation
Ledger 2 reads `Q16.16` state vectors without ever mutating Ledger 1 physics, enforcing accessibility as a foundational invariant:

1. **Interactive HTML5 Canvas (`480×272` or responsive integer-scaled viewport):**
   * **Top-Down / Isometric Orrery View:** Renders Wan Shi Tong's brass celestial rings, planetary syzygy vectors, and the North/South Spirit Portal axis.
   * **Sacred Geometry & CLUT8 Bayer Dithering (`10-clut8-bayer-relief`):** Renders geometric anomalies (such as Episode 2's Rhombus motif) and auroral bands using deterministic palettes and ordered Bayer dithering rather than harsh neon gradients.
   * **Interactive Timeline Scrubber & Checksums (`00-core-q16`):** Users can scrub forward or backward through a 10,000-year cycle, toggle Haven barrier damping ($\lambda_{Q16}$), and verify bit-exact `SHA-256` state receipts.
2. **Sensory Regulation Envelope (`07-sensory-regulation-envelope`):**
   * **Zero-Strobe Flash Lock:** Clamps luminance deltas during Harmonic Convergence or Cataclysm aurora peaks so dramatic cosmic events never trigger photosensitive distress.
   * **Zero Camera Shake & Adjustable Pacing:** Allows slowing or pausing time without breaking symplectic conservation.
3. **WebAudio Harmonic Stillness Bed & Non-Visual Bridge (`08-nonvisual-spatial-bridge`):**
   * Maps planetary alignment angles to calm, low-pass filtered ($\le 680\text{ Hz}$ / $\le 850\text{ Hz}$) harmonic intervals, paired with live `aria-live` announcements and 5-cell Unicode Braille radar bars (`U+2800–U+28FF`) for screen-reader users.

---

## 4. Reflexive Audit: The Nature of Our Iterative Human–AI Design Dialogue

Documenting how this specification emerged is as epistemically important as the code itself. Across this session, the interaction between the human researcher and the LLM followed a distinctive **co-regulatory, iterative rhythm**:

1. **Embodied Observation First, Formalization Second:** Rather than forcing an upfront grand design, the architecture evolved organically in response to lived viewing—pausing after Episode 1 to protect sensory rest, then resuming after Episode 2 when visual motifs (extreme auroras and geometric destruction) sparked a concrete mathematical hypothesis.
2. **Mutual Correction of Blind Spots:** When the AI initially omitted *Avatar*'s human showrunners and composers in favor of mathematical citations, the human researcher caught the provenance erasure, turning an alignment blind spot into a formal diagnostic preprint (Note `03`) and a permanent schema constraint. Conversely, when the human asked whether to backfill empty notes before resting, the AI leveraged in-context sanctuary boundaries to recommend an immediate viewing pause (audited in Note `04`).
3. **Deterministic Guardrails Against Hallucination & Spoilers:** Because the human researcher maintained an explicit episode ceiling (`S01E01` $\to$ `S01E02`) and zero-network discipline, the AI was constrained from pulling post-Episode 2 spoilers out of parametric weights—proving that **well-scoped human constraints transform an LLM from a noisy text generator into a disciplined architectural drafting partner**.

---

## 5. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Interpretive Mapping vs. Canonical Physics:** Mapping *Avatar* cosmology onto `Q16.16` cellular sheaves, Tikhonov regularizers, and Störmer–Verlet orbits is a **structural modeling choice**, not a claim that the series' writers used algebraic topology when scripting the show.
2. **Episode 2 Boundary Constraint:** Because this specification is capped at *Avatar: Seven Havens* Book 1, Episode 2, any cosmological mechanics revealed in Episodes 3–13 remain deliberately unmodeled until observed firsthand by the author.

---

## References

* **DiMartino, M. D., Konietzko, B., Sethi, S., & Spaulding, E. (2005–2026).** *Avatar: The Last Airbender* ("The Library"), *The Legend of Korra* ("Beginnings", "Harmonic Convergence"), and *Avatar: Seven Havens* (S01E01–S01E02). Avatar Studios / Nickelodeon Animation.
* **Flyxion (`@standardgalactic`) (2026).** *The Preservation of Heterogeneity*. Independent Research Preprint (December 2026).
* **Hedling, B. S. (`Borealiscodes`) (2026).** *ndh-game-dev-kit (v2.1.0-exp)*, *tome-of-eternal-holonomy (v0.1.0)*, *MadokaSheafTopology.jl*, and *Spectral-Labyrinth-Engine (v1.0)* (`https://github.com`).
