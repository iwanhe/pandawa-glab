#!/usr/bin/env python3
"""Validasi struktur repo pandawa-glab.

Memeriksa:
  1. Setiap skills/<dir>/SKILL.md punya frontmatter YAML dengan `name` == <dir> dan `description`.
  2. Nama skill unik.
  3. Semua tautan relatif Markdown di skills/, docs/, dan file root mengarah ke file yang ada.
  4. Setiap skill di scripts/preset-core.txt ada.
  5. Semua overlay PANDAWA terpasang (scripts/sync-upstream.sh --check).

Peringatan (tidak menggagalkan): description > 1024 karakter (batas Agent Skills) pada skill upstream.

Jalankan: python3 scripts/validate.py
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
OWN_SKILLS = {"pandawa-glab"}
LINK_RE = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
FENCE_RE = re.compile(r"^(```|~~~)")

errors: list[str] = []
warnings: list[str] = []


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError("tidak diawali frontmatter '---'")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("frontmatter tidak ditutup")
    data = yaml.safe_load(text[3:end])
    if not isinstance(data, dict):
        raise ValueError("frontmatter bukan mapping YAML")
    return data


def check_skills() -> None:
    names: dict[str, Path] = {}
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        d = skill_md.parent
        try:
            fm = frontmatter(skill_md)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{skill_md.relative_to(ROOT)}: {exc}")
            continue
        name, desc = fm.get("name"), fm.get("description")
        if name != d.name:
            errors.append(f"{skill_md.relative_to(ROOT)}: name '{name}' != nama folder '{d.name}'")
        if not desc or not str(desc).strip():
            errors.append(f"{skill_md.relative_to(ROOT)}: description kosong")
        elif len(str(desc)) > 1024:
            msg = f"{skill_md.relative_to(ROOT)}: description {len(str(desc))} karakter (> 1024)"
            (errors if d.name in OWN_SKILLS else warnings).append(msg)
        if name in names:
            errors.append(f"nama skill ganda '{name}': {names[name]} dan {d}")
        names[str(name)] = d
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if not (d / "SKILL.md").exists():
            errors.append(f"{d.relative_to(ROOT)}: folder skill tanpa SKILL.md")
    print(f"skill: {len(names)}")


def markdown_files():
    yield from ROOT.glob("*.md")
    yield from (ROOT / "docs").rglob("*.md")
    yield from SKILLS.rglob("*.md")


def check_links() -> None:
    count = 0
    for md in markdown_files():
        in_fence = False
        for lineno, line in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if FENCE_RE.match(line.strip()):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for target in LINK_RE.findall(line):
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue  # http:, https:, mailto:, ...
                count += 1
                if not (md.parent / target).exists():
                    errors.append(f"{md.relative_to(ROOT)}:{lineno}: tautan rusak -> {target}")
    print(f"tautan relatif diperiksa: {count}")


def check_preset() -> None:
    preset = ROOT / "scripts" / "preset-core.txt"
    for line in preset.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#") and not (SKILLS / s / "SKILL.md").exists():
            errors.append(f"scripts/preset-core.txt: skill '{s}' tidak ada")


def check_overlays() -> None:
    r = subprocess.run(["bash", str(ROOT / "scripts" / "sync-upstream.sh"), "--check"],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    if r.returncode != 0:
        errors.append("overlay: " + (r.stderr.strip() or "gagal"))


def main() -> int:
    check_skills()
    check_links()
    check_preset()
    check_overlays()
    for w in warnings:
        print(f"PERINGATAN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print("OK" if not errors else f"{len(errors)} error")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
