# pandawa-glab

Paket skill Claude Code dan panduan GitLab untuk **Tim PANDAWA** (IT Upstream Development, PT Karya Cipta Solusi Internasional).

Repo ini menggabungkan skill GitLab terbaik yang tersedia, menambahkan aturan kerja PANDAWA di atasnya, dan menyertakan panduan lengkap berbahasa Indonesia untuk anggota tim yang **baru pertama kali memakai GitLab**.

## Isi

| Bagian | Untuk siapa | Isi |
|---|---|---|
| [`docs/`](docs/00-mulai-di-sini.md) | Semua anggota tim, terutama pemula | Panduan bertahap: konsep, persiapan laptop, alur kerja harian, merge request, CI/CD, keamanan, glosarium, contekan |
| [`skills/pandawa-glab/`](skills/pandawa-glab/SKILL.md) | Claude Code | Skill pintu masuk: memilih skill yang tepat, menjaga alur branch `dev`/`uat`/`main`, matriks risiko, mode pemula, template proyek |
| `skills/` lainnya | Claude Code | 57 skill dari upstream (lihat tabel di bawah) |
| [`skills/pandawa-glab/assets/`](skills/pandawa-glab/assets/) | Maintainer proyek | `.gitlab-ci.yml` contoh untuk Oracle APEX/EBS, template MR, `CLAUDE.md` proyek |
| [`scripts/`](scripts/) | Pemasang dan pemelihara | Install (Windows/bash), sinkron upstream, validasi |

## Mulai cepat

**Baru pakai GitLab?** Baca [docs/00-mulai-di-sini.md](docs/00-mulai-di-sini.md).

**Memasang skill ke proyek** (butuh `git`, `glab` yang sudah login, dan Claude Code):

```powershell
git clone https://github.com/iwanhe/pandawa-glab.git
.\pandawa-glab\scripts\install.ps1 -Target D:\KCSI\GitLab\<proyek>        # Windows
```

```bash
bash pandawa-glab/scripts/install.sh --target ~/kcsi/<proyek>               # macOS / Linux / Git Bash
```

Preset `core` (bawaan) memasang 20 skill inti; `-Preset full` / `--preset full` memasang semua 58. Tambahkan `-Global` / `--global` untuk memasang ke `~/.claude/skills`. Detail di [docs/07-claude-code-dan-skill.md](docs/07-claude-code-dan-skill.md).

Lalu di Claude Code, cukup minta dengan bahasa sehari-hari:

- *"Saya baru pakai GitLab, jelaskan alur kerja tim."*
- *"MR mana yang menunggu review saya?"*
- *"Review !42 dengan standar PANDAWA, jangan posting dulu."*
- *"Pipeline saya merah, kenapa?"*
- *"Siapkan repo ini untuk PANDAWA."*

## Komposisi skill

| Kebutuhan | Skill | Sumber | Versi terkunci |
|---|---|---|---|
| Pintu masuk + aturan PANDAWA | `pandawa-glab` | Repo ini | — |
| Operasi `glab` (MR, issue, CI, release, variable, runner, …) | `gitlab-cli-skills` + 52 `glab-*` | [vince-winkintel/gitlab-cli-skills](https://github.com/vince-winkintel/gitlab-cli-skills) (MIT) | `48d79c2` (v1.13.43) |
| Menyusun / debug / optimasi `.gitlab-ci.yml` | `gitlab-ci-skill` | [gitlab-org/ci-cd/gitlab-ci-skill](https://gitlab.com/gitlab-org/ci-cd/gitlab-ci-skill) (MIT) | `c3fb60f` |
| Review MR | `mr-review` | [gitlab-org/ai/skills](https://gitlab.com/gitlab-org/ai/skills) (MIT) | `01b04c3` |
| Mengawal pipeline MR sampai hijau | `gitlab-babysit-mr` + overlay PANDAWA | gitlab-org/ai/skills (MIT) | `01b04c3` |
| Menunggu pipeline sampai selesai | `gitlab-pipeline-watch` | gitlab-org/ai/skills (MIT) | `01b04c3` |

Repo lain yang dievaluasi tetapi **tidak** dipakai: `lucacri/Claude-Gitlab-documentation` (dokumentasi statis, banyak bagian belum ditulis, tidak diperbarui sejak Nov 2025), `vershart/gitlab-skills` (fork lama repo resmi), `ekohe/gitlab-skill` (token disimpan sebagai teks biasa, push otomatis), `grandcamel/GitLab-Assistant-Skills` (tidak diperbarui sejak Jan 2026; ide label risikonya dipakai di matriks risiko `pandawa-glab`).

Alternatif masa depan: `glab` kini membawa skill bawaannya sendiri (`glab skills`). Fitur itu masih berstatus eksperimen; jika sudah stabil, pertimbangkan menggantikan skill `glab-*` pihak ketiga.

## Penyesuaian PANDAWA terhadap skill upstream

Skill upstream disalin **tanpa diubah**, kecuali yang tercatat sebagai patch di [`overlays/`](overlays/):

| Overlay | Perubahan |
|---|---|
| [`gitlab-babysit-mr.patch`](overlays/gitlab-babysit-mr.patch) | Tanpa delegasi ke bot Duo Developer; perbaikan lint hanya sebagai usulan; izin sebelum posting laporan; tidak me-retry job deploy; target branch `dev`/`uat`/`main` alih-alih `master`; tanpa commit langsung ke branch lingkungan |

Aturan lain (matriks risiko, alur branch, kewajiban konfirmasi) ada di skill `pandawa-glab`, yang menjadi pintu masuk semua pekerjaan GitLab.

## Pemeliharaan

```bash
# Perbarui skill upstream: ubah commit_sha di upstream.conf, lalu
bash scripts/sync-upstream.sh
python3 scripts/validate.py            # struktur skill, tautan, preset, overlay
python3 tests/test_ci_template.py      # perilaku pipeline contoh
```

Workflow GitHub Actions [`validate.yml`](.github/workflows/validate.yml) menjalankan pemeriksaan ini, `glci lint` atas pipeline contoh, dan uji install di Windows serta Linux pada setiap push dan pull request.

## Lisensi

Konten milik Tim PANDAWA (skill `pandawa-glab`, `docs/`, `scripts/`, `overlays/`, `tests/`) berlisensi MIT — lihat [LICENSE](LICENSE). Skill upstream tetap di bawah lisensi aslinya; lihat [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) dan folder [`licenses/`](licenses/).
