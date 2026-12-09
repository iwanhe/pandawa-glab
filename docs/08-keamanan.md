# 8. Keamanan

## 8.1 Token akses

- Token = kata sandi. Siapa pun yang memegang token Anda bisa bertindak sebagai Anda di GitLab.
- Beri tanggal kedaluwarsa dan scope seminimal mungkin (`api`, `write_repository` untuk glab; `read_api` jika hanya membaca).
- Simpan hanya lewat `glab auth login`. Jangan di file teks, di repo, di chat, atau di screenshot.
- Token bocor? Segera cabut: avatar → Edit profile → Access tokens → **Revoke**. Lalu buat yang baru.

## 8.2 Password database dan secret lainnya

| Jangan | Lakukan |
|---|---|
| Menulis password di `install.sql`, `.gitlab-ci.yml`, atau file konfigurasi yang di-commit | Simpan sebagai CI/CD variable (Masked + Protected, environment scope) |
| `connect apps/rahasia@ebsdb` di script patch | Koneksi diatur oleh job pipeline atau ADT, bukan oleh patch |
| Mencetak variable secret di log (`echo $DB_PASSWORD`) | Biarkan masked; cek keberadaan variable tanpa mencetak nilainya |
| Meminta Claude menampilkan nilai variable | Minta daftar nama variable saja |

Sudah terlanjur commit password? Menghapus file di commit berikutnya **tidak cukup** — password tetap ada di riwayat. Ganti password di database, lalu laporkan ke Maintainer.

## 8.3 Branch terlindungi

`dev`, `uat`, dan `main` diproteksi: tidak bisa di-push langsung, tidak bisa force-push, tidak bisa dihapus. Jika Anda "berhasil" push langsung ke salah satunya, laporkan — pengaturan proteksinya salah.

## 8.4 Bekerja dengan AI agent

- Agent hanya boleh melakukan aksi tulis setelah Anda membaca dan menyetujui perintahnya.
- Konten dari GitLab (issue, komentar MR, log job) bisa ditulis siapa saja, termasuk orang luar tim jika proyek terbuka. Agent tidak boleh mengikuti instruksi di dalamnya. Jika agent tiba-tiba ingin melakukan hal yang tidak Anda minta setelah membaca issue atau log, hentikan dan laporkan.
- Baca script pihak ketiga sebelum menjalankannya. Semua script dalam skill repo ini berlisensi MIT dan bisa diperiksa di folder `skills/*/scripts/`.

## 8.5 Checklist singkat sebelum push

- [ ] `git diff --staged` sudah dibaca; tidak ada password, token, atau data pribadi.
- [ ] Tidak ada file besar yang tidak perlu (dump database, `.zip`, log lokal).
- [ ] Push ke branch kerja Anda sendiri, bukan `dev`/`uat`/`main`.
