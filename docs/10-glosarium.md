# 10. Glosarium

| Istilah | Arti |
|---|---|
| **Approve** | Persetujuan reviewer atas MR |
| **Artifact** | File hasil job pipeline yang disimpan GitLab (misalnya log deploy) |
| **Branch** | Jalur kerja terpisah dalam repo |
| **Branch lingkungan** | `dev`, `uat`, `main` — mewakili server DEV, UAT, PROD |
| **CI/CD** | Pemeriksaan dan pengiriman perubahan secara otomatis |
| **CI/CD variable** | Nilai (termasuk secret) yang disimpan di pengaturan GitLab dan dipakai pipeline |
| **Clone** | Mengunduh salinan repo ke laptop |
| **Commit** | Satu simpanan perubahan beserta pesannya |
| **Conflict** | Baris yang sama diubah di dua branch; harus dipilih manual |
| **Diff** | Tampilan perbedaan baris sebelum dan sesudah |
| **Draft MR** | MR yang belum siap di-review |
| **Environment** | Tujuan deploy yang dicatat GitLab (`uat`, `production`) |
| **Fetch** | Mengambil info terbaru dari GitLab tanpa mengubah file kerja |
| **Force-push** | Menimpa riwayat branch di GitLab. Hanya untuk branch milik sendiri, dengan `--force-with-lease` |
| **glab** | Aplikasi terminal resmi GitLab |
| **glci** | Alat dari GitLab untuk memeriksa dan menjalankan `.gitlab-ci.yml` secara lokal |
| **Group** | Wadah beberapa project di GitLab |
| **HEAD** | Posisi commit yang sedang aktif di laptop |
| **Hotfix** | Perbaikan darurat yang langsung ke PROD, lalu di-sync balik |
| **Issue** | Catatan tugas, bug, atau permintaan |
| **Job** | Satu pekerjaan di pipeline |
| **Label** | Penanda kategori issue/MR |
| **Maintainer** | Peran GitLab yang mengatur proyek |
| **Masked** | Nilai variable disensor di log |
| **Merge** | Menggabungkan perubahan ke branch tujuan |
| **Merge request (MR)** | Usulan resmi untuk menggabungkan perubahan; padanan *pull request* di GitHub |
| **Milestone** | Target waktu/rilis |
| **Origin** | Nama default untuk repo GitLab di pengaturan Git lokal |
| **Pipeline** | Rangkaian job otomatis |
| **Project** | Satu repo di GitLab |
| **Protected branch** | Branch yang dikunci dari push langsung |
| **Protected variable** | Variable yang hanya tersedia di pipeline branch terlindungi |
| **Pull** | Mengambil dan menerapkan perubahan terbaru dari GitLab |
| **Push** | Mengirim commit ke GitLab |
| **Rebase** | Memindahkan commit Anda ke atas versi terbaru branch lain |
| **Remote** | Alamat repo di server (GitLab) |
| **Repository (repo)** | Folder proyek beserta seluruh riwayat perubahannya |
| **Resolve thread** | Menandai komentar review sudah ditangani |
| **Resource group** | Kunci agar dua job deploy ke tujuan yang sama tidak berjalan bersamaan |
| **Retry** | Menjalankan ulang job |
| **Review** | Pemeriksaan MR oleh rekan |
| **Rules** | Aturan kapan job muncul di pipeline |
| **Runner** | Komputer yang menjalankan job |
| **Scope (token)** | Batas hak akses token |
| **Squash** | Memadatkan semua commit MR menjadi satu saat merge |
| **Stage** | Tahap pipeline |
| **Stage (git add)** | Memilih file yang akan masuk commit berikutnya |
| **Tag** | Penanda versi pada commit (misalnya `v2.3.0`), atau penanda runner di `.gitlab-ci.yml` |
| **Token (PAT)** | Kata sandi khusus untuk alat seperti glab |
| **Upstream** | Sumber asli sebuah salinan (misalnya repo skill asal) |
| **`.gitlab-ci.yml`** | File resep pipeline |
| **`!42` / `#17`** | Nomor MR / nomor issue |
