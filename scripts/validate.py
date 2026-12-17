#!/usr/bin/env python3
"""Repository integrity check for evan-skills:
1. Validates SKILL.md YAML frontmatter (name & description) against folder names.
2. Validates all JSON plugin manifests and ensures consistent semver versions.
3. Validates all SVG assets as strict XML with no <script> tags or external http(s) loads.
4. Validates all relative Markdown links and image paths across every .md file.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

MANIFESTS = [
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".antigravity-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    "gemini-extension.json",
]

LINK_RE = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)|(?:src|srcset|href)="([^"]+)"')
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def check_skills() -> None:
    skills_dir = ROOT / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_dirs:
        fail("No skill directories found under skills/")
    for d in skill_dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            fail(f"Missing SKILL.md in {d}")
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            fail(f"{skill_md} missing YAML frontmatter start")
        end = text.find("\n---\n", 4)
        if end == -1:
            fail(f"{skill_md} missing YAML frontmatter closing ---")
        header = text[4:end]
        name_m = re.search(r"^name:\s*(\S+)\s*$", header, re.MULTILINE)
        desc_m = re.search(r"^description:\s*(.+)$", header, re.MULTILINE)
        if not name_m or name_m.group(1) != d.name:
            fail(f"{skill_md} frontmatter name mismatch (expected {d.name})")
        if not desc_m or not desc_m.group(1).strip():
            fail(f"{skill_md} missing non-empty description")


def check_manifests() -> None:
    versions: set[str] = set()
    for rel in MANIFESTS:
        path = ROOT / rel
        if not path.is_file():
            fail(f"Missing manifest: {rel}")
        data = json.loads(path.read_text(encoding="utf-8"))
        if "version" in data:
            versions.add(data["version"])
        for plugin in data.get("plugins", []):
            if "version" in plugin:
                versions.add(plugin["version"])
    if len(versions) != 1:
        fail(f"Inconsistent manifest versions: {sorted(versions)}")


def check_svgs() -> None:
    svgs = list((ROOT / "assets").glob("*.svg"))
    if not svgs:
        fail("No SVG files found in assets/")
    for svg in svgs:
        raw = svg.read_text(encoding="utf-8")
        ET.fromstring(raw)
        if "<script" in raw.lower():
            fail(f"Disallowed <script> in {svg.name}")
        if re.search(r"(?:href|src)=[\"']https?://", raw, re.IGNORECASE):
            fail(f"Disallowed external network URL inside SVG {svg.name}")


def check_markdown_links() -> None:
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        cleaned = FENCE_RE.sub("", md.read_text(encoding="utf-8"))
        for m in LINK_RE.finditer(cleaned):
            target = (m.group(1) or m.group(2) or "").strip()
            if (
                not target
                or target.startswith(("#", "http://", "https://", "mailto:"))
                or target.startswith("<")
            ):
                continue
            rel_path = target.split("#", 1)[0].strip()
            if not rel_path:
                continue
            resolved = (md.parent / rel_path).resolve()
            if not resolved.exists():
                fail(f"Broken relative link in {md.relative_to(ROOT)}: '{target}'")


def main() -> None:
    check_skills()
    check_manifests()
    check_svgs()
    check_markdown_links()
    print("OK: All skills, plugin manifests, SVG assets, and Markdown links verified.")


if __name__ == "__main__":
    main()
