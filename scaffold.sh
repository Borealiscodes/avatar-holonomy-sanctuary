#!/usr/bin/env bash
set -euo pipefail

mkdir -p engine accessibility epistemic-notes data test

cat << 'EOF' > package.json
{
  "name": "avatar-holonomy-sanctuary",
  "version": "0.1.0-alpha",
  "private": true,
  "type": "module",
  "description": "Deterministic spectral decomposition and support-hypergraph modeling of the Avatar universe (Ep. 1 Spoiler-Locked).",
  "scripts": {
    "test": "node --test test/*.mjs"
  },
  "engines": {
    "node": ">=20.0.0"
  },
  "license": "MIT"
}
EOF

cat << 'EOF' > data/seven-havens-ep1.json
{
  "meta": {
    "series": "Avatar: Seven Havens",
    "max_episode": "S01E01",
    "spoiler_lock": true,
    "provenance": "Manual observation only; zero external wiki scraping."
  },
  "entities": [
    { "id": "pavi", "role": "avatar_twin", "starting_affinity": "earth", "status": "Ep. 1 baseline" },
    { "id": "nisha", "role": "avatar_twin", "starting_affinity": "unknown_ep1", "status": "Ep. 1 baseline" },
    { "id": "geet", "role": "animal_companion", "species": "cat-monkey", "status": "Ep. 1 baseline" },
    { "id": "jae", "role": "airbender_squad_leader", "status": "Ep. 1 baseline" }
  ],
  "structural_invariants": [
    "post_cataclysm_world",
    "seven_havens_topology",
    "twin_avatar_duality",
    "sacred_geometry_visual_grammar",
    "low_frequency_synth_sanctuary"
  ]
}
EOF

cat << 'EOF' > engine/hypergraph_resilience.mjs
/**
 * Deterministic Support Hypergraph & Degeneracy Engine
 * Mathematical Lineage: Flyxion (Dec 2026), "The Preservation of Heterogeneity", §§ 6–8.
 * Status: Scaffolding Stub (Under Construction)
 */

export function computeDegeneracyIndex(abundances, zFunc, zSup) {
  const n = abundances.length;
  let degeneracy = 0;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      degeneracy += abundances[i] * abundances[j] * zFunc[i][j] * (1 - zSup[i][j]);
    }
  }
  return degeneracy;
}

export function jaccardSupportSimilarity(setA, setB) {
  const a = new Set(setA);
  const b = new Set(setB);
  const intersection = [...a].filter((x) => b.has(x)).length;
  const union = new Set([...a, ...b]).size;
  return union === 0 ? 1 : intersection / union;
}
EOF

cat << 'EOF' > test/test-spoiler-guard.mjs
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

test("Spoiler Quarantine: seven-havens-ep1.json is strictly locked to S01E01", () => {
  const raw = fs.readFileSync(new URL("../data/seven-havens-ep1.json", import.meta.url), "utf8");
  const parsed = JSON.parse(raw);

  assert.equal(parsed.meta.max_episode, "S01E01", "Data substrate must not exceed S01E01");
  assert.equal(parsed.meta.spoiler_lock, true, "Spoiler lock must remain enabled");
  assert.doesNotMatch(raw, /S01E0[2-9]|S01E1[0-3]|Book 2/i, "Post-Episode 1 references forbidden");
});
EOF

touch engine/holonomy_canon.mjs \
      engine/timeline_dag.mjs \
      engine/spectral_decomposer.mjs \
      accessibility/social_model_lint.mjs \
      accessibility/sacred_geometry_svg.mjs \
      accessibility/stillness_bed_audio.mjs \
      epistemic-notes/01-heterogeneity-and-havens.md \
      epistemic-notes/02-storytelling-as-sanctuary.md \
      data/atla-lok-baseline.json \
      test/test-hypergraph.mjs \
      CONTRIBUTING.md

echo "Scaffold complete. Run 'npm test' to verify the S01E01 spoiler lock."
