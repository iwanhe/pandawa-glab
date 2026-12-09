# 6. CI/CD untuk pemula

## 6.1 Apa itu CI/CD

- **CI (Continuous Integration)**: setiap perubahan diperiksa otomatis begitu di-push — nama branch benar, folder patch lengkap, tidak ada password tertulis.
- **CD (Continuous Delivery/Deployment)**: perubahan yang sudah disetujui dikirim ke server dengan cara yang sama setiap kali, tercatat, dan bisa diaudit.

Di PANDAWA, CD ke UAT dan PROD **selalu dijalankan manual** oleh orang yang berwenang. Pipeline menyiapkan dan mencatat; manusia yang memutuskan kapan.

## 6.2 Bagaimana pipeline berjalan

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant TL as Team Leader
    participant GL as GitLab
    participant R as Runner KCSI
    participant DB as DB UAT
    Dev->>GL: git push / buat MR
    GL->>GL: baca .gitlab-ci.yml, buat pipeline
    GL->>R: jalankan job validate
    R-->>GL: hasil + log
    Note over GL: setelah merge ke uat
    TL->>GL: klik ▶ deploy_uat
    GL->>R: jalankan job deploy_uat
    R->>DB: sql @install.sql
    R-->>GL: log deploy (artifact)
```

## 6.3 Membaca pipeline

### Di website

Build → **Pipelines**. Setiap baris adalah satu pipeline; klik untuk melihat stage dan job.

| Ikon | Arti |
|---|---|
| ✅ hijau | Job sukses |
| ❌ merah | Job gagal |
| 🔵 biru berputar | Sedang berjalan |
| ⏸ / ▶ abu-abu | Job manual, menunggu ditekan |
| ⊘ | Dilewati (tidak relevan untuk branch ini) |
| ⚠ oranye | Gagal tapi diizinkan gagal (`allow_failure`) |

### Di terminal 🟢

```bash
glab ci status                     # pipeline terakhir branch saat ini
glab ci status --live              # pantau sampai selesai
glab ci view                       # tampilan interaktif stage dan job
glab ci trace validate_patches     # log job tertentu
glab ci list                       # daftar pipeline terbaru
```

## 6.4 Saat pipeline gagal

1. **Buka log job yang merah** (`glab ci trace <nama-job>` atau klik job di website). Baca dari bawah ke atas; pesan error biasanya di baris-baris terakhir.
2. **Kenali jenis kegagalannya:**

| Pesan | Penyebab | Tindakan |
|---|---|---|
| `ERROR: judul MR harus diawali ID task` | Judul MR tidak diawali `TASK-123:` | Ubah judul MR (Edit di website atau `glab mr update <id> --title "..."`) |
| `ERROR: MR dari branch lingkungan` | MR dibuat dari `dev`/`uat` | Tutup MR, buat ulang dari branch fitur |
| `ERROR: nama branch ... harus feat/...` | Nama branch tidak sesuai | Buat branch baru dengan nama benar, push, buat MR baru |
| `install.sql tidak ada` / `nama folder harus` | Folder patch tidak lengkap | Perbaiki folder patch, commit, push |
| `kemungkinan kredensial tertulis` | Ada password di file patch | Hapus password; koneksi diambil dari CI/CD variable |
| `ORA-xxxxx` di job deploy | Error SQL di database | Perbaiki patch; diskusikan dengan Team Leader sebelum menjalankan ulang |
| `This job is stuck` / tidak ada runner | Runner mati atau tag tidak cocok | Hubungi Maintainer/admin runner |
| `yaml invalid` | Kesalahan penulisan `.gitlab-ci.yml` | Jalankan `glab ci lint` dan perbaiki |

3. **Perbaiki dengan commit baru**, push, pipeline otomatis berjalan ulang.
4. **Retry** (`glab ci retry <job>` atau tombol ↻) hanya untuk gangguan sesaat seperti jaringan putus, dan **hanya untuk job non-deploy**. Job deploy yang gagal di tengah jalan bisa meninggalkan database setengah berubah — laporkan ke Team Leader, jangan di-retry sendiri.

## 6.5 Anatomi `.gitlab-ci.yml`

Pipeline contoh PANDAWA ada di `skills/pandawa-glab/assets/gitlab-ci-pandawa.yml`. Potongan pentingnya:

```yaml
stages:            # urutan tahap
  - validate
  - deploy

default:
  tags:
    - pandawa-oracle     # hanya runner bertag ini yang boleh menjalankan job

validate_patches:        # nama job
  stage: validate        # masuk tahap mana
  script:                # perintah yang dijalankan runner
    - ...

deploy_uat:
  rules:
    - if: $CI_COMMIT_BRANCH == "uat"   # hanya muncul di branch uat
      when: manual                     # harus ditekan manual
  environment:
    name: uat                          # tercatat sebagai deploy ke environment uat
  resource_group: uat                  # tidak boleh dua deploy uat bersamaan
```

| Kata kunci | Arti |
|---|---|
| `stages` | Daftar tahap, dijalankan berurutan |
| `script` | Perintah shell yang dijalankan |
| `rules` | Kapan job muncul (branch apa, MR atau bukan, manual atau otomatis) |
| `tags` | Memilih runner |
| `variables` | Nilai yang bisa dipakai di script |
| `environment` | Mencatat deploy ke lingkungan tertentu |
| `artifacts` | File hasil job yang disimpan (misalnya log deploy) |
| `extends` | Mewarisi isi job lain (menghindari pengulangan) |

Saat mengubah `.gitlab-ci.yml`, selalu cek dulu:

```bash
glab ci lint                 # validasi ke server GitLab
glci lint -f .gitlab-ci.yml  # validasi offline (jika glci terpasang)
```

## 6.6 Secret: CI/CD variable

Password database **tidak pernah** ditulis di `.gitlab-ci.yml` atau di file patch. Tempatnya di **Settings → CI/CD → Variables** (diatur Maintainer):

| Variable | Environment scope | Masked | Protected |
|---|---|---|---|
| `DB_USER` | `uat` | — | ✔ |
| `DB_PASSWORD` | `uat` | ✔ | ✔ |
| `DB_CONNECT` | `uat` | — | ✔ |
| `DB_USER`, `DB_PASSWORD`, `DB_CONNECT` | `production` | (sama) | ✔ |

- **Masked**: nilai disensor `[MASKED]` jika tercetak di log.
- **Protected**: hanya tersedia untuk pipeline di branch terlindungi (`uat`, `main`), sehingga branch fitur tidak bisa membaca password PROD.
- **Environment scope**: nama sama, nilai berbeda per lingkungan. Job `deploy_uat` otomatis mendapat nilai `uat`.

## 6.7 Batasan pipeline contoh yang perlu diketahui

- Job deploy hanya memproses folder patch yang **berubah di push tersebut**. Jalankan deploy untuk setiap pipeline secara berurutan. Untuk men-deploy folder tertentu, saat menekan ▶ isi variable `DEPLOY_PATCHES` dengan nama folder.
- DEV tidak di-deploy oleh pipeline; developer melakukannya sendiri dengan ADT saat pengembangan.
- Detail teknis dan variasinya: `skills/pandawa-glab/references/resep-ci-oracle.md`.
