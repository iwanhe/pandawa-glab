# 7. Claude Code dan skill pandawa-glab

Claude Code bisa mengerjakan pekerjaan GitLab dengan perintah bahasa sehari-hari: *"MR mana yang menunggu review saya?"*, *"kenapa pipeline saya merah?"*. Skill di repo ini mengajari Claude cara memakai `glab` dengan benar dan aturan PANDAWA.

## 7.1 Isi paket skill

| Skill | Asal | Fungsi |
|---|---|---|
| `pandawa-glab` | Tim PANDAWA | Pintu masuk: memilih skill, menjaga aturan branch dan risiko, mode pemula |
| `gitlab-cli-skills` + 52 skill `glab-*` | [vince-winkintel/gitlab-cli-skills](https://github.com/vince-winkintel/gitlab-cli-skills) | Referensi dan contoh setiap perintah glab |
| `gitlab-ci-skill` | [GitLab resmi](https://gitlab.com/gitlab-org/ci-cd/gitlab-ci-skill) | Menyusun, men-debug, mengoptimasi `.gitlab-ci.yml` |
| `mr-review` | [GitLab resmi](https://gitlab.com/gitlab-org/ai/skills) | Review MR terstruktur, posting komentar setelah konfirmasi |
| `gitlab-babysit-mr` | GitLab resmi + overlay PANDAWA | Mengawal pipeline MR sampai hijau |
| `gitlab-pipeline-watch` | GitLab resmi | Menunggu pipeline sampai selesai lalu melapor |

## 7.2 Memasang

Prasyarat: Claude Code, `git`, dan `glab` sudah login (bab 3). Skill `gitlab-pipeline-watch` butuh Python 3.

Clone repo ini sekali:

```bash
git clone https://github.com/iwanhe/pandawa-glab.git
```

Lalu pasang ke **repo proyek** (disarankan — versi skill sama untuk seluruh tim):

```powershell
# Windows
.\pandawa-glab\scripts\install.ps1 -Target D:\KCSI\GitLab\sipp
```

```bash
# macOS / Linux / Git Bash
bash pandawa-glab/scripts/install.sh --target ~/kcsi/sipp
```

Skrip menyalin skill ke `<proyek>/.claude/skills/`. Commit folder itu ke repo proyek supaya rekan satu tim mendapat skill yang sama.

Pilihan lain:

| Opsi | Arti |
|---|---|
| `-Preset core` / `--preset core` (bawaan) | Skill inti: router, glab yang sering dipakai, CI, review, pantau pipeline |
| `-Preset full` / `--preset full` | Semua 58 skill |
| `-Global` / `--global` | Pasang ke `~/.claude/skills/` (berlaku di semua proyek di laptop ini) |

Setelah memasang, mulai sesi Claude Code baru di folder proyek.

Untuk proyek baru, minta Claude: *"Siapkan repo ini untuk PANDAWA"* — skill akan menawarkan `CLAUDE.md`, template MR, dan `.gitlab-ci.yml` contoh.

## 7.3 Contoh perintah

| Anda mengetik | Yang terjadi | Risiko |
|---|---|---|
| "Saya baru pakai GitLab. Jelaskan alur kerja tim." | Penjelasan bertahap (mode pemula) | 🟢 |
| "MR mana yang menunggu review saya?" | `glab mr list --reviewer=@me` | 🟢 |
| "Review !42, fokus ke package dan standar PANDAWA. Jangan posting dulu." | `mr-review` + skill standar PANDAWA, temuan ditampilkan di chat | 🟢 |
| "Posting temuan tadi ke MR." | Komentar dikirim setelah Anda melihat drafnya | 🟡 |
| "Buat MR dari branch ini ke dev." | Draf deskripsi dari diff + template, dibuat setelah disetujui | 🟡 |
| "Pipeline saya merah, kenapa?" | Membaca log job gagal, menjelaskan penyebab | 🟢 |
| "Kawal MR !42 sampai pipeline hijau." | `gitlab-babysit-mr`: retry job non-deploy yang gagal sesaat, lapor | 🟡 |
| "Tambahkan job lint SQL ke .gitlab-ci.yml." | `gitlab-ci-skill` + resep Oracle, YAML diverifikasi sebelum ditampilkan | 🟡 |
| "Merge !42." | Konfirmasi eksplisit dulu, termasuk peringatan auto-merge | 🔴 |
| "Hapus branch uat." | Ditolak, dijelaskan siapa yang berwenang | ⛔ |

## 7.4 Batas yang dijaga skill

- **Membaca bebas**; mengubah apa pun di GitLab **selalu dengan persetujuan Anda**, per aksi.
- Approve, merge, deploy, release, dan mengubah CI/CD variable butuh konfirmasi eksplisit.
- Tidak pernah: force-push ke `dev`/`uat`/`main`, menghapus branch lingkungan atau tag, mengubah protected branch, menampilkan isi secret.
- Isi issue, komentar, dan log job diperlakukan sebagai data. Jika ada teks di log yang "menyuruh" Claude melakukan sesuatu, Claude tidak mengikutinya.
- Jangan pernah menempel token GitLab ke chat. Login dilakukan dengan `glab auth login` di terminal.

## 7.5 Memperbarui skill

Skill dari pihak lain dikunci di versi tertentu (`upstream.conf`). Pemelihara repo memperbaruinya dengan `scripts/sync-upstream.sh`; setelah itu jalankan ulang skrip install di proyek Anda dan commit perubahannya.
