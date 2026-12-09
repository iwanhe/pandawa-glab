#!/usr/bin/env bash
# Memasang skill pandawa-glab ke Claude Code.
#
#   bash scripts/install.sh --target <folder-repo-proyek>   # ke <proyek>/.claude/skills (disarankan)
#   bash scripts/install.sh --global                        # ke ~/.claude/skills
#   Opsi: --preset core|full (bawaan: core)   --dry-run
#
# Skill dengan nama yang sama di tujuan akan diganti. Skill lain tidak disentuh.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PRESET="core"
DEST=""
DRY=0

usage() { sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)  [[ $# -ge 2 ]] || usage 1; DEST="$2/.claude/skills"; shift 2 ;;
    --global)  DEST="$HOME/.claude/skills"; shift ;;
    --preset) [[ $# -ge 2 ]] || usage 1; PRESET="$2"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) usage 0 ;;
    *) echo "Opsi tidak dikenal: $1" >&2; usage 1 ;;
  esac
done

[[ -n "$DEST" ]] || { echo "Pilih --target <folder-proyek> atau --global" >&2; usage 1; }
if [[ "$DEST" != "$HOME/.claude/skills" && ! -d "$(dirname "$(dirname "$DEST")")" ]]; then
  echo "Folder proyek tidak ditemukan: $(dirname "$(dirname "$DEST")")" >&2; exit 1
fi

case "$PRESET" in
  core) mapfile -t SKILLS < <(grep -vE '^\s*(#|$)' "$ROOT/scripts/preset-core.txt") ;;
  full) mapfile -t SKILLS < <(cd "$ROOT/skills" && for d in */; do [[ -f "$d/SKILL.md" ]] && echo "${d%/}"; done) ;;
  *) echo "Profil tidak dikenal: $PRESET (pakai core atau full)" >&2; exit 1 ;;
esac

for s in "${SKILLS[@]}"; do
  [[ -f "$ROOT/skills/$s/SKILL.md" ]] || { echo "Skill tidak ada di repo: $s" >&2; exit 1; }
done

echo "Tujuan : $DEST"
echo "Profil : $PRESET (${#SKILLS[@]} skill)"
[[ $DRY -eq 1 ]] && { printf '  - %s\n' "${SKILLS[@]}"; echo "(dry-run, tidak ada yang disalin)"; exit 0; }

mkdir -p "$DEST"
for s in "${SKILLS[@]}"; do
  rm -rf "${DEST:?}/$s"
  cp -R "$ROOT/skills/$s" "$DEST/$s"
  echo "  + $s"
done
# File pendamping di root skills/ (SECURITY.md dan laporan audit yang ditautkan skill dengan ../)
for f in "$ROOT"/skills/*; do
  if [[ -f "$f" ]]; then cp "$f" "$DEST/"; fi
done

version="$(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null || echo unknown)"
printf 'pandawa-glab %s\nprofil %s\ndipasang %s\n' "$version" "$PRESET" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$DEST/PANDAWA_GLAB_VERSION"

echo "Selesai. Mulai sesi Claude Code baru di folder proyek."
if [[ "$DEST" != "$HOME/.claude/skills" ]]; then
  echo "Jangan lupa commit folder .claude/skills ke repo proyek agar tim memakai versi yang sama."
fi
