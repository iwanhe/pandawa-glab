# 11. Contekan perintah

🟢 baca · 🟡 mengubah, bisa dibatalkan · 🔴 berdampak, minta konfirmasi

## Persiapan

```bash
glab auth login --hostname <host-gitlab-kcsi>   # login (sekali)
glab auth status                                # 🟢 cek login
glab repo clone grup/proyek                     # unduh repo
```

## Mulai task

```bash
git switch dev && git pull                      # dev terbaru
git switch -c feat/TASK-123/deskripsi           # 🟡 branch baru
```

## Simpan dan kirim

```bash
git status                                      # 🟢 apa yang berubah
git diff                                        # 🟢 detail perubahan
git add <file/folder>                           # 🟡 pilih file
git commit -m "TASK-123: pesan"                 # 🟡 simpan
git push -u origin feat/TASK-123/deskripsi      # 🟡 kirim (pertama kali)
git push                                        # 🟡 kirim berikutnya
```

## Merge request

```bash
glab mr create --target-branch dev --title "TASK-123: ..." \
  --description-file mr.md --squash-before-merge=true --remove-source-branch=false   # 🟡
glab mr list                                    # 🟢 MR terbuka
glab mr list --reviewer=@me                     # 🟢 menunggu review saya
glab mr view [<id>]                             # 🟢 detail MR
glab mr diff <id>                               # 🟢 perubahan
glab mr checkout <id>                           # 🟡 ambil branch MR
glab mr note create <id> -m "komentar"          # 🟡 komentar
glab mr update <id> --title "TASK-123: ..."     # 🟡 ubah judul
glab mr approve <id>                            # 🔴 approve
glab mr merge <id> --squash                     # 🔴 merge (auto-merge aktif secara default)
```

## Pipeline

```bash
glab ci status                                  # 🟢 status pipeline branch ini
glab ci status --live                           # 🟢 pantau sampai selesai
glab ci view                                    # 🟢 tampilan stage & job
glab ci trace <nama-job>                        # 🟢 log job
glab ci list                                    # 🟢 daftar pipeline
glab ci lint                                    # 🟢 validasi .gitlab-ci.yml
glab ci retry <job-id>                          # 🟡 ulang job (bukan deploy)
```

## Issue

```bash
glab issue list                                 # 🟢
glab issue view <id>                            # 🟢
glab issue create -t "judul" -d "isi" -l bug    # 🟡
glab issue note <id> -m "komentar"              # 🟡
```

## Memperbarui branch dan konflik

```bash
git fetch origin
git rebase origin/main                          # 🟡
git rebase --continue                           # setelah konflik diselesaikan
git rebase --abort                              # batalkan rebase
git push --force-with-lease                     # 🔴 hanya branch sendiri
```

## Penyelamat

```bash
git log --oneline -10                           # 🟢 riwayat singkat
git stash                                       # 🟡 simpan sementara perubahan belum di-commit
git stash pop                                   # 🟡 kembalikan
git restore <file>                              # 🔴 buang perubahan file (belum di-commit)
```
