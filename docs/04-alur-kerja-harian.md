# 4. Alur kerja harian PANDAWA

Bab ini menjelaskan perjalanan satu task dari awal sampai PROD, dengan perintah terminal dan padanannya di website GitLab.

## 4.1 Gambaran alur

```mermaid
flowchart TD
    A["Ambil task<br/>TASK-123"] --> B["Buat branch<br/>feat/TASK-123/... dari dev"]
    B --> C["Kerjakan di DEV DB & APEX<br/>export dengan ADT, buat patch"]
    C --> D["Commit & push branch"]
    D --> E["MR #1: branch → dev"]
    E --> F{"Review + pipeline hijau?"}
    F -- "belum" --> C
    F -- "ya" --> G["Merge (squash) ke dev"]
    G --> H["MR #2: branch yang sama → uat"]
    H --> I["Merge ke uat<br/>deploy_uat (manual)"]
    I --> J{"UAT disetujui user?"}
    J -- "belum" --> C
    J -- "ya" --> K["MR #3: branch yang sama → main"]
    K --> L["Merge ke main<br/>deploy_prod (manual, Release Manager)"]
```

Tiga hal yang paling sering salah pada pemula:

1. **Satu branch fitur, tiga MR.** MR ke `uat` dan `main` dibuat dari branch fitur yang sama, **bukan** dari `dev` atau `uat`. Pipeline akan menolak MR `dev → uat`.
2. **Jangan hapus branch fitur** setelah merge ke `dev`; masih dipakai untuk MR ke `uat` dan `main`.
3. **Tidak boleh lompat lingkungan.** Semua perubahan lewat DEV → UAT → PROD.

## 4.2 Langkah demi langkah

### Langkah 1 — Mulai dari `dev` terbaru

```bash
git switch dev
git pull
```

### Langkah 2 — Buat branch kerja 🟡 (lokal saja)

Pola nama: `feat/{TASK_ID}/{deskripsi-singkat}` — huruf kecil, kata dipisah tanda minus.

```bash
git switch -c feat/TASK-123/npwp-vendor
```

### Langkah 3 — Kerjakan perubahan

Kerjakan seperti biasa di DEV database dan APEX Builder, lalu export dan buat patch sesuai proses `deployment-pandawa` (ADT):

```bash
adt export_db -recent 1
adt export_apex -app 100 -split -readable -embedded -recent 0
adt patch -patch TASK-123 -create
adt patch -patch TASK-123 -deploy        # verifikasi di DEV
```

### Langkah 4 — Lihat apa yang berubah 🟢

```bash
git status            # file apa yang berubah
git diff              # baris apa yang berubah
```

### Langkah 5 — Commit 🟡

```bash
git add database/ apex/ patches/2026-12-09_1_TASK-123/
git commit -m "TASK-123: tambah kolom NPWP di XTD_VENDOR_V dan halaman 12"
```

Commit minimal sekali sehari walaupun belum selesai, supaya pekerjaan tidak hilang.

### Langkah 6 — Push branch ke GitLab 🟡

```bash
git push -u origin feat/TASK-123/npwp-vendor
```

`-u` hanya perlu di push pertama. Push berikutnya cukup `git push`.

### Langkah 7 — Buat MR ke `dev` 🟡

Dengan glab:

```bash
glab mr create --target-branch dev \
  --title "TASK-123: tambah kolom NPWP vendor" \
  --description-file mr.md \
  --squash-before-merge=true --remove-source-branch=false
```

Atau di website: buka proyek → banner **Create merge request** yang muncul setelah push → pilih target `dev` → isi template → **Create merge request**.

Isi deskripsi memakai template MR proyek (objek yang berubah, folder patch, cara uji). Lihat [bab 5](05-merge-request.md).

### Langkah 8 — Pantau pipeline dan review 🟢

```bash
glab ci status              # status pipeline branch ini
glab mr view                # status MR dari branch saat ini
```

Tanggapi komentar reviewer dengan commit baru di branch yang sama, lalu `git push`. MR otomatis ter-update.

### Langkah 9 — Merge ke `dev` 🔴

Setelah approve dan pipeline hijau, merge dilakukan sesuai peran (umumnya reviewer/Team Leader) lewat tombol **Merge** di website. Pastikan **Squash commits** tercentang dan **Delete source branch** tidak tercentang.

### Langkah 10 — Promosi ke `uat` dan `main`

Ulangi langkah 7 dari **branch fitur yang sama**, dengan target `uat`, lalu `main`:

```bash
git switch feat/TASK-123/npwp-vendor
glab mr create --target-branch uat --title "TASK-123: tambah kolom NPWP vendor" --description-file mr.md
```

Setelah merge ke `uat`, Team Leader menjalankan job **deploy_uat** di pipeline branch `uat` (tombol ▶). Setelah UAT disetujui, MR ke `main` dan **deploy_prod** dijalankan Release Manager.

## 4.3 Memperbarui branch fitur dari `main` (rebase)

Jika `main` sudah berubah sejak branch Anda dibuat (misalnya ada hotfix), perbarui branch Anda:

```bash
git fetch origin
git rebase origin/main
git push --force-with-lease          # 🔴 hanya untuk branch milik Anda sendiri
```

`--force-with-lease` menimpa riwayat branch di GitLab dengan aman (gagal jika ada orang lain yang push di antaranya). **Jangan pernah** force-push ke `dev`, `uat`, atau `main`.

## 4.4 Hotfix

Untuk perbaikan darurat di PROD:

1. `git switch main && git pull`
2. `git switch -c hotfix/TASK-130/fix-approval`
3. Kerjakan, commit, push, MR ke `main`.
4. Setelah deploy PROD, buat MR dari branch hotfix yang sama ke `uat` dan `dev` (**sync balik wajib**).

## 4.5 Peran di setiap langkah

| Langkah | Developer | Team Leader | Release Manager |
|---|---|---|---|
| Branch, commit, push, MR | ✔ | | |
| Review dan approve MR ke `dev`/`uat` | | ✔ | |
| Merge ke `dev` | ✔ (setelah approve) | ✔ | |
| Merge ke `uat` + deploy_uat | | ✔ | |
| Merge ke `main` + deploy_prod | | | ✔ |

Sesuaikan dengan pengaturan proyek masing-masing.
