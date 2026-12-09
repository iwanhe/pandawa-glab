# 3. Persiapan laptop dan akun

Ikuti langkah ini sekali per laptop. Contoh perintah memakai Windows (PowerShell) karena itu platform utama tim; perintah macOS/Linux disertakan bila berbeda.

## 3.1 Pastikan punya akun GitLab dan akses proyek

1. Buka `https://<host-gitlab-kcsi>` di browser dan login. Jika belum punya akun, minta ke admin GitLab KCSI.
2. Buka proyek yang akan dikerjakan, misalnya `pandawa/sipp`. Jika muncul *404 / Page not found*, Anda belum ditambahkan sebagai anggota — minta Maintainer proyek menambahkan Anda dengan peran **Developer**.

| Peran GitLab | Bisa apa (ringkas) |
|---|---|
| Reporter | Melihat kode, membuat issue |
| Developer | Push ke branch kerja, membuat MR, menjalankan pipeline |
| Maintainer | Merge ke branch terlindungi (sesuai pengaturan), mengatur proyek, variable, runner |
| Owner | Mengatur group dan anggota |

## 3.2 Pasang Git

```powershell
winget install --id Git.Git -e
```

macOS: `xcode-select --install` atau `brew install git`.

Tutup dan buka lagi terminal, lalu cek:

```bash
git --version
```

Perkenalkan diri ke Git (nama dan email kantor, muncul di setiap commit):

```bash
git config --global user.name "Nama Lengkap"
git config --global user.email "nama@kcsi.co.id"
git config --global init.defaultBranch main
git config --global pull.rebase true
```

> Windows: agar akhir baris file SQL tidak berubah-ubah, jalankan juga `git config --global core.autocrlf true`. Ikuti kesepakatan tim jika sudah ada.

## 3.3 Pasang glab (aplikasi terminal resmi GitLab)

```powershell
winget install glab
```

macOS: `brew install glab`. Cek:

```bash
glab --version
```

## 3.4 Buat token akses pribadi

Token adalah "kata sandi khusus" untuk glab. Jangan pernah membagikannya, menempelnya di chat (termasuk ke Claude), atau menyimpannya di repo.

1. Di GitLab, klik avatar Anda (kanan/kiri atas) → **Edit profile** → **Access tokens** (di versi baru: **Personal access tokens**).
2. Klik **Add new token**.
3. Nama: `glab-laptop-<nama>`. Tanggal kedaluwarsa: maksimal sesuai kebijakan (misalnya 90 hari).
4. Scope: centang **`api`** dan **`write_repository`**.
5. Klik **Create**, lalu salin token. Token hanya ditampilkan sekali.

## 3.5 Login glab

```bash
glab auth login --hostname <host-gitlab-kcsi>
```

Pilih jawaban berikut saat ditanya:

| Pertanyaan | Jawaban |
|---|---|
| How would you like to login? | Token |
| Paste your authentication token | tempel token dari langkah 3.4 (tidak terlihat saat diketik — normal) |
| Default git protocol | HTTPS (paling mudah di jaringan kantor) |
| Authenticate Git with your GitLab credentials? | Yes |

Untuk gitlab.com cukup `glab auth login`. Cek hasilnya:

```bash
glab auth status
```

Jika muncul `Logged in to <host> as <username>`, login berhasil. 🟢

## 3.6 Clone repo pertama

Pilih folder kerja, lalu:

```bash
cd D:\KCSI\GitLab                         # contoh folder kerja
glab repo clone pandawa/sipp
cd sipp
git branch -a                              # lihat daftar branch
```

Anda sekarang punya salinan lengkap repo. Branch yang aktif biasanya `main`; untuk bekerja, pindah ke `dev`:

```bash
git switch dev
git pull
```

## 3.7 Uji coba aman

Jalankan perintah baca berikut untuk membiasakan diri. Semuanya 🟢 aman:

```bash
glab repo view                 # info proyek
glab mr list                   # merge request yang masih terbuka
glab issue list                # issue terbuka
glab ci status --branch dev    # status pipeline terakhir di branch dev
git log --oneline -10          # 10 commit terakhir
```

## 3.8 (Opsional) Pasang Claude Code dan skill pandawa-glab

Lihat [bab 7](07-claude-code-dan-skill.md).

---

Lanjut: [4. Alur kerja harian PANDAWA](04-alur-kerja-harian.md).
