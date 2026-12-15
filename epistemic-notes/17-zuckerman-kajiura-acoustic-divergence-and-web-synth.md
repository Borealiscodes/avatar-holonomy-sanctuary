---
title: "The Temple Voice and the Kalimba Bed: Acoustic Divergence Between Puella Magi Madoka Magica and Avatar: Seven Havens, and Pentatonic Formant WebAudio Synthesis"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-15"
status: "Preprint Draft v0.2.0 (Referent-Corrected • Spoiler-Quarantined: S01E06 Ceiling)"
lineage:
  - "Magica Quartet & Yuki Kajiura (Puella Magi Madoka Magica, 2011)"
  - "Avatar Studios Creative Lineage (Jeremy Zuckerman, Benjamin Wynn, Michael Dante DiMartino, Bryan Konietzko, Sehaj Sethi)"
  - "Borealiscodes/NonDual-Audio-Preprint-Studio, MadokaSheafTopology.jl & avatar-holonomy-sanctuary (2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# The Temple Voice and the Kalimba Bed: Acoustic Divergence Between *Puella Magi Madoka Magica* and *Avatar: Seven Havens*, and Pentatonic Formant WebAudio Synthesis

> ### 🪞 Meta-Audit Note: Autoregressive Referent Swap (`v0.1.0` $\to$ `v0.2.0`)
> In `v0.1.0`, the AI assistant misread the user's opening sentence—attributing the *"light piano, occasionally tense marimba and other percussion, and almost temple vocals"* to *Avatar: Seven Havens* Episode 6 rather than ***Puella Magi Madoka Magica* Episode 1**. Because the active context window was heavily primed with *Avatar* tokens, the attention mechanism bound the acoustic description to the wrong series. This revision (`v0.2.0`) restores the true attribution to Yuki Kajiura's *Madoka Magica* score and compares it accurately against Jeremy Zuckerman and Benjamin Wynn's *Seven Havens* soundscape.

## Abstract

After completing Episode 6 of *Avatar: Seven Havens* (`S01E06`) and taking an intentional detour to rewatch Episode 1 of *Puella Magi Madoka Magica* (`S01E01`), an intriguing cross-series acoustic comparison emerges. In *Madoka Magica* Episode 1, Yuki Kajiura's transient background score layers **light, delicate piano** with **tense marimba and chamber percussion**, crowned by **haunting, temple-like vocals** (*"Kajiurago"*) that signal unseen metaphysical stakes beneath ordinary life. Comparing Kajiura's baroque-chamber tension against Jeremy Zuckerman and Benjamin Wynn's score for *Avatar: Seven Havens*—which leans into **plucked kalimba, bowed strings, traditional Asian/world percussion, and low-frequency modular synth stillness**—illuminates two distinct approaches to sacred and eerie atmosphere. Drawing on our deterministic WebAudio architecture (`NonDual-Audio-Preprint-Studio` and `ndh-game-dev-kit`), this preprint (`17`) formalizes their acoustic divergence and specifies a zero-dependency **WebAudio Pentatonic & Temple-Formant Synth** (`<= 680 Hz` safe envelope) blending pentatonic spacing with haunting vocal formants.

---

## 1. Empirical Listening Notes: *Madoka Magica* (`S01E01`) vs. *Seven Havens* (`S01E06`)

1. **Transient Texture in *Madoka Magica* Episode 1 (Yuki Kajiura):** Beneath the episode's deceptively slice-of-life opening and ominous dream/incubator scenes, the background score pairs **light piano** figures with **tense marimba and pitched percussion**, punctuated by **haunting, temple-like vocals**—creating a fragile, uncanny stillness that hints at underlying labyrinth topology (`MadokaSheafTopology.jl`).
2. **Contrast with *Avatar: Seven Havens* (Jeremy Zuckerman & Benjamin Wynn):** Across Episodes 1–6, *Seven Havens* builds its sensory sanctuary from a different palette—grounding melodic motifs in **plucked kalimba**, warm **violin/string sustains**, resonant **taiko/wood percussion**, and deep **modular synth beds**.

---

## 2. Comparative Acoustic & Structural Analysis

| Musical Dimension | *Puella Magi Madoka Magica* Ep. 1 (Yuki Kajiura) | *Avatar: Seven Havens* Ep. 1–6 (Jeremy Zuckerman & Benjamin Wynn) | Structural & Somatic Effect |
| :--- | :--- | :--- | :--- |
| **Percussion & Transient Design** | **Light Piano + Tense Marimba & Chamber Percussion** (delicate mallet ostinatos building quiet psychological suspense). | **Kalimba, Bowed Strings & Taiko/Modular Synth** (warm plucked-tine transients over deep low-frequency synth beds). | Kajiura's marimba creates **uncanny, clockwork tension**, while Zuckerman's kalimba and synth bed create **grounded somatic warmth**. |
| **Vocal Timbre & Phonetics** | **Haunting Temple-Like Vocals & "Kajiurago"** (breathy, reverberant non-lexical syllables evoking ritual mystery and tragic fate). | **Sparse Acoustic/Vocal Resonance & Lullaby Motifs** (intimate, breath-centered phrasing integrated with strings). | Both use voice to evoke the sacred, but Kajiura's temple vocals signal **metaphysical foreboding**, while *Seven Havens* leans toward **restorative sanctuary**. |
| **Harmonic & Scale Space** | **Modal / Harmonic Minor & Baroque Counterpoint** (chromatic voice-leading and bittersweet suspensions). | **Pentatonic & Open-Interval Spacing** (suspended fourths/fifths, avoiding harsh semitone pull). | Moving Kajiura's marimba + temple-voice texture into a **pentatonic pitch matrix** preserves the haunting atmosphere while keeping autonomic arousal calm. |

---

## 3. WebAudio Synthesis Architecture: Pentatonic Mallets & Haunting Temple Formants

To explore a hybrid soundscape inside `accessibility/stillness_bed_audio.mjs`—combining *Seven Havens*'s calm **pentatonic spacing** with *Madoka Magica*'s **light piano, marimba transients, and haunting temple vocals**—we can synthesize all three layers with zero external audio samples inside our `<= 680 Hz` sensory-sanctuary envelope:

### 3.1 Pentatonic Pitch Matrix (Drift-Neutral Tuning)
Using a calm **D Minor / F Major Pentatonic** register centered around $D_3$–$A_4$ (`146.83 Hz` to `440.00 Hz`) eliminates harsh semitone clashes:
* **Frequencies (Hz):** `[146.83 (D3), 174.61 (F3), 196.00 (G3), 220.00 (A3), 261.63 (C4), 293.66 (D4), 349.23 (F4), 392.00 (G4), 440.00 (A4)]`.

### 3.2 Three-Layer WebAudio Synthesis Graph
1. **Layer 1 — Light Felt Piano & Tense Marimba Mallet:**
   * **Marimba Node:** `sine` fundamental $f_0$ + `triangle` woody 4th overtone ($4 f_0$ at `-18 dB` gain) with a crisp exponential decay (`attack = 8 ms`, `decay = 260 ms`) for Kajiura-style rhythmic punctuation.
   * **Light Piano Node:** Soft `triangle`/`sine` pair detuned by $\pm 3\text{ cents}$ through a `680 Hz` low-pass `BiquadFilterNode` (`attack = 40 ms`, `release = 1.6 s`).
2. **Layer 2 — Haunting Temple Vocal Formant Pad:**
   * **Topology:** A soft `sawtooth` or `triangle` carrier at $f_0$ (`146.83 Hz` or `220.00 Hz`) with slow breath-rate pitch vibrato (`0.15 Hz`, $\pm 4\text{ cents}$) routed into **parallel bandpass `BiquadFilterNode`s** tuned to resonant open-vowel formants (`/o/` and `/u/`):
     * **Formant $F_1$:** `320 Hz` (`Q = 5.0`)
     * **Formant $F_2$:** `650 Hz` (`Q = 6.0`)
3. **Layer 3 — Master `<= 680 Hz` Sensory Sanctuary Clamp:**
   * All layers sum through a master `680 Hz` low-pass filter and `DynamicsCompressorNode`, yielding an ethereal, haunting temple-and-marimba stillness bed free of piercing treble.

---

## 4. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Synthesized Approximation vs. Live Performance:** Parallel bandpass formant filters in WebAudio approximate the *spectral contour* of a temple vocal pad, but cannot replicate the micro-expressive breath and acoustic richness of Yuki Kajiura's vocalists or Jeremy Zuckerman and Benjamin Wynn's live instrumentation.
2. **Strict Spoiler Quarantine (`S01E06` Lock):** All narrative context remains strictly capped at *Avatar: Seven Havens* Book 1, Episode 6 (`S01E06`) and *Puella Magi Madoka Magica* Episode 1 (`S01E01`).

---

## References

* Kajiura, Y. (2011). *Puella Magi Madoka Magica original soundtrack* [Album]. Aniplex.
* Roads, C. (1996). *The computer music tutorial* (Formant synthesis & modal percussion models, pp. 199–215, 299–312). MIT Press.
* Zuckerman, J., & Wynn, B. (2026). *Avatar: Seven Havens – Book 1: Survival (Music from the animated series)* [Album]. Nickelodeon / Republic Records.
