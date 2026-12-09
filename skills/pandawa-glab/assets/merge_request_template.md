## Ringkasan

<!-- Judul MR diawali ID task: "TASK-123: ringkasan singkat" -->
<!-- Apa yang berubah dan kenapa, 1–3 kalimat. -->

- **Task / issue:** <!-- TASK-123 atau #45 -->
- **Kategori perubahan:** <!-- Emergency / Standard / Normal / Major (Change Management Policy) -->
- **Alur:** <!-- feat/TASK-123/... → dev | uat | main -->

## Objek yang berubah

| Jenis | Nama | Perubahan |
|---|---|---|
| <!-- PACKAGE / TABLE / VIEW / APEX page --> | <!-- XTD_... / APX_... / App 100 Page 12 --> | <!-- baru / ubah / hapus --> |

## Patch

- Folder: `patches/<!-- YYYY-MM-DD_seq_TASK-ID -->/`
- [ ] `install.sql` ada dan sudah dijalankan di DEV tanpa error
- [ ] `rollback.sql` ada (wajib untuk perubahan struktur tabel / data)
- [ ] `deployment_log_DEV.log` di-commit
- Bergantung pada patch lain: <!-- tidak ada / TASK-045 -->

## Cara uji

1. <!-- langkah uji di DEV/UAT -->

Hasil uji di DEV: <!-- lolos / catatan -->

## Checklist developer

- [ ] Nama branch `feat/{TASK_ID}/...` atau `hotfix/{TASK_ID}/...`
- [ ] Sesuai standar penamaan (prefix `XTD_` / `APX_`, suffix `_PKG`, `_V`, dst.)
- [ ] Tidak ada kredensial, URL, atau nilai khusus environment yang di-hardcode
- [ ] Exception handling ada; tidak ada `WHEN OTHERS THEN NULL`
- [ ] Export APEX: split, readable, embedded code report
- [ ] Pipeline MR hijau

## Untuk reviewer

<!-- Bagian yang perlu perhatian khusus, risiko, dampak ke modul lain. -->
