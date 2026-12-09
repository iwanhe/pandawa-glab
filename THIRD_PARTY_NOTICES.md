# Pemberitahuan pihak ketiga

Repo ini menyertakan salinan (vendored) skill dari proyek berikut. Semuanya berlisensi MIT. Teks lisensi lengkap ada di folder [`licenses/`](licenses/). Versi persis yang disalin tercatat di [`upstream.conf`](upstream.conf).

| Komponen | Folder di repo ini | Sumber | Commit | Hak cipta | Lisensi |
|---|---|---|---|---|---|
| GitLab CLI Skills | `skills/gitlab-cli-skills/`, `skills/glab-*/`, `skills/SECURITY.md`, `skills/security-audit-99.md` | https://github.com/vince-winkintel/gitlab-cli-skills | `48d79c299f0890b25451f2c4166abaae2e45e918` | Copyright (c) 2026 Vince Lozada | MIT — [licenses/vince-winkintel.LICENSE](licenses/vince-winkintel.LICENSE) |
| GitLab CI Skill | `skills/gitlab-ci-skill/` | https://gitlab.com/gitlab-org/ci-cd/gitlab-ci-skill | `c3fb60fa982cf5db3510b8b65300a0f23a3c6e34` | Copyright (c) 2026-present GitLab Inc. | MIT — [licenses/gitlab-ci-skill.LICENSE](licenses/gitlab-ci-skill.LICENSE) |
| GitLab AI Skills (`mr-review`, `gitlab-babysit-mr`, `gitlab-pipeline-watch`) | `skills/mr-review/`, `skills/gitlab-babysit-mr/`, `skills/gitlab-pipeline-watch/` | https://gitlab.com/gitlab-org/ai/skills | `01b04c34ab822753687b822305c6f2f1a740731f` | Copyright (c) 2026 GitLab B.V. | MIT — [licenses/gitlab-ai-skills.LICENSE](licenses/gitlab-ai-skills.LICENSE) |

## Modifikasi

Skill upstream tidak diubah, kecuali:

- `skills/gitlab-babysit-mr/SKILL.md` dan `skills/gitlab-babysit-mr/references/failure-actions.md` — ditambah bagian "Penyesuaian PANDAWA". Perubahan persisnya ada di [`overlays/gitlab-babysit-mr.patch`](overlays/gitlab-babysit-mr.patch).

GitLab adalah merek dagang GitLab Inc. Repo ini tidak berafiliasi dengan atau didukung oleh GitLab Inc.
