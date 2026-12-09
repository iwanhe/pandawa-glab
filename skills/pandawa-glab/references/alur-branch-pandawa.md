# Alur branch dan persiapan GitLab PANDAWA

Sumber kebijakan: skill `deployment-pandawa` (Oracle APEX Deployment Process — Tim PANDAWA). Jika skill itu terpasang dan isinya berbeda, ikuti skill itu.

## Persiapan (sekali per laptop)

```bash
# 1. Pasang glab
winget install glab            # Windows
brew install glab              # macOS

# 2. Login ke GitLab KCSI (ganti host). Token dibuat di GitLab:
#    Avatar → Edit profile → Access tokens, scope: api, write_repository
glab auth login --hostname <host-gitlab-kcsi>

# 3. Cek
glab auth status --hostname <host-gitlab-kcsi>
```

Untuk gitlab.com cukup `glab auth login`. Jika instance hanya mengizinkan OAuth, ikuti skill `glab-auth` (butuh client ID dari admin).

## Branch lingkungan (permanen)

| Branch | Lingkungan | Siapa yang merge | Deploy |
|---|---|---|---|
| `dev` | DEV | Developer, setelah review | Developer men-deploy patch sendiri ke DEV saat pengembangan |
| `uat` | UAT | Team Leader | Job pipeline manual `deploy_uat` |
| `main` | PROD | Release Manager | Job pipeline manual `deploy_prod` |

Ketiganya harus **protected**: tidak boleh push langsung, hanya merge lewat MR.

## Branch kerja

| Jenis | Pola | Dibuat dari | MR ke (berurutan) |
|---|---|---|---|
| Fitur | `feat/{TASK_ID}/{deskripsi}` | `dev` | `dev` → `uat` → `main` |
| Hotfix | `hotfix/{TASK_ID}/{deskripsi}` | `main` | `main` → `uat` → `dev` |
| Rilis | `release/{versi}` | `main` | `main` |

Aturan:

- **Satu branch fitur, tiga MR.** MR ke `uat` dan `main` dibuat dari branch fitur yang sama, bukan dari `dev`/`uat`. Karena itu jangan hapus branch sumber saat merge ke `dev` (`--remove-source-branch=false`).
- **Jangan merge branch lingkungan ke branch lingkungan lain** (`dev` → `uat`, `uat` → `main`). Setiap task harus bisa dipromosikan sendiri-sendiri.
- **Tidak boleh lompat lingkungan.** Setiap perubahan lewat DEV → UAT → PROD. Hotfix yang langsung ke PROD wajib di-sync balik ke `uat` dan `dev`.
- **Squash merge** ke branch lingkungan. **Rebase** untuk memperbarui branch fitur dari `main`:
  ```bash
  git fetch origin
  git rebase origin/main
  git push --force-with-lease origin feat/TASK-009/vendor-form   # 🔴 hanya branch sendiri
  ```
- Judul MR dan pesan commit diawali ID task: `TASK-123: tambah validasi vendor`.

## Isi MR PANDAWA

Setiap MR menyertakan (lihat `assets/merge_request_template.md`):

- Objek database yang berubah (prefix `XTD_` untuk EBS, `APX_` untuk APEX)
- Aplikasi dan halaman APEX yang berubah
- Folder patch: `patches/{YYYY-MM-DD}_{seq}_{TASK_ID}/` berisi `install.sql`, `rollback.sql` (jika perlu), `deployment_log_DEV.log`
- Cara uji dan hasil uji di DEV
- Kategori perubahan (Emergency/Standard/Normal/Major) sesuai Change Management Policy

## Pengaturan proyek yang dilakukan Maintainer (di UI GitLab)

| Menu | Pengaturan |
|---|---|
| Settings → Repository → Protected branches | `dev`, `uat`, `main`: Allowed to push = No one; Allowed to merge = sesuai peran |
| Settings → Merge requests | Squash commits = Encourage/Require; Pipelines must succeed = aktif |
| Settings → CI/CD → Variables | `DB_USER`, `DB_PASSWORD`, `DB_CONNECT` dengan environment scope `uat` dan `production`, Masked + Protected |
| Operate → Environments → Protected environments | `uat` dan `production`: siapa yang boleh menjalankan deploy |
| Settings → CI/CD → Runners | Runner internal KCSI (tag `pandawa-oracle`) yang bisa menjangkau database |
