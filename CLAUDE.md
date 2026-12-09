# pandawa-glab — panduan untuk kontributor (manusia dan Claude)

Repo ini adalah paket skill Claude Code + panduan GitLab untuk Tim PANDAWA. Isi milik tim ditulis dalam Bahasa Indonesia.

## Peta repo

- `skills/pandawa-glab/` — skill milik tim (router, aturan PANDAWA, aset template). Boleh diedit langsung.
- `skills/<lainnya>/`, `skills/SECURITY.md`, `skills/security-audit-99.md` — **salinan upstream**. Jangan diedit langsung.
- `overlays/*.patch` — satu-satunya cara mengubah skill upstream. Diterapkan otomatis oleh `scripts/sync-upstream.sh`.
- `upstream.conf` — sumber dan commit upstream yang dikunci.
- `docs/` — panduan pemula, berurutan `00`–`11`.
- `scripts/` — `install.sh`, `install.ps1`, `sync-upstream.sh`, `validate.py`, `preset-core.txt`.
- `tests/test_ci_template.py` — uji perilaku `skills/pandawa-glab/assets/gitlab-ci-pandawa.yml`.

## Mengubah skill upstream

1. Edit file di `skills/<skill>/` seperlunya.
2. Buat ulang patch dari salinan bersih upstream (jalankan sync di salinan terpisah, lalu `diff -ru`), simpan sebagai `overlays/<skill>.patch` dengan path `a/skills/...` dan `b/skills/...`.
3. Jalankan `bash scripts/sync-upstream.sh` — hasilnya harus identik dengan edit Anda (`git diff` kosong).
4. Catat perubahan di tabel overlay `README.md` dan di `THIRD_PARTY_NOTICES.md`.

## Memperbarui versi upstream

1. Ubah `commit_sha` di `upstream.conf`.
2. `bash scripts/sync-upstream.sh`. Jika overlay gagal diterapkan, perbarui patch-nya.
3. Tinjau `git diff --stat`, terutama skill baru/terhapus di `glab-*`; sesuaikan `scripts/preset-core.txt`, angka jumlah skill di `README.md`, `docs/07-claude-code-dan-skill.md`, dan `.github/workflows/validate.yml`.
4. Perbarui kolom commit di `README.md` dan `THIRD_PARTY_NOTICES.md`.

## Sebelum commit

```bash
python3 scripts/validate.py
python3 tests/test_ci_template.py
shellcheck scripts/install.sh scripts/sync-upstream.sh
```

Jika mengubah pipeline contoh, jalankan juga `glci lint` dan `glci show` (lihat `skills/pandawa-glab/references/resep-ci-oracle.md`).

## Konvensi

- Perintah `glab` yang ditulis di skill atau docs harus dicek terhadap help yang tersalin di `skills/glab-*/references/commands.md`.
- Setiap perintah di docs diberi tanda risiko 🟢/🟡/🔴 bila relevan, konsisten dengan `skills/pandawa-glab/references/matriks-risiko.md`.
- Aturan branch mengikuti skill `deployment-pandawa`: `dev`/`uat`/`main`, `feat/{TASK_ID}/...`, `hotfix/{TASK_ID}/...`, squash merge.
