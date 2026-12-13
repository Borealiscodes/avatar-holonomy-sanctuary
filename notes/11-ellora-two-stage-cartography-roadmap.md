---
title: "From Episode 1–4 Baseline Cartography to an Interactive HTML5 Canvas Atlas of Ellora: Staged Fidelity Under Spoiler Quarantine"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-13"
status: "Preprint Draft v0.1.0 (Cartographic Roadmap • Spoiler-Quarantined: S01E04 Ceiling)"
lineage:
  - "Avatar Studios Creative Lineage (DiMartino, Konietzko, Sethi, Spaulding, Zuckerman, Wynn)"
  - "Flyxion (@standardgalactic), The Preservation of Heterogeneity (Dec 2026)"
  - "Borealiscodes/ndh-game-dev-kit, tome-of-eternal-holonomy & avatar-holonomy-sanctuary (2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# From Episode 1–4 Baseline Cartography to an Interactive HTML5 Canvas Atlas of Ellora: Staged Fidelity Under Spoiler Quarantine

## Abstract

Building on Note `10`'s critique of abstract topological mandalas versus genuine geographic orientation, this preprint defines a **two-stage cartographic workflow** for mapping the walled sanctuary of **Ellora**. Attempting to build a full interactive HTML5 Canvas map mid-season risks either premature structural guesswork over incomplete geography or spoiler contamination from external wikis. Conversely, waiting until the season finale without a spatial reference leaves the viewer without a clean geographic anchor while watching Episodes 5–13. We resolve this tension through **staged representational fidelity**: **(Stage 1)** compiling a static, spoiler-quarantined **`S01E01`–`S01E04` Baseline Reference Map** (verified strictly against on-screen maps and spatial cues from the first four episodes), and **(Stage 2)** upgrading that verified geometry into a zero-float `Q16.16` **Interactive HTML5 Canvas Atlas of Ellora** after season completion.

---

## 1. The Cartographic Timing Dilemma

In *The Preservation of Heterogeneity* (§10, *Scale and Sensitivity*), Flyxion emphasizes that the resolution $u$ at which distinctions become consequential depends on the operational horizon $T$ of the observer. Applied to serial storytelling, cartography faces two competing failure modes:

1. **Premature Interactive Formalization (`Mid-Season Overfitting`):** Coding interactive pathfinding, district polygons, and multi-layer toggles while two-thirds of the season remains unseen forces the developer either to invent placeholder geography or to look up external maps—destroying the viewing sanctuary.
2. **Zero Spatial Reference (`Cognitive Load During Viewing`):** Watching complex political, archival, and pursuit scenes across Ellora without a consolidated spatial reference requires holding every gate, wall tier, archive, and plaza in working memory.

---

## 2. Two-Stage Cartographic Protocol

To protect both **cartographic fidelity** and **embodied viewing rest**, we divide Ellora's mapping into two sequential milestones:

| Stage | Timing | Artifact & Format | Spatial Scope & Fidelity Rules |
| :--- | :--- | :--- | :--- |
| **Stage 1: Viewing Reference Baseline** | **Immediate (`S01E04` Lock)** | `data/ellora-cartography-ep1-ep4.json` + static WCAG-AAA SVG (`accessibility/renders/ellora-baseline-ep4.svg`) | Compiles **only** named districts, walls, gates, elevations, and transit routes established on-screen across **Episodes 1–4**. Unseen sectors are explicitly rendered as `UNMAPPED TERRAIN (POST-S01E04)` with hashed low-contrast boundaries. |
| **Stage 2: Interactive HTML5 Canvas Atlas** | **Post-Season Completion (`S01E13` Unlocked)** | Zero-dependency `Q16.16` HTML5 Canvas (`ellora-atlas.html`) using `ndh-game-dev-kit` | Upgrades the verified baseline into an interactive pan/zoom atlas with toggleable **Geographic ($G$)** and **Relational Sheaf ($\mathbf{Z}$)** overlays, `aria-live` compass navigation, Braille radar telemetry, and episode-by-episode trajectory scrubbing. |

---

## 3. Architectural Blueprint for Stage 2 (Post-Season HTML5 Canvas)

Once the season is complete and all spatial relationships across Ellora are confirmed firsthand, Stage 2 will implement the **Dual-Ledger Cartographic Engine**:

* **Ledger 1 (`Q16.16` Spatial Manifold $G$):**
  * Stores exact fixed-point polygon coordinates (`1.0 === 65536`) for Ellora's concentric walls, storm gutters, gates, elevation tiers, and named districts.
  * Integrates `01-discrete-laplacian-grid` to model physical flows (storm-water drainage, barrier energy distribution, or auroral boundary stress) across real city geometry.
  * Integrates `02-cellular-sheaf-holonomy` to overlay non-geographic relational networks (Law 47 reporting chains vs. oral lullaby custody) onto physical locations without conflating metric proximity with institutional access.
* **Ledger 2 (Accessible HTML5 Canvas & Non-Visual Bridge):**
  * **WCAG-AAA Vector & CLUT8 Bayer Rendering (`10-clut8-bayer-relief`):** Guarantees `>= 7:1` contrast across all district labels, elevation contours, and legend glyphs without visual clutter or strobes.
  * **Keyboard, Screen-Reader & Braille Navigation (`08-nonvisual-spatial-bridge`):** Allows users to traverse landmarks using cardinal arrow keys (`N/S/E/W`), emitting `aria-live` distance/bearing descriptions and 5-cell Unicode Braille proximity bars (`U+2800–U+28FF`).
  * **Episode Trajectory Replay (`00-core-q16`):** Lets users step chronologically from `S01E01` through `S01E13` to observe how routes, barriers, and safe houses evolve over the season.

---

## 4. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Perspective & Scale Approximation:** Animated television backgrounds and brief on-screen maps are designed for dramatic composition rather than surveyor-grade GIS accuracy; any coordinate grid constructed in Stage 1 or Stage 2 represents a **topologically faithful schematic reconstruction**, not a CAD blueprint.
2. **Strict Spoiler Quarantine (`S01E04` Lock):** Until the author finishes watching Book 1, no post-Episode 4 locations, district names, or map updates may be added to `data/ellora-cartography-ep1-ep4.json`.

---

## References

* **DiMartino, M. D., Konietzko, B., Sethi, S., & Spaulding, E. (2026).** *Avatar: Seven Havens*, Book 1, Episodes 1–4. Avatar Studios / Nickelodeon Animation.
* **Flyxion (`@standardgalactic`) (2026).** *The Preservation of Heterogeneity*, §§ 10–11. Independent Research Preprint (December 2026).
* **Hedling, B. S. (`Borealiscodes`) (2026).** *ndh-game-dev-kit (v2.1.0-exp)* (`00-core-q16`, `01-discrete-laplacian-grid`, `02-cellular-sheaf-holonomy`, `08-nonvisual-spatial-bridge`, `10-clut8-bayer-relief`) & *avatar-holonomy-sanctuary* (`https://github.com`).
