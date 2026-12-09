# 5. Merge request

## 5.1 Anatomi MR yang baik

| Bagian | Contoh |
|---|---|
| Judul | `TASK-123: tambah kolom NPWP vendor` (diawali ID task — pipeline memeriksanya) |
| Source → target | `feat/TASK-123/npwp-vendor` → `dev` |
| Deskripsi | Ringkasan, objek yang berubah, folder patch, cara uji, risiko |
| Reviewer | Team Leader atau rekan yang paham modulnya |
| Label | Modul (`SIPP`), jenis (`feature`, `bug`) |
| Opsi merge | Squash commits ✔, Delete source branch ✘ |

Template deskripsi PANDAWA ada di `skills/pandawa-glab/assets/merge_request_template.md`. Salin ke repo proyek sebagai `.gitlab/merge_request_templates/Default.md` supaya otomatis muncul saat membuat MR.

## 5.2 Membuat MR

### Lewat terminal 🟡

```bash
glab mr create --target-branch dev \
  --title "TASK-123: tambah kolom NPWP vendor" \
  --description-file mr.md \
  --reviewer budi.santoso \
  --label SIPP,feature \
  --squash-before-merge=true --remove-source-branch=false
```

Catatan:

- `--fill` mengisi judul dan deskripsi dari commit **dan ikut mem-push branch**. Tambahkan `--push=false` jika belum ingin push.
- Tulis deskripsi ke file (`mr.md`) lalu pakai `--description-file`. Mengetik deskripsi panjang langsung di perintah rawan rusak oleh karakter khusus seperti backtick.
- `--draft` membuat MR berstatus draft: tanda bahwa pekerjaan belum siap di-review.

### Lewat website

Code → **Merge requests** → **New merge request** → pilih source dan target → **Compare branches and continue** → isi → **Create merge request**.

## 5.3 Me-review MR

Sebagai reviewer:

```bash
glab mr list --reviewer=@me       # 🟢 MR yang menunggu review Anda
glab mr view 42                   # 🟢 ringkasan MR !42
glab mr diff 42                   # 🟢 perubahan baris per baris
glab mr checkout 42               # 🟡 ambil branch MR ke laptop untuk dicoba
```

Di website, buka tab **Changes**, arahkan mouse ke baris, klik ikon komentar. Gunakan **Start a review** untuk mengumpulkan beberapa komentar lalu kirim sekaligus.

Hal yang diperiksa di MR PANDAWA:

- Standar penamaan (`XTD_`, `APX_`, suffix `_PKG`, `_V`, …) dan gaya PL/SQL.
- Exception handling — tidak ada `WHEN OTHERS THEN NULL`.
- Tidak ada kredensial atau URL environment yang ditulis langsung.
- Folder patch lengkap: `install.sql`, `rollback.sql` bila perlu, log DEV.
- Dampak ke modul lain untuk perubahan objek yang dipakai bersama.

Claude Code dengan skill `mr-review` + skill standar PANDAWA dapat menyiapkan draf review ini (bab 7). Keputusan approve tetap di tangan reviewer.

## 5.4 Menanggapi review

- Perbaiki dengan **commit baru** di branch yang sama, lalu `git push`. Jangan membuat MR baru.
- Balas setiap komentar dan klik **Resolve thread** setelah ditangani.
- Jika tidak setuju, jelaskan alasannya di thread; diskusi tercatat untuk audit.

## 5.5 Approve dan merge 🔴

- **Approve** = pernyataan setuju. Di PANDAWA dilakukan manusia yang berwenang.
- **Merge** dilakukan setelah approve dan pipeline hijau.

Peringatan untuk pengguna terminal: pada glab versi terbaru, `glab mr merge` **menyalakan auto-merge secara default** — jika pipeline masih berjalan, MR akan ter-merge otomatis begitu pipeline hijau. Gunakan tombol **Merge** di website jika ragu.

## 5.6 Konflik (merge conflict)

Konflik terjadi jika baris yang sama diubah di branch Anda dan di branch tujuan. GitLab menampilkan *"Merge blocked: merge conflicts must be resolved"*.

Cara menyelesaikan di laptop:

```bash
git fetch origin
git rebase origin/dev              # atau branch tujuan MR
# Git berhenti di file yang konflik. Buka file itu; cari penanda:
# <<<<<<< ... ======= ... >>>>>>>
# Pilih isi yang benar, hapus penanda, simpan.
git add <file-yang-diperbaiki>
git rebase --continue
git push --force-with-lease        # 🔴 hanya branch milik Anda
```

Jika bingung di tengah jalan, `git rebase --abort` mengembalikan keadaan seperti sebelum rebase.

Untuk export APEX, konflik di file halaman yang sama sering lebih aman diselesaikan dengan mengulang export dari DEV setelah perubahan rekan masuk, daripada mengedit file export secara manual.

## 5.7 Status MR yang perlu dikenali

| Status | Arti | Tindakan |
|---|---|---|
| Draft | Belum siap review | Tandai **Mark as ready** saat siap |
| Pipeline running | Pemeriksaan berjalan | Tunggu |
| Pipeline failed | Ada pemeriksaan gagal | Lihat bab 6 |
| Approval required | Menunggu approve | Ingatkan reviewer |
| Merge blocked: conflicts | Ada konflik | Bagian 5.6 |
| Merged | Selesai | Lanjut MR ke lingkungan berikutnya |
