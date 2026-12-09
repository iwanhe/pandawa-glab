# 2. Konsep dasar

Bab ini menjelaskan sembilan konsep yang dipakai setiap hari. Bacalah berurutan; setiap konsep memakai konsep sebelumnya.

## 2.1 Repository dan project

**Repository (repo)** adalah folder proyek yang dicatat Git, lengkap dengan seluruh riwayatnya. Di GitLab, satu repo disebut **project**.

**Group** adalah wadah beberapa project. Contoh susunan:

```
pandawa/                 ← group
├── sipp/                ← project (repo aplikasi SIPP)
├── marvel/              ← project
└── shared-ebs/          ← project (package EBS bersama)
```

Alamat project di GitLab mengikuti susunan ini, misalnya `https://<host-gitlab-kcsi>/pandawa/sipp`. Di perintah `glab`, project disebut dengan `-R pandawa/sipp`.

## 2.2 Clone, pull, push

| Istilah | Arti | Arah |
|---|---|---|
| **Clone** | Mengunduh salinan lengkap repo ke laptop, sekali di awal | GitLab → laptop |
| **Pull** | Mengambil perubahan terbaru dari GitLab | GitLab → laptop |
| **Push** | Mengirim commit Anda ke GitLab | laptop → GitLab |

## 2.3 Commit

**Commit** adalah satu "simpanan" perubahan. Prosesnya dua langkah:

1. **Stage** (`git add`): pilih file mana yang akan disimpan.
2. **Commit** (`git commit -m "pesan"`): simpan pilihan itu dengan pesan penjelas.

Pesan commit PANDAWA diawali ID task:

```
TASK-123: tambah kolom NPWP di XTD_VENDOR_V
```

Commit yang baik itu kecil dan satu tujuan. "Ubah banyak hal" adalah pesan yang buruk.

## 2.4 Branch

**Branch** adalah jalur kerja terpisah. Perubahan di satu branch tidak mengganggu branch lain sampai digabung.

```mermaid
gitGraph
    commit id: "awal"
    branch dev
    commit id: "fitur lama"
    branch feat/TASK-123/npwp
    commit id: "tambah kolom"
    commit id: "ubah halaman 12"
    checkout dev
    merge feat/TASK-123/npwp id: "squash TASK-123"
```

Di PANDAWA ada dua jenis branch:

| Jenis | Nama | Umur | Fungsi |
|---|---|---|---|
| Branch lingkungan | `dev`, `uat`, `main` | Permanen | Mewakili isi server DEV, UAT, PROD |
| Branch kerja | `feat/TASK-123/npwp-vendor`, `hotfix/TASK-130/fix-approval` | Sementara | Tempat Anda mengerjakan satu task |

Anda **tidak pernah** mengubah `dev`, `uat`, atau `main` secara langsung. Semua perubahan masuk lewat merge request.

## 2.5 Merge request (MR)

**Merge request** adalah permintaan resmi: *"Tolong gabungkan perubahan dari branch saya ke branch tujuan."*

Di halaman MR ada:

- **Overview**: deskripsi, status pipeline, siapa reviewer, tombol approve/merge.
- **Commits**: daftar commit di branch Anda.
- **Changes**: perbedaan baris per baris (*diff*), tempat reviewer memberi komentar.
- **Pipelines**: hasil pemeriksaan otomatis.

MR punya nomor dengan tanda seru, misalnya **!42**. Issue memakai tanda pagar, misalnya **#17**.

## 2.6 Review, approve, merge, squash

| Langkah | Siapa | Arti |
|---|---|---|
| Review | Rekan / Team Leader | Membaca perubahan dan memberi komentar |
| Resolve thread | Penulis MR | Menandai komentar sudah ditangani |
| Approve | Reviewer berwenang | "Saya setuju perubahan ini masuk" |
| Merge | Sesuai peran (lihat bab 4) | Menggabungkan perubahan ke branch tujuan |
| Squash | Otomatis saat merge | Semua commit di MR dipadatkan jadi satu commit rapi |

## 2.7 Issue, label, milestone

- **Issue**: catatan pekerjaan (bug, permintaan, tugas). MR bisa menutup issue otomatis jika deskripsinya memuat `Closes #17`.
- **Label**: penanda kategori, misalnya `bug`, `SIPP`, `prioritas::tinggi`.
- **Milestone**: target waktu, misalnya `Sprint 2026-12` atau `Rilis 2.3`.

## 2.8 Pipeline, stage, job, runner

**Pipeline** adalah rangkaian pekerjaan otomatis yang dijalankan GitLab setiap ada push atau MR.

```mermaid
flowchart LR
    subgraph validate["Stage: validate"]
      J1["check_branch_flow"]
      J2["validate_patches"]
    end
    subgraph deploy["Stage: deploy"]
      J3["deploy_uat ▶ manual"]
    end
    validate --> deploy
```

- **Stage**: tahap. Stage berikutnya jalan setelah stage sebelumnya sukses.
- **Job**: satu pekerjaan di dalam stage, misalnya memeriksa folder patch.
- **Runner**: komputer yang benar-benar menjalankan job. Untuk deploy ke database KCSI, runner-nya berada di jaringan internal.
- **`.gitlab-ci.yml`**: file "resep" pipeline di root repo.

Detail lengkap ada di [bab 6](06-ci-cd-pemula.md).

## 2.9 Protected branch dan environment

- **Protected branch**: branch yang dikunci. `dev`, `uat`, `main` di PANDAWA diproteksi: tidak bisa di-push langsung, hanya menerima merge dari MR.
- **Environment**: tujuan deploy yang tercatat di GitLab (`uat`, `production`). GitLab mencatat versi mana yang terakhir dideploy ke tiap environment dan siapa yang menjalankannya.

---

Lanjut ke praktik: [3. Persiapan laptop dan akun](03-persiapan.md).
