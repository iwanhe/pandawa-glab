# Mulai di sini

Panduan ini untuk anggota Tim PANDAWA yang **baru pertama kali memakai GitLab**, termasuk yang belum pernah memakai Git sama sekali. Tidak perlu latar belakang DevOps.

Setelah selesai membaca dan mempraktikkan, Anda bisa:

- Mengambil kode proyek dari GitLab ke laptop, mengubahnya, dan mengirim balik.
- Membuat *merge request* (MR) dan menanggapi review.
- Membaca hasil pipeline dan tahu harus berbuat apa saat pipeline gagal.
- Memakai Claude Code beserta skill di repo ini untuk mengerjakan semua hal di atas dengan bahasa sehari-hari.

## Urutan belajar

| No | Bab | Isi | Waktu baca |
|---|---|---|---|
| 1 | [Apa itu Git dan GitLab](01-apa-itu-git-dan-gitlab.md) | Gambaran besar, kenapa tim memakainya | 10 menit |
| 2 | [Konsep dasar](02-konsep-dasar.md) | Repo, commit, branch, MR, pipeline — dengan gambar | 20 menit |
| 3 | [Persiapan laptop dan akun](03-persiapan.md) | Pasang Git dan glab, login, clone repo pertama | 30 menit praktik |
| 4 | [Alur kerja harian PANDAWA](04-alur-kerja-harian.md) | Dari ambil task sampai rilis ke PROD | 20 menit |
| 5 | [Merge request](05-merge-request.md) | Membuat, me-review, menyelesaikan konflik | 20 menit |
| 6 | [CI/CD untuk pemula](06-ci-cd-pemula.md) | Pipeline, job, runner, membaca log, deploy | 25 menit |
| 7 | [Claude Code dan skill pandawa-glab](07-claude-code-dan-skill.md) | Memasang skill, contoh perintah, batas yang dijaga | 15 menit |
| 8 | [Keamanan](08-keamanan.md) | Token, secret, hal yang tidak boleh dilakukan | 10 menit |
| 9 | [Masalah umum](09-masalah-umum.md) | Error yang sering muncul dan cara mengatasinya | rujukan |
| 10 | [Glosarium](10-glosarium.md) | Kamus istilah | rujukan |
| 11 | [Contekan perintah](11-contekan.md) | Satu halaman perintah yang paling sering dipakai | rujukan |

Baca bab 1–4 berurutan. Bab berikutnya bisa dibaca saat dibutuhkan.

## Cara memakai panduan ini

- Kotak kode seperti ini adalah perintah yang diketik di terminal (PowerShell di Windows, Terminal di macOS):
  ```bash
  git status
  ```
- Teks dalam `<kurung sudut>` harus Anda ganti, misalnya `<host-gitlab-kcsi>` diganti alamat GitLab kantor.
- Tanda 🟢 berarti aman (hanya membaca), 🟡 mengubah sesuatu tapi bisa dibatalkan, 🔴 berdampak ke server atau rekan kerja — tanyakan dulu jika ragu.

## Butuh bantuan?

- Tanyakan ke Claude Code: *"Saya baru pakai GitLab, jelaskan apa itu merge request"*. Skill `pandawa-glab` akan menjawab dalam mode pemula.
- Tanyakan ke Team Leader atau Maintainer proyek untuk akses, runner, dan pengaturan proyek.
