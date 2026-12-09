#!/usr/bin/env bash
# Menyalin ulang skill upstream sesuai upstream.conf, lalu menerapkan overlay PANDAWA.
#
# Pemakaian (dari root repo):
#   bash scripts/sync-upstream.sh            # sinkron semua sumber
#   bash scripts/sync-upstream.sh --check    # hanya cek apakah overlay masih bisa diterapkan
#
# Yang dilakukan:
#   1. Untuk tiap baris upstream.conf: ambil repo upstream tepat di commit_sha (shallow).
#   2. Hapus salinan lama skill tersebut di skills/, salin versi baru (tanpa .git).
#   3. Simpan LICENSE upstream di licenses/<nama>.LICENSE dan salin file_tambahan.
#   4. Terapkan semua overlays/*.patch (penyesuaian PANDAWA). Gagal = berhenti.
# Skill milik PANDAWA sendiri (skills/pandawa-glab) tidak pernah disentuh.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONF="$ROOT/upstream.conf"
SKILLS="$ROOT/skills"
LICENSES="$ROOT/licenses"
CHECK_ONLY=0
[[ "${1:-}" == "--check" ]] && CHECK_ONLY=1

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

apply_overlays() {
  shopt -s nullglob
  for p in "$ROOT"/overlays/*.patch; do
    if ! git -C "$ROOT" apply --whitespace=nowarn "$p"; then
      echo "GAGAL: overlay $(basename "$p") tidak bisa diterapkan. Perbarui patch ini terhadap versi upstream baru." >&2
      exit 1
    fi
    echo "  overlay $(basename "$p") OK"
  done
}

if [[ $CHECK_ONLY -eq 1 ]]; then
  # Overlay sudah diterapkan di working tree; cek bahwa kebalikannya bisa diterapkan.
  shopt -s nullglob
  for p in "$ROOT"/overlays/*.patch; do
    if git -C "$ROOT" apply --check --reverse --whitespace=nowarn "$p"; then
      echo "  overlay $(basename "$p") terpasang"
    else
      echo "GAGAL: overlay $(basename "$p") tidak terpasang di skills/." >&2
      exit 1
    fi
  done
  exit 0
fi

mkdir -p "$SKILLS" "$LICENSES"

while IFS='|' read -r name url sha src list extras; do
  [[ -z "${name// }" || "$name" == \#* ]] && continue
  echo "==> $name @ ${sha:0:12}"
  repo="$WORK/$name"
  git init -q "$repo"
  git -C "$repo" remote add origin "$url"
  if ! git -C "$repo" fetch -q --depth 1 origin "$sha" 2>/dev/null; then
    echo "  fetch per-SHA ditolak server, fallback ke clone penuh" >&2
    rm -rf "$repo"
    git clone -q "$url" "$repo"
  fi
  git -C "$repo" -c advice.detachedHead=false checkout -q "$sha" 2>/dev/null \
    || git -C "$repo" -c advice.detachedHead=false checkout -q FETCH_HEAD

  cp "$repo/LICENSE" "$LICENSES/$name.LICENSE"

  for pair in ${extras:-}; do
    cp "$repo/${pair%%:*}" "$SKILLS/${pair#*:}"
    echo "  + file ${pair#*:}"
  done

  if [[ "$list" == @root=* ]]; then
    dest="${list#@root=}"
    rm -rf "${SKILLS:?}/$dest"
    mkdir -p "$SKILLS/$dest"
    (cd "$repo" && tar --exclude=.git -cf - .) | (cd "$SKILLS/$dest" && tar -xf -)
    echo "  + $dest"
    continue
  fi

  base="$repo/$src"
  for pattern in $list; do
    found=0
    for dir in "$base"/$pattern; do
      [[ -f "$dir/SKILL.md" ]] || continue
      found=1
      skill="$(basename "$dir")"
      rm -rf "${SKILLS:?}/$skill"
      cp -R "$dir" "$SKILLS/$skill"
      echo "  + $skill"
    done
    [[ $found -eq 1 ]] || { echo "GAGAL: pola '$pattern' tidak ditemukan di $name" >&2; exit 1; }
  done
done < "$CONF"

echo "==> Menerapkan overlay PANDAWA"
apply_overlays
echo "Selesai. Tinjau perubahan dengan: git status && git diff --stat"
