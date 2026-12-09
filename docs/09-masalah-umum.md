# 9. Masalah umum

## Login dan akses

| Gejala | Penyebab umum | Solusi |
|---|---|---|
| `glab: command not found` / `'glab' is not recognized` | glab belum terpasang atau terminal belum dibuka ulang | Pasang (bab 3.3), tutup dan buka terminal lagi |
| `401 Unauthorized` | Token salah, kedaluwarsa, atau dicabut | Buat token baru, `glab auth login --hostname <host>` lagi |
| `403 Forbidden` | Peran Anda tidak cukup (misalnya Reporter) | Minta Maintainer menaikkan peran ke Developer |
| `404 Project Not Found` | Belum jadi anggota proyek, atau salah nama grup/proyek | Cek URL proyek di browser; minta akses |
| `glab` bekerja ke gitlab.com, bukan GitLab kantor | Host default glab masih gitlab.com | Jalankan di dalam folder repo (glab membaca remote), atau `glab config set --global host <host-gitlab-kcsi>` |
| `glab repo clone grup/proyek` mencari di host yang salah | Sama seperti di atas | Pakai URL lengkap: `glab repo clone https://<host>/grup/proyek` |
| `SSL certificate problem` | Sertifikat internal kantor belum dipercaya laptop | Minta tim infrastruktur memasang sertifikat CA kantor; jangan mematikan verifikasi SSL |

## Git sehari-hari

| Gejala | Solusi |
|---|---|
| `Your branch is behind 'origin/dev'` | `git pull` |
| `! [rejected] ... (fetch first)` saat push | Ada perubahan baru di GitLab. `git pull --rebase`, lalu `git push` |
| `! [remote rejected] ... (protected branch)` | Anda mencoba push ke `dev`/`uat`/`main`. Pindahkan commit ke branch kerja: `git switch -c feat/TASK-123/...` lalu push branch itu |
| Terlanjur commit di `dev` lokal | `git switch -c feat/TASK-123/...` (commit ikut pindah), lalu `git switch dev && git reset --hard origin/dev` 🔴 — pastikan commit sudah ada di branch baru |
| Salah pesan commit terakhir (belum di-push) | `git commit --amend -m "TASK-123: pesan benar"` |
| Ingin membatalkan perubahan file yang belum di-commit | `git restore <file>` 🔴 perubahan hilang |
| `CONFLICT (content)` saat rebase/pull | Lihat bab 5.6 |
| File berubah semua padahal tidak diedit (akhir baris) | Samakan pengaturan `core.autocrlf` dengan tim; tanyakan Team Leader |

## Merge request

| Gejala | Solusi |
|---|---|
| Tombol Merge abu-abu | Belum di-approve, pipeline belum hijau, ada thread belum resolved, atau konflik. Baca pesan di atas tombol |
| MR berisi perubahan orang lain | Branch dibuat dari branch yang salah, atau target salah. Cek source/target; biasanya branch harus dibuat ulang dari `dev` |
| Pipeline menolak MR `dev → uat` | Memang dilarang. Buat MR dari branch fitur ke `uat` |
| Lupa centang squash | Edit MR → Merge options → Squash commits, sebelum merge |

## Pipeline

| Gejala | Solusi |
|---|---|
| Job `pending` lama / *stuck* | Tidak ada runner yang cocok dengan tag job. Hubungi admin runner |
| Pipeline tidak muncul setelah push | `.gitlab-ci.yml` tidak ada/invalid, atau `workflow:rules` tidak cocok. Jalankan `glab ci lint` |
| `deploy_uat` tidak muncul | Job hanya muncul di pipeline branch `uat` setelah merge, bukan di pipeline MR |
| Job deploy gagal dengan `ORA-` | Jangan retry. Simpan log (artifact `deploy-logs/`), laporkan ke Team Leader, siapkan perbaikan atau `rollback.sql` |
| `DB_PASSWORD belum diatur` | CI/CD variable belum dibuat untuk environment itu, atau branch tidak protected sehingga variable protected tidak tersedia |

## Claude Code dan skill

| Gejala | Solusi |
|---|---|
| Claude tidak memakai skill GitLab | Pastikan skill ada di `.claude/skills/` proyek atau `~/.claude/skills/`; mulai sesi baru; sebut "GitLab" atau "glab" di permintaan |
| Claude meminta token | Jangan berikan. Login sendiri di terminal dengan `glab auth login` |
| Claude menolak merge/hapus | Sesuai aturan risiko (bab 7.4). Konfirmasi eksplisit untuk merge; hapus branch lingkungan dilakukan manual oleh Maintainer |
