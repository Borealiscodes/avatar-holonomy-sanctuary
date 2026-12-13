#!/usr/bin/env python3
"""
Deterministic WCAG-AAA Cartographic Emblem Generator for Ellora (S01E01-S01E04)
Status: Spoiler-Quarantined (S01E04 Ceiling) | Zero External Dependencies
Lineage:
  - Tier 1 (Artistic Source): Avatar Studios (DiMartino, Konietzko, Sethi, Spaulding)
  - Tier 2 (Math & Systems): Flyxion (2026), The Preservation of Heterogeneity
  - Tier 3 (Software & A11y): Borealiscodes (micromegas WCAG-AAA Emblem & avatar-holonomy-sanctuary)
"""

from pathlib import Path
import hashlib

# WCAG AAA Palette (All foregrounds >= 7.5:1 contrast against #0B0E14 obsidian ground)
PALETTE = {
    "bg_obsidian": "#0B0E14",       # Deep nocturnal slate
    "wall_gold": "#F5D061",         # 12.8:1 contrast - Outer Perimeter Wall
    "archive_cyan": "#7CE8FF",      # 13.4:1 contrast - Civil Library / Ledger Nodes
    "oral_emerald": "#6EE7B7",      # 12.1:1 contrast - Unrecorded / Oral Lullaby Custody
    "harshlands_amber": "#FDBA74",  # 11.2:1 contrast - Outer Harshlands Boundary
    "text_ivory": "#F8FAFC",        # 18.1:1 contrast - Primary Typography
    "muted_slate": "#94A3B8",       # 7.6:1 contrast  - Grid & Sacred Geometry Guides
}

LANDMARKS_EP4 = [
    {
        "id": "outer_wall",
        "label": "1. OUTER WALL & WATCH POST",
        "sub": "Ep. 1 Guard A/B Boundary | Harshlands Perimeter",
        "x": 400, "y": 115, "color": PALETTE["wall_gold"], "shape": "diamond"
    },
    {
        "id": "council_plaza",
        "label": "2. COUNCIL CHAMBER & STATUE PLAZA",
        "sub": "Law 47 Sec. 1 Statutory Governance",
        "x": 400, "y": 265, "color": PALETTE["wall_gold"], "shape": "hexagon"
    },
    {
        "id": "civil_archive",
        "label": "3. ELLORA CIVIL ARCHIVE",
        "sub": "Ep. 4 Birth, Death & Census Ledgers (Null Maternal Fibre)",
        "x": 230, "y": 410, "color": PALETTE["archive_cyan"], "shape": "square"
    },
    {
        "id": "brigade_hq",
        "label": "4. BENDING BRIGADE COMMAND",
        "sub": "Mandatory Conscription & Dual-Ledger Shunt",
        "x": 570, "y": 410, "color": PALETTE["archive_cyan"], "shape": "square"
    },
    {
        "id": "oral_sanctuary",
        "label": "5. UNRECORDED / ORAL MEMORY NODE",
        "sub": "Ep. 4 Lullaby Custody (Threatened by 'The Faceless')",
        "x": 400, "y": 555, "color": PALETTE["oral_emerald"], "shape": "circle"
    },
]


def render_node_glyph(x: int, y: int, shape: str, stroke: str) -> str:
    if shape == "diamond":
        return f'<polygon points="{x},{y-16} {x+16},{y} {x},{y+16} {x-16},{y}" fill="{PALETTE["bg_obsidian"]}" stroke="{stroke}" stroke-width="3"/>'
    if shape == "hexagon":
        return f'<polygon points="{x},{y-18} {x+16},{y-9} {x+16},{y+9} {x},{y+18} {x-16},{y+9} {x-16},{y-9}" fill="{PALETTE["bg_obsidian"]}" stroke="{stroke}" stroke-width="3"/>'
    if shape == "square":
        return f'<rect x="{x-14}" y="{y-14}" width="28" height="28" fill="{PALETTE["bg_obsidian"]}" stroke="{stroke}" stroke-width="3"/>'
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{PALETTE["bg_obsidian"]}" stroke="{stroke}" stroke-width="3"/>'


def build_svg() -> str:
    edges = [
        ((400, 115), (400, 265), PALETTE["wall_gold"], "none"),
        ((400, 265), (230, 410), PALETTE["archive_cyan"], "none"),
        ((400, 265), (570, 410), PALETTE["archive_cyan"], "none"),
        ((230, 410), (400, 555), PALETTE["oral_emerald"], "6,6"),
        ((570, 410), (400, 555), PALETTE["oral_emerald"], "6,6"),
    ]

    edge_svg = "\n  ".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.5" stroke-dasharray="{dash}"/>'
        for (x1, y1), (x2, y2), col, dash in edges
    )

    node_svg_parts = []
    for node in LANDMARKS_EP4:
        x, y, col = node["x"], node["y"], node["color"]
        glyph = render_node_glyph(x, y, node["shape"], col)
        label_y = y - 24 if node["id"] == "outer_wall" else y + 34
        sub_y = label_y + 16
        node_svg_parts.append(
            f'<g id="{node["id"]}" role="img" aria-label="{node["label"]}: {node["sub"]}">\n'
            f'    {glyph}\n'
            f'    <text x="{x}" y="{label_y}" text-anchor="middle" fill="{PALETTE["text_ivory"]}" '
            f'font-family="monospace" font-size="13" font-weight="bold">{node["label"]}</text>\n'
            f'    <text x="{x}" y="{sub_y}" text-anchor="middle" fill="{col}" '
            f'font-family="monospace" font-size="11">{node["sub"]}</text>\n'
            f'  </g>'
        )

    nodes_svg = "\n  ".join(node_svg_parts)

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://w3.org" viewBox="0 0 800 720" width="800" height="720" role="document">
  <title>Ellora Cartographic Emblem (S01E01–S01E04 Baseline)</title>
  <desc>Deterministic WCAG-AAA topological map of Ellora through Avatar: Seven Havens Episode 4, contrasting statutory archives with oral lullaby custody.</desc>

  <!-- Background -->
  <rect width="800" height="720" fill="{PALETTE["bg_obsidian"]}"/>
  <rect x="16" y="16" width="768" height="688" fill="none" stroke="{PALETTE["wall_gold"]}" stroke-width="2"/>

  <!-- Header Banner -->
  <text x="400" y="52" text-anchor="middle" fill="{PALETTE["text_ivory"]}" font-family="monospace" font-size="18" font-weight="bold">
    ELLORA TOPOLOGICAL CARTOGRAPHY EMBLEM (S01E04 LOCK)
  </text>
  <text x="400" y="74" text-anchor="middle" fill="{PALETTE["harshlands_amber"]}" font-family="monospace" font-size="12">
    WCAG-AAA (&gt;= 7.5:1) • OUTER HARSHLANDS PERIMETER vs. DUAL-LEDGER SANCTUARY
  </text>

  <!-- Sacred Geometry & Concentric Haven Rings -->
  <circle cx="400" cy="360" r="255" fill="none" stroke="{PALETTE["harshlands_amber"]}" stroke-width="2" stroke-dasharray="10,6"/>
  <circle cx="400" cy="360" r="225" fill="none" stroke="{PALETTE["wall_gold"]}" stroke-width="2.5"/>
  <polygon points="400,135 595,248 595,472 400,585 205,472 205,248" fill="none" stroke="{PALETTE["muted_slate"]}" stroke-width="1"/>

  <!-- Topological Edges -->
  {edge_svg}

  <!-- Landmark Nodes -->
  {nodes_svg}

  <!-- Footer Provenance -->
  <text x="400" y="665" text-anchor="middle" fill="{PALETTE["muted_slate"]}" font-family="monospace" font-size="11">
    Solid Lines: Statutory State Graph (Law 47 / Census) | Dashed Lines: Covert &amp; Oral Custody (Lullaby)
  </text>
  <text x="400" y="685" text-anchor="middle" fill="{PALETTE["muted_slate"]}" font-family="monospace" font-size="10">
    Provenance: Avatar Studios | Flyxion (2026) | Borealiscodes (Berne Conv. Art. 6bis) • Scope: S01E01-S01E04
  </text>
</svg>
'''


def main() -> None:
    out_dir = Path("accessibility/renders")
    out_dir.mkdir(parents=True, exist_ok=True)
    svg_content = build_svg()
    out_path = out_dir / "ellora-cartography-ep4-wcag-aaa.svg"
    out_path.write_text(svg_content, encoding="utf-8")
    digest = hashlib.sha256(svg_content.encode("utf-8")).hexdigest()
    print(f"Wrote {out_path} ({len(svg_content)} bytes)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
