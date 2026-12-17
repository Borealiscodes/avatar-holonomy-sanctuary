---
title: "Manifests Over Monoliths: How Flyxion Built 'The Measure of Things Unseen' in Micromegas, and What Is Achievable on Constrained Mobile + CI Hardware"
author: "Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)"
date: "2026-12-17"
status: "Preprint Draft v0.1.0 (Meta-Production Audit • Avatar S01E06 Ceiling Intact)"
lineage:
  - "Flyxion (@standardgalactic), Micromegas & The Measure of Things Unseen (2026)"
  - "Borealiscodes/fallen-angel-riff-specimen & ableton-mcp-server (2026)"
  - "Borealiscodes/avatar-holonomy-sanctuary (Notes 18–19, Dec 2026)"
license: "MIT / Moral Rights Asserted under Berne Convention Art. 6bis"
---

# Manifests Over Monoliths: How Flyxion Built *The Measure of Things Unseen* in `Micromegas`, and What Is Achievable on Constrained Mobile + CI Hardware

## Abstract

After auditing our own `fallen-angel-riff-specimen` renders (`Notes 18–18d`), examining **Flyxion's (`@standardgalactic`)** [`micromegas`](https://github.com/standardgalactic/micromegas) repository—specifically the philosophical music film ***The Measure of Things Unseen***—reveals *how* Flyxion achieved high lyrical and musical coherence without relying on fragile single-prompt generation. Rather than asking one neural model to improvise an entire film score in one pass, Flyxion decoupled **candidate generation** (26 subjects across 104 local compositions) from **deterministic temporal assembly** (an editable manifest stitched via Bash, Python, and FFmpeg, paired with aligned `.txt` lyrics and `.vtt` subtitle tracks). Evaluating this architecture against **ARM64 mobile hardware + GitHub Actions CI** establishes a clear engineering verdict: **lyrical coherence and deterministic manifest assembly are 100% achievable on mobile + CI**, whereas **studio-grade vocal and instrumental realism hits a hard compute ceiling** without local GPU inference or human vocal recordings.

---

## 1. How Flyxion Pulled Off *The Measure of Things Unseen* (`standardgalactic/micromegas`)

Inspecting the repository structure of [`standardgalactic/micromegas`](https://github.com/standardgalactic/micromegas) shows four architectural choices that explain its coherence:

1. **Decoupling Synthesis from Temporal Composition:** Flyxion separated raw media generation from timeline assembly. Candidates live in `images/`, `prompts/`, and `renders/`, while `manifests/`, `scripts/`, and `workflows/` govern sequencing—allowing the entire film to be re-edited and re-rendered deterministically via **Bash, Python, and FFmpeg** without re-running expensive neural inference.
2. **Human-Authored Philosophical Libretto (Aligned `.txt` & `.vtt`):** The lyrical coherence of *The Measure of Things Unseen* does not come from an LLM hallucinating rhymes; it comes from a structured, Voltaire-inspired text (`The Measure of Things Unseen.txt`) synchronized to exact timecodes (`The Measure of Things Unseen.vtt`) before audio rendering.
3. **Curated Multi-Candidate Selection (`104` Compositions $\to$ Final Cut):** Instead of accepting the first stochastic output, Flyxion generated 104 local candidate assets across 26 visual/narrative subjects and used a dedicated human review interface (`review.html`) to select only the strongest takes.
4. **Local Workstation Inference (`Stable Diffusion` / `ComfyUI` + Local Audio):** Heavy neural rendering ran locally on dedicated GPU hardware (derived from his *Planet Design* infrastructure), keeping prompts, seeds, and editorial decisions completely sovereign.

---

## 2. Feasibility Audit: Can Mobile + GitHub Actions CI Reach That Level?

Comparing Flyxion's local GPU studio against an **ARM64 phone (Termux) + free GitHub Actions CI** clarifies exactly where parity is possible and where hardware physics sets a boundary:

* **What IS 100% Achievable on Mobile + CI (Full Parity):**
  * **Lyrical & Narrative Coherence:** Writing structured, human-authored lyrics, essays, or libretti (`.txt` + `.vtt` timecoded manifests) requires zero GPU power and runs natively on any phone.
  * **Deterministic Manifest Orchestration:** Flyxion's exact `manifests/` + `Python` + `Bash` + `FFmpeg` assembly pipeline runs effortlessly in GitHub Actions CI and Termux—stitching stems, subtitles, and static/SVG frames into deterministic `.mp4` or `.mp3` builds.
  * **Symbolic MIDI & Multi-Candidate Curation:** Generating 20–50 deterministic MIDI variations (`fallen-angel-riff-specimen`) and reviewing them via a lightweight local `review.html` page works identically on mobile.
* **Where Mobile + CI Hits a Hard Ceiling (Timbral & Vocal Realism):**
  * **No Local GPU Diffusion / Heavy Neural Audio:** Standard GitHub Actions runners (`ubuntu-latest`) provide CPU-only VMs with strict job timeouts and disk limits, and ARM64 phones cannot run multi-gigabyte diffusion or neural singing models locally.
  * **Vocal & Instrumental Realism Gap:** Without either a local GPU workstation (running models like ComfyUI/AudioCraft/ACE-Step) or a human vocalist recording into a microphone, CPU-only CI is limited to **General MIDI SoundFonts (`FluidSynth`)**, **lightweight WebAudio synths**, or **spoken-word neural TTS (`Piper VITS`)**—which capture structural rhythm and spoken clarity, but cannot match rich studio singing or lush analog orchestration.

---

## 3. Practical Hybrid Strategy for Constrained Devices

To capture the *spirit* of Flyxion's `micromegas` workflow on a phone + CI without pretending CPU SoundFonts are a studio orchestra:

1. **Adopt the Manifest + `.vtt` Architecture:** Separate your lyrics/script (`.txt`/`.vtt`), symbolic score (`scripts/*.py`), and final `FFmpeg` assembly (`workflows/`) so every piece is modular and reproducible.
2. **Pair Spoken `Piper VITS` (or Your Own Voice) with Clean Instrumental Beds:** Instead of forcing MIDI synths to fake singing, pair **spoken-word philosophical narration** (`Piper VITS` `.wav` rendered cleanly on Termux or CI) over sparse, non-screeching instrumental beds—turning constraint into an intentional spoken-word/electronic art form.
3. **Use `review.html` Curation:** Generate multiple deterministic seed variations in CI, download the lightweight `.mp3`/`.ogg` bundle, and curate the best takes by ear.

---

## 4. Mandatory Analytical Limitations (Zero-Flattery Standard)

1. **Inference Backend Transparency:** While `standardgalactic/micromegas` documents its visual pipeline (`Stable Diffusion` / `ComfyUI`) and timeline assembly (`Bash`, `Python`, `FFmpeg`, `.vtt`), the specific local audio synthesis checkpoint used to render `The Measure of Things Unseen.mp3` is not enumerated in the top-level README.
2. **Strict Spoiler Quarantine (`Avatar S01E06` Lock):** *Avatar: Seven Havens* remains strictly paused at Book 1, Episode 6 (`S01E06`).

---

## References

* Flyxion (`@standardgalactic`). (2026). *Micromegas: Local cinematographic synthesis and temporal composition* (`The Measure of Things Unseen`) [Software & film]. GitHub. https://github.com/standardgalactic/micromegas
* Hedling, B. S. (`Borealiscodes`). (2026). *fallen-angel-riff-specimen* (`v0.2.0`), *ableton-mcp-server* (Research fork), & *avatar-holonomy-sanctuary* (Notes `18`–`19`) [Software & preprints]. GitHub. https://github.com
