# Resep CI/CD untuk proyek Oracle APEX / EBS

Pelengkap skill `gitlab-ci-skill` (yang contohnya hanya Node dan Python). Baca bersama [../assets/gitlab-ci-pandawa.yml](../assets/gitlab-ci-pandawa.yml).

## Prinsip

1. **Database tidak boleh dijangkau runner publik.** Job yang menyentuh database berjalan di runner internal KCSI (contoh tag: `pandawa-oracle`) di jaringan yang sama dengan DB UAT/PROD.
2. **Deploy ke UAT/PROD selalu manual** (`when: manual`), satu job per lingkungan, dikunci `resource_group` supaya tidak ada dua deploy bersamaan ke database yang sama.
3. **Kredensial hanya di CI/CD variable** ber-*environment scope* (`uat`, `production`), Masked + Protected. Nama variable sama di semua lingkungan (`DB_USER`, `DB_PASSWORD`, `DB_CONNECT`); GitLab memilih nilai sesuai environment job.
4. **Password tidak pernah di argumen perintah.** SQLcl dijalankan dengan `sql -S /nolog` dan `connect` dikirim lewat heredoc, supaya password tidak terlihat di daftar proses.
5. **Gagal = berhenti.** `whenever sqlerror exit failure rollback` di SQLcl dan `set -eo pipefail` di shell. Tanpa `pipefail`, pipa `| tee` menyembunyikan error SQL dan job tampak sukses (sudah dibuktikan oleh tes di `tests/test_ci_template.py`).
6. **DEV tidak di-deploy oleh pipeline.** Sesuai alur PANDAWA, developer men-deploy dan memverifikasi patch di DEV sendiri (ADT `adt patch ... -deploy`) sebelum membuat MR.

## Isi template

| Job | Kapan jalan | Fungsi |
|---|---|---|
| `check_branch_flow` | Setiap MR | Menolak MR dari `dev`/`uat`/`main`, nama branch di luar `feat/`, `hotfix/`, `release/`, dan judul MR tanpa ID task |
| `validate_patches` | Setiap MR dan push | Folder patch yang berubah harus bernama `{YYYY-MM-DD}_{seq}_{TASK_ID}`, punya `install.sql`, dan tidak berisi kredensial tertulis |
| `deploy_uat` | Push ke `uat`, manual | Menjalankan `install.sql` tiap folder patch yang berubah ke DB UAT, berurutan tanggal lalu `seq` numerik |
| `deploy_prod` | Push ke `main`, manual | Sama, ke DB PROD |

Log tiap patch disimpan sebagai artifact `deploy-logs/` selama 90 hari. Salin ke folder patch dan commit jika kebijakan tim mewajibkan `deployment_log_UAT.log` di repo.

## Batasan yang harus dipahami

- Deploy hanya memproses folder patch yang **berubah di push itu**. Jika pipeline A tidak di-deploy lalu pipeline B di-deploy, patch dari A terlewat. Jalankan deploy setiap pipeline secara berurutan, atau saat menjalankan job manual isi variable `DEPLOY_PATCHES` dengan nama folder (dipisah spasi) untuk men-deploy folder tertentu.
- Untuk pelacakan yang lebih kuat, pertimbangkan tabel riwayat deploy di database (patch apa sudah terpasang kapan), lalu ubah job agar men-deploy semua folder yang belum tercatat. Template ini belum melakukannya.
- Pemeriksaan kredensial di `validate_patches` adalah heuristik (mencari pola `password=...` dan `connect user/pass@`), bukan pemindai rahasia lengkap. Aktifkan juga Secret Detection GitLab jika lisensinya tersedia.
- Template mengasumsikan runner Linux dengan shell bash. Untuk runner Windows (PowerShell) script harus ditulis ulang.

## Variasi

### Memakai ADT di runner, bukan SQLcl langsung

Jika ADT terpasang dan terkonfigurasi di runner (lihat skill `adt-setup`), ganti blok `sql ... <<EOF` dengan:

```bash
adt patch -target UAT -patch "$TASK_ID" -deploy
```

`TASK_ID` bisa diambil dari nama folder patch (`${name##*_}`). Koneksi ADT di runner harus dibuat dari CI/CD variable, bukan file yang di-commit.

### Memakai image Docker SQLcl

Untuk runner dengan executor Docker, tambahkan pada `.deploy_db`:

```yaml
  image:
    name: container-registry.oracle.com/database/sqlcl:latest
    entrypoint: [""]
```

Pastikan image itu bisa ditarik dari jaringan runner dan memiliki `bash` serta `git`; jika tidak, buat image internal sendiri.

### Export APEX untuk review

Export aplikasi tetap dilakukan developer (`adt export_apex -app <ID> -split -readable ...`) dan di-commit, supaya reviewer melihat perubahan halaman di diff MR. Pipeline tidak perlu meng-export ulang.

## Cara memverifikasi perubahan pada template

```bash
glci lint -f .gitlab-ci.yml                                   # offline
glci show -f .gitlab-ci.yml --context branch=uat              # job apa yang muncul di branch uat
glci show -f .gitlab-ci.yml --context merge_request --mr-source feat/TASK-1/x --mr-target dev
glab ci lint .gitlab-ci.yml                                   # ke server GitLab (butuh login)
python3 tests/test_ci_template.py                             # di repo pandawa-glab: uji perilaku script
```
