# 1. Apa itu Git dan GitLab

## Masalah yang diselesaikan

Bayangkan sepuluh developer mengubah package PL/SQL dan halaman APEX yang sama. Tanpa alat bantu, yang terjadi biasanya:

- File `XTD_VENDOR_PKG_final_v3_revisi_budi.sql` beredar di WhatsApp.
- Tidak ada yang tahu versi mana yang sedang jalan di UAT.
- Perubahan seseorang tertimpa perubahan orang lain.
- Saat PROD bermasalah, sulit mencari "apa yang berubah kemarin dan siapa yang mengubah".

Git dan GitLab menyelesaikan masalah ini.

## Git: buku catatan perubahan

**Git** adalah program di laptop Anda yang mencatat setiap perubahan file di sebuah folder proyek. Setiap catatan (disebut *commit*) berisi:

- file apa saja yang berubah dan baris mana,
- siapa yang mengubah dan kapan,
- pesan penjelasan, misalnya `TASK-123: tambah validasi NPWP vendor`.

Anda bisa melihat riwayat, membandingkan versi, dan kembali ke versi sebelumnya kapan saja. Git bekerja di laptop, bahkan tanpa internet.

## GitLab: rumah bersama untuk repo tim

**GitLab** adalah aplikasi web (server) tempat tim menyimpan salinan pusat dari repo Git. Di atas penyimpanan itu, GitLab menambahkan alat kerja tim:

| Fitur GitLab | Gunanya untuk PANDAWA |
|---|---|
| Repository | Salinan pusat kode: package, view, export APEX, folder patch |
| Merge request | Tempat mengusulkan perubahan, review, diskusi, dan persetujuan |
| Issue | Daftar tugas, bug, dan permintaan perubahan |
| CI/CD pipeline | Pemeriksaan otomatis dan deploy patch ke UAT/PROD |
| Protected branch | Mengunci branch `uat` dan `main` supaya tidak bisa diubah sembarangan |
| Riwayat dan audit | Siapa mengubah apa, siapa yang menyetujui, kapan dideploy |

GitLab bisa dipakai lewat browser, atau lewat terminal dengan aplikasi resmi bernama **glab**.

## Git, GitLab, GitHub — apa bedanya?

| | Git | GitLab | GitHub |
|---|---|---|---|
| Apa | Program pencatat perubahan | Layanan web untuk repo Git + alat tim | Layanan web lain, mirip GitLab |
| Di mana | Laptop | Server (gitlab.com atau server sendiri) | github.com |
| Istilah usulan perubahan | — | **Merge request** | Pull request |
| Istilah otomatisasi | — | **CI/CD pipeline** (`.gitlab-ci.yml`) | Actions |
| Aplikasi terminal | `git` | `glab` | `gh` |

Jika Anda pernah memakai GitHub, sebagian besar konsepnya sama; hanya namanya yang berbeda.

## Gambaran besar

```mermaid
flowchart LR
    A["Laptop developer<br/>(Git + glab)"] -- "push: kirim perubahan" --> B["GitLab KCSI<br/>(repo pusat)"]
    B -- "pull/clone: ambil perubahan" --> A
    B -- "merge request" --> C["Review rekan<br/>& approval"]
    B -- "pipeline" --> D["Runner"]
    D -- "deploy patch" --> E[("DB UAT / PROD")]
```

1. Anda bekerja di laptop dan mencatat perubahan dengan Git.
2. Anda mengirim (*push*) perubahan ke GitLab.
3. Anda membuat *merge request* supaya rekan me-review.
4. GitLab menjalankan *pipeline* untuk memeriksa, dan saat disetujui, men-deploy ke UAT/PROD.

Bab berikutnya menjelaskan setiap istilah di atas: [2. Konsep dasar](02-konsep-dasar.md).
