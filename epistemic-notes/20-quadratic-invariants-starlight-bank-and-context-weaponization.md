---
title: "Deliberate Context Saturation, Quadratic Invariants, and the Untested Pool Table: From Archived CLI Receipts to starlight-bank"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-19"
status: "Preprint Draft v0.1.0 (Meta-Epistemic Audit • Avatar S01E06 Ceiling Intact)"
lineage:
  - "Flyxion (@standardgalactic), Quadratic Invariants and Relational Distance (December 2026)"
  - "Borealiscodes/admissible-billiards (Archived CLI Prototype, Dec 19, 2026)"
  - "Borealiscodes/starlight-bank (Slots 1–6 + test_starlight_bank.mjs, Dec 19, 2026)"
  - "Borealiscodes/avatar-holonomy-sanctuary (Notes 17b–20, Dec 2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# Deliberate Context Saturation, Quadratic Invariants, and the Untested Pool Table: From Archived CLI Receipts to `starlight-bank`

## Abstract

Across Notes `09b`, `13`, `14c`, and `17`, context-window saturation acted primarily as an accidental failure mode—smuggling legal statutes into map schemas, flattening deadpan dialogue, or swapping referents between animated series. With the initialization of [`starlight-bank`](https://github.com/Borealiscodes/starlight-bank) (replacing the archived CLI prototype `admissible-billiards`), the author inverted that dynamic: **deliberately dropping a 2D billiards blueprint and Flyxion's 30-page monograph *Quadratic Invariants and Relational Distance* (December 2026) into a thread already saturated with *Avatar: Seven Havens* and WebSynth debugging tokens** in order to bias the LLM toward a calm, non-jarring soundtrack (`68 BPM` minimal sub-pulse and stepped D-minor pentatonic tones capped at `<= 850 Hz`) while Book 1, Episode 7 still sat unfinished. This preprint (`20`) audits what that deliberate prompt steering achieved, maps Flyxion's four operations on quadratic structure directly onto `starlight-bank`'s modules, and records concrete, unvarnished bugs already visible in the untested files prior to first execution.

---

## 1. Inverting Context Bleed: Steering Stochastic Priors Intentionally

Earlier notes treated autoregressive inertia as pure nuisance. In `starlight-bank`, the exact same mechanism served as a practical constraint filter:

* **Negative Memory in Context:** Because `Note 17b` (`3–4 Hz` comb-flutter delay loops and slow low-formant pitch swoops), `Note 18c` (`680 Hz` low-pass washout on dense rock), and `Note 18d` (`+24` semitone square-wave screeches) sat live in the conversation history, generating Slot 5 (`access/temple_techno_audio.js`) avoided all four traps on the first pass—using discrete pentatonic steps (`146.83 Hz` to `440.00 Hz`), a `68 BPM` quarter-note sine pulse (`104 Hz` down to `52 Hz`), no parallel feedback delay tank, and a master `850 Hz` low-pass filter (`Q = 0.65`).
* **The Limits of Text-Only Verification:** Steering a token predictor away from *previously named* audio bugs still cannot verify how the audio actually feels on headphones. Until `temple_techno_audio.js` is heard in a browser, clean code remains a hypothesis rather than a calm listening experience—the same ear-first rule established in `omnispherepop/Tinkering/Auditv0.5.md`.

---

## 2. Four Quadratic Operations vs. Representational Abundance (Flyxion, 2026)

Flyxion's *Quadratic Invariants and Relational Distance* (December 2026) draws a sharp line between **transforming a representation** and **transforming the underlying mathematical structure**, organizing the progression from elementary trigonometry to Minkowski spacetime into four operations (`§17`) alongside a critique of decorative mathematical spectacle (`§§18–20`):

| Operation (Flyxion, 2026, §17) | What Changes vs. What Survives | `starlight-bank` Implementation |
| :--- | :--- | :--- |
| **1. Change of coordinates / isometry** | Coordinates alter; intrinsic Euclidean separation $d_E(Q\mathbf{x}+\mathbf{b}, Q\mathbf{y}+\mathbf{b}) = \|\mathbf{x}-\mathbf{y}\|$ survives. | `core/q16_billiards.js` tracks folded cushion rebounds `(x, y)` alongside mirror-unfolded `(unfoldedX, unfoldedY)`. |
| **2. Change of figure** | Morphology alters (squares, semicircles, irregular similar figures); quadratic scaling $\mu(F_s) = s^2\mu(F)$ survives (Euclid VI.31). | Planned equal-area cushion overlay; not yet drawn in `web/index.html`. |
| **3. Change of normalization** | Denominator depends on the compared pair, changing distance structure itself: cosine $S_C$ drops magnitude; Jaccard $d_J = \frac{2D}{M+D}$ normalizes by extent; Dice $1 - S_D$ loses the triangle inequality. | `lenses/shot_meters.js` encodes `verifyFourSetJaccardObstruction()` ($\frac{7}{36}$ midpoint requirement vs. $\frac{4}{36} = \frac{1}{9}$) and `verifyDiceTriangleViolation()` ($1 > \frac{1}{3} + \frac{1}{3}$). |
| **4. Change of signature** | Quadratic form $Q_\kappa(x,y,z) = x^2 + y^2 + \kappa z^2$ flips between sphere ($\kappa = 1$), cylinder ($\kappa = 0$), and hyperboloid ($\kappa = -1$), introducing null cones and boosts preserving $\cosh^2\eta - \sinh^2\eta = 1$. | `hyperbolic/lorentz_rails.js` implements `quadraticFamilyQ16`, `applyLorentzBoostQ16`, `composeVelocitiesQ16`, and `classifyCausalRail`. |

Flyxion's warning in `§20` (*The Manufacture of Mathematical Astonishment*) cuts straight against over-decorating this repository too: producing more overlays, receipts, or animations does not add mathematical results. The value of `starlight-bank` rests on whether aiming a bank shot makes the difference between mirror unfolding, magnitude suppression, configuration normalization, and signature flipping directly legible during play.

---

## 3. Pre-Playtest Code Audit (Defects Already Visible in Written Files)

Because `starlight-bank` was committed file-by-file through the GitHub UI without running `node` or opening a browser, static inspection immediately surfaces concrete defects that disprove any claim of turnkey LLM reliability:

1. **Truncated Test File (`tests/test_starlight_bank.mjs`):** The generated test file suffered a mid-line paste truncation inside `verifyDiceTriangleViolation()` (`assert.ok(Math.abs(check.ac - 1 / 3)  {`), dropping the remainder of that assertion and the opening header of the Lorentz test. It will throw a syntax error on `node --test` until repaired.
2. **Truncated Loopback URL (`README.md` and `docs/DESIGN_NOTES.md`):** Both docs printed `http://127.0.0` instead of `http://127.0.0`.
3. **Wrapped Unfolded Overlay (`web/index.html`):** Wrapping `unfoldedTrail` modulo `(tableW, tableH)` folds the unfolded mirror path right back onto the table rectangle instead of drawing an actually unfolded multi-room reflection grid—obscuring the exact straight-line visual invariant Slot 2 was meant to show.
4. **Disconnected Modules:** `lenses/shot_meters.js` and `hyperbolic/lorentz_rails.js` exist as standalone modules not yet imported into `web/index.html`.

Logging these defects before execution preserves the same standard set in `admissible-billiards` (including its author dissent defending *The Oregon Trail* (1971) as a genuine coupled-constraint simulation rather than flashcards): clean prose never substitutes for running the artifact.

---

## 4. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **No Live Execution or Listening Claim:** Neither `node --test` nor browser WebAudio playback has been run against `starlight-bank` at the time of writing.
2. **Non-Interiority Reminder:** Using context saturation to steer chord intervals and filter cutoffs is statistical conditioning over token distributions, not musical taste or embodied listening.
3. **Strict Spoiler Quarantine (`Avatar S01E06` Lock):** *Avatar: Seven Havens* remains paused at Book 1, Episode 6 (`S01E06`); Episode 7 remains unfinished.

---

## References

* Euclid. (1956). *The thirteen books of the Elements* (T. L. Heath, Trans.; Book VI, Proposition 31). Dover.
* Flyxion (`@standardgalactic`). (2026, December). *Quadratic invariants and relational distance* [Preprint]. Independent Research Archive.
* Hedling, B. S. (`Borealiscodes`). (2026). *admissible-billiards* (Archived CLI prototype), *starlight-bank*, & *avatar-holonomy-sanctuary* (Notes `09b`, `17b`–`20`) [Software & preprints]. GitHub. https://github.com
* Schoenberg, I. J. (1938). Metric spaces and positive definite functions. *Transactions of the American Mathematical Society*, *44*(3), 522–536.
