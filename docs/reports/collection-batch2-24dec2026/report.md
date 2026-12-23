# Koleksi batch 2 — 24 Desember 2026

42 MR developer ditambahkan setelah 19 entri lama: 61 entri unik. Project 501: 33; project 281: 9. Group A: 0; Group B: 42. Reported severity: 15 BLOCKER / 21 WARNING / 347 SUGGESTION (383 total). Ini pengukuran keluaran AI, bukan adjudikasi TP/FP atau PASS final.

## Diagnosis dan perbaikan

Penyebab terbukti pada script lama: `printf ... | python3 <<HEREDOC` memasang dua sumber stdin. Heredoc mengalahkan pipe; `json.load(sys.stdin)` di pembentukan MSG dan update state menerima EOF. Log menyebut line 2 pada blok stdin, bukan bukti kegagalan `json.load(QA_DASH)` di file. Pengiriman selanjutnya gagal dengan `The message is empty.` State tetap `{}`. Dashboard saat dibaca 9303 byte / mode 0600, state 3 byte / mode 0644, keduanya JSON valid. Tidak ditemukan bukti truncation dari snapshot ini; histori write tidak tersedia.

Trigger Python terpisah menghilangkan konflik stdin. HOME/PATH/GITLAB_HOST eksplisit; autentikasi memakai konfigurasi glab yang sudah ada. API/load/schema gagal menghasilkan WARN dan exit 1, bukan no-new. Lock nonblocking mencegah overlap; state hanya sesudah send berhasil, write memakai fsync + tmp/replace. Semua halaman dibaca, synthetic/infra/pin dan 281!466 dikecualikan. Tidak ada kredensial baru.

Backup runtime: `/Users/qainadigital/qa_skills_trigger_backup_20261224T003847` berisi script/state/dashboard asli beserta ukuran, permission, mtime, sha256. Instalasi tidak menemukan cron aktif; wrapper diganti atomik, cron tetap terpasang. Runtime dashboard snapshot di `/Users/qainadigital/qa_skills_collection_dashboard.json` memiliki 61 entri; dirty checkout 8391ffb tetap utuh. Canonical dashboard baru ada di branch PR ini. Snapshot runtime perlu disegarkan saat koleksi berikutnya dipublikasikan.

## Verifikasi

- Dry-run env -i, HOME eksplisit, PATH /usr/bin:/bin: sukses memakai glab existing auth.
- Watermark awal: 2026-12-04T14:54:55.587Z; 375 MR terbaca, 333 dikecualikan, 42 kandidat developer. Daftar lengkap dan alasan pengecualian: dry-run.json.
- Replay memakai state temp berisi 42 key: 0/0 new. Replay memakai dashboard baru dan state kosong: 0/0 new. Dry-run wrapper yang sudah diinstal: 0/0 new.
- 19 row awal sama secara struktural; 61 key (repo, MR) unik; rerun append tidak menambah duplikat.
- 4 unit tests: pagination, API error/schema, invalid JSON, dedupe, exclusion, send failure/state unchanged, atomic state, severity header/detail validation dan metadata exclusion.
- Snapshot private 42 MR details + seluruh halaman notes disimpan lokal di `/Users/qainadigital/qa_collection_batch2_evidence_24dec2026`; body review dibaca, audit line/hash/note URL/date/count evidence disimpan di inventory tanpa menyalin credential literal dari contoh review.

## Batas data

Empat MR (501!585/586/644/646) secara eksplisit menyatakan rules v1.5.0 UNAVAILABLE. Versi tercatat tetap v1.5.0 dengan rules_available=false. Satu review (501!579) tidak cocok dengan captured head; flag false dipertahankan. Review yang tersimpan adalah keluaran AI terbaru yang tersedia pada saat capture, bukan klaim review current-head untuk semua MR. Tidak ada bukti developer-posted review --self output + exit code pada deskripsi/diskusi author di 42 snapshot; semua Group B. Metadata di luar severity section tidak dihitung; inline yang menduplikasi summary tidak dihitung ulang. Angka summary bukan jumlah cacat unik.

Confluence belum diperbarui: tidak ada tool Confluence tersedia dalam sesi ini dan halaman target koleksi batch 2 belum terverifikasi. Ini blocker publikasi Confluence, bukan blocker koleksi lokal/Git. Handoff/outbox/inbox membawa status ini secara eksplisit. Tidak ada dummy dibuat, sehingga cleanup sendiri 0. Tidak ada perubahan ke MR developer, 281!466, artefak rilis, detector, severity, PR200, atau HB.

## Audit per MR (verbatim)

### 281!458

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/458#note_91161) — 2026-12-16T14:50:29.854Z; Group B; B/W/S 13/3/113.

> QA rules: qa-agent-skills@v1.5.6 (10 rule card(s), 4 knowledge entrie(s))

### 281!459

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/459#note_86627) — 2026-12-07T09:14:57.772Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v0.6.0 (8 rule card(s), 3 knowledge entrie(s))

### 501!579

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/579#note_88620) — 2026-12-11T09:56:08.559Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v1.3.5 (9 rule card(s), 3 knowledge entrie(s))

### 281!460

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/460#note_86828) — 2026-12-08T01:42:31.557Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v0.6.0 (8 rule card(s), 3 knowledge entrie(s))

### 281!461

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/461#note_87053) — 2026-12-08T07:33:11.630Z; Group B; B/W/S 0/0/0.

> QA rules: qa-agent-skills@v0.6.0 (8 rule card(s), 3 knowledge entrie(s))

### 281!462

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/462#note_87158) — 2026-12-08T08:45:54.113Z; Group B; B/W/S 0/2/1.

> QA rules: qa-agent-skills@v0.6.0 (8 rule card(s), 3 knowledge entrie(s))

### 501!581

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/581#note_87753) — 2026-12-10T05:45:59.256Z; Group B; B/W/S 0/2/1.

> QA rules: qa-agent-skills@v1.3.5 (9 rule card(s), 3 knowledge entrie(s))

### 501!583

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/583#note_87557) — 2026-12-09T09:09:30.408Z; Group B; B/W/S 0/0/0.

> QA rules: qa-agent-skills@v1.0.0 (9 rule card(s), 3 knowledge entrie(s))

### 501!585

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/585#note_89439) — 2026-12-14T09:16:15.354Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only — rules/review-checklist/r01-r21-review-policy.md unavailable; 8 rule card(s) unavailable; knowledge index unavailable

### 501!586

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/586#note_89401) — 2026-12-14T07:57:03.575Z; Group B; B/W/S 0/1/0.

> QA rules: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only — rules/review-checklist/r01-r21-review-policy.md unavailable; 8 rule card(s) unavailable; knowledge index unavailable

### 501!644

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/644#note_89153) — 2026-12-14T03:58:47.522Z; Group B; B/W/S 0/2/2.

> QA rules: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only — rules/review-checklist/r01-r21-review-policy.md unavailable; 8 rule card(s) unavailable; knowledge index unavailable

### 501!645

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/645#note_89702) — 2026-12-15T03:28:10.713Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.0 (10 rule card(s), 3 knowledge entrie(s))

### 501!646

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/646#note_89283) — 2026-12-14T06:18:14.727Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.0 UNAVAILABLE — review used core prompt only — rules/review-checklist/r01-r21-review-policy.md unavailable; 8 rule card(s) unavailable; knowledge index unavailable

### 501!647

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_93395) — 2026-12-22T04:05:20.839Z; Group B; B/W/S 0/2/2.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!655

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/655#note_89939) — 2026-12-15T08:20:58.242Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!656

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/656#note_89946) — 2026-12-15T08:24:11.218Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!657

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/657#note_89951) — 2026-12-15T08:26:08.960Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!658

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/658#note_89962) — 2026-12-15T08:28:20.875Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!659

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/659#note_89971) — 2026-12-15T08:30:09.835Z; Group B; B/W/S 0/0/3.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!660

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/660#note_89923) — 2026-12-15T08:14:52.079Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!661

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/661#note_89930) — 2026-12-15T08:15:32.579Z; Group B; B/W/S 0/0/0.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!662

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/662#note_89934) — 2026-12-15T08:17:05.970Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 281!506

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/506#note_92059) — 2026-12-17T14:21:32.972Z; Group B; B/W/S 1/0/4.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!663

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/663#note_90133) — 2026-12-15T11:43:00.803Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.1 (10 rule card(s), 4 knowledge entrie(s))

### 501!670

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/670#note_90351) — 2026-12-16T03:25:39.495Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.5 (10 rule card(s), 4 knowledge entrie(s))

### 501!677

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/677#note_90353) — 2026-12-16T03:34:03.947Z; Group B; B/W/S 0/0/4.

> QA rules: qa-agent-skills@v1.5.5 (10 rule card(s), 4 knowledge entrie(s))

### 501!678

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/678#note_93377) — 2026-12-22T03:52:03.881Z; Group B; B/W/S 0/1/42.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!679

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/679#note_93043) — 2026-12-21T04:20:57.283Z; Group B; B/W/S 0/3/11.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!683

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/683#note_93680) — 2026-12-22T19:15:20.091Z; Group B; B/W/S 1/0/15.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!684

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/684#note_93096) — 2026-12-21T05:16:50.960Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!685

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/685#note_91038) — 2026-12-16T11:55:49.952Z; Group B; B/W/S 0/0/2.

> QA rules: qa-agent-skills@v1.5.6 (10 rule card(s), 4 knowledge entrie(s))

### 501!715

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/715#note_93386) — 2026-12-22T03:58:42.352Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 281!543

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/543#note_91812) — 2026-12-17T08:00:20.225Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.10 (10 rule card(s), 4 knowledge entrie(s))

### 501!767

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/767#note_92651) — 2026-12-18T12:47:10.137Z; Group B; B/W/S 0/0/0.

> QA rules: qa-agent-skills@v1.5.19 (10 rule card(s), 4 knowledge entrie(s))

### 501!772

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/772#note_93644) — 2026-12-22T10:57:21.033Z; Group B; B/W/S 0/0/1.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!775

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/775#note_92787) — 2026-12-19T10:02:54.554Z; Group B; B/W/S 0/3/17.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!776

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/776#note_93061) — 2026-12-21T04:50:32.785Z; Group B; B/W/S 0/1/13.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!777

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/777#note_93516) — 2026-12-22T07:40:36.946Z; Group B; B/W/S 0/1/1.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 281!599

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/599#note_93478) — 2026-12-22T06:53:19.266Z; Group B; B/W/S 0/0/0.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!778

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/778#note_93451) — 2026-12-22T05:13:04.161Z; Group B; B/W/S 0/0/8.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 501!779

[Review](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/779#note_93566) — 2026-12-22T08:29:09.757Z; Group B; B/W/S 0/0/56.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

### 281!600

[Review](https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/600#note_93682) — 2026-12-22T19:42:33.864Z; Group B; B/W/S 0/0/28.

> QA rules: qa-agent-skills@v1.5.21 (10 rule card(s), 4 knowledge entrie(s))

