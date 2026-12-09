# Matriks risiko perintah GitLab

Aturan umum: **membaca bebas, mengubah dengan izin, berdampak dengan izin per aksi, merusak tidak dilakukan agent.** Persetujuan tidak menular dari satu aksi ke aksi lain.

## 🟢 Baca — jalankan langsung

| Perintah | Keterangan |
|---|---|
| `glab auth status`, `glab --version`, `git remote -v`, `git status`, `git log` | Cek lingkungan |
| `glab mr list`, `glab mr view <id>`, `glab mr diff <id>` | Lihat MR |
| `glab issue list`, `glab issue view <id>` | Lihat issue |
| `glab ci status`, `glab ci list`, `glab ci view`, `glab ci trace <job>` | Lihat pipeline dan log |
| `glab ci lint` | Validasi YAML ke server (tidak membuat pipeline) |
| `glab api <path>` tanpa `--method` atau dengan `--method GET` | Baca API |
| `glab variable list` | Daftar nama variable — **jangan** tampilkan nilainya |
| `glab repo view`, `glab release list` | Info proyek |

## 🟡 Ubah ringan — tampilkan draf, jalankan setelah disetujui

| Perintah | Catatan |
|---|---|
| `git commit`, `git push` ke branch `feat/*` / `hotfix/*` | Bukan ke `dev`/`uat`/`main` |
| `glab mr create` | `--fill` ikut push; pakai `--push=false` jika belum disetujui push |
| `glab mr update` (judul, deskripsi, label, reviewer) | — |
| `glab mr note`, komentar inline, balasan diskusi | Tulis isi ke file dulu bila ada karakter shell |
| `glab mr checkout <id>` | Mengubah branch lokal; pastikan tidak ada perubahan lokal yang belum di-commit |
| `glab issue create/update/note/close` | — |
| `glab ci retry` untuk job build/test/lint/validate | Bukan job deploy |
| `glab label create`, `glab milestone create` | — |

## 🔴 Berdampak — konfirmasi eksplisit per aksi, jelaskan akibatnya

| Perintah | Kenapa berisiko |
|---|---|
| `glab mr approve` | Menyatakan persetujuan atas nama user; di PANDAWA approve dilakukan manusia (Team Leader) |
| `glab mr merge` | Mengubah branch lingkungan. **Default glab terbaru: auto-merge menyala** — MR ter-merge otomatis saat pipeline hijau |
| `glab mr update --ready` | Menandai siap merge; bisa memicu auto-merge |
| `glab ci run`, `glab ci run-trig`, menjalankan job manual (`play`) | Bisa memicu deploy ke database |
| `glab ci retry` untuk job `deploy*`, `patch*`, `import*`, atau job dengan `environment:` | Menjalankan ulang script ke DB UAT/PROD |
| `glab release create` | Membuat tag dan rilis resmi |
| `glab variable set/update/delete` | Mengubah kredensial/konfigurasi pipeline |
| `glab schedule create/run` | Membuat pipeline terjadwal |
| `git push --force-with-lease` ke branch fitur milik user sendiri (setelah rebase) | Menimpa riwayat branch; pastikan tidak ada orang lain yang memakai branch itu |

## ⛔ Tidak dilakukan agent

- `glab repo delete`, `glab repo archive`, transfer project
- Menghapus branch `dev`/`uat`/`main`, tag rilis, image registry, package
- Mengubah protected branch / protected environment / pengaturan approval
- `git push --force` (apa pun bentuknya) ke `dev`, `uat`, `main`
- Membuat atau mencabut token akses (`glab token create/revoke`) atas nama orang lain
- Menampilkan nilai CI/CD variable, isi `~/.config/glab-cli/`, atau token apa pun

Jika user meminta salah satu dari ini, jelaskan cara melakukannya secara manual di UI GitLab dan siapa yang berwenang (Maintainer/Owner).

## Kalimat konfirmasi yang dianjurkan

> Saya akan menjalankan:
> ```
> glab mr merge 42 --squash
> ```
> Akibatnya: MR !42 digabung ke `uat` sebagai satu commit. Di glab versi ini auto-merge menyala, jadi jika pipeline masih berjalan, merge terjadi otomatis saat pipeline hijau. Lanjutkan?
