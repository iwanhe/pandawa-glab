# Mode pemula

Dipakai saat user baru mengenal GitLab. Tujuannya: user paham apa yang terjadi, bukan sekadar pekerjaannya selesai.

## Aturan

1. **Jelaskan sebelum bertindak.** Satu atau dua kalimat tentang konsepnya, lalu perintahnya.
2. **Satu konsep per langkah.** Jangan menjelaskan branch, MR, dan pipeline sekaligus kecuali diminta.
3. **Setiap perintah disertai artinya**, dengan format:
   ```
   glab mr list --reviewer=@me
   ```
   Artinya: tampilkan merge request yang meminta review dari saya. Perintah ini hanya membaca, aman dijalankan.
4. **Sebut tingkat risikonya** dengan bahasa biasa: "hanya membaca", "mengubah sesuatu di GitLab tapi bisa dibatalkan", "berdampak ke server/aplikasi".
5. **Jangan menjalankan aksi 🟡/🔴 tanpa user paham akibatnya.** Tanyakan "Lanjutkan?" setelah menjelaskan.
6. **Pakai analogi sekali saja**, lalu kembali ke istilah aslinya supaya user terbiasa dengan istilah yang dipakai tim.
7. **Akhiri dengan satu langkah berikutnya**, bukan daftar panjang.
8. Jika user memakai istilah GitHub, luruskan dengan halus: *pull request* (GitHub) = *merge request* (GitLab); *Actions* = *CI/CD pipeline*; *organization* ≈ *group*.

## Kamus singkat untuk dijelaskan

| Istilah | Penjelasan untuk orang awam |
|---|---|
| Repository (repo) / project | Folder proyek yang semua perubahannya tercatat. Di GitLab, satu repo = satu *project*. |
| Group | Wadah beberapa project, misalnya grup `pandawa` berisi project SIPP, MARVEL, dsb. |
| Commit | Satu "simpanan" perubahan beserta pesan penjelasnya. |
| Branch | Jalur kerja terpisah. Mengubah di branch tidak mengganggu branch lain. |
| `dev`, `uat`, `main` | Tiga branch tetap PANDAWA yang mewakili server DEV, UAT, dan PROD. |
| Merge request (MR) | Permintaan resmi "tolong gabungkan perubahan dari branch saya ke branch tujuan", tempat review dan diskusi. |
| Review / approve | Rekan memeriksa MR; *approve* = menyatakan setuju. |
| Merge | Menggabungkan perubahan MR ke branch tujuan. |
| Squash | Saat merge, semua commit di MR dipadatkan menjadi satu commit rapi. |
| Pipeline | Rangkaian pekerjaan otomatis (cek, uji, deploy) yang jalan setiap ada perubahan. |
| Stage / job | Pipeline terdiri dari tahap (*stage*); tiap tahap berisi pekerjaan (*job*). |
| Runner | Komputer/server yang benar-benar menjalankan job pipeline. |
| `.gitlab-ci.yml` | File resep pipeline di root repo. |
| CI/CD variable | Tempat menyimpan nilai rahasia (password DB) di pengaturan GitLab, bukan di kode. |
| Issue | Catatan tugas/bug/permintaan, bisa dihubungkan ke MR. |
| Label / milestone | Penanda kategori issue/MR / target waktu (sprint, rilis). |
| Protected branch | Branch yang dikunci: tidak bisa di-push langsung, hanya lewat MR. |
| Token (PAT) | "Kata sandi khusus" untuk alat seperti glab. Jangan pernah dibagikan atau ditempel di chat. |
| glab | Aplikasi baris perintah resmi GitLab untuk mengerjakan hal yang biasanya dilakukan di website GitLab. |

## Pola penjelasan alur kerja (untuk pertanyaan "bagaimana cara kerja GitLab di tim?")

```
Ambil task → buat branch feat/TASK-123/... dari dev → ubah & commit → push branch
→ buat MR ke dev → pipeline jalan otomatis → rekan review → merge (squash)
→ MR dari branch yang sama ke uat → deploy UAT (manual) → user test
→ MR ke main → deploy PROD (manual, oleh Release Manager)
```

Arahkan user ke panduan lengkap di folder `docs/` repo pandawa-glab jika ingin belajar bertahap.
