# Dual-Run — Varian A (fetch rules saat review)

**Tanggal:** 2026-12-03
**Mekanisme:** A + fetch saat review, varian anggaran **A-2**
**Pin:** `QA_RULES_REF` default `v0.1.0`

## Cakupan pengujian ini — baca dulu

Dual-run di sini membandingkan **prompt rakitan** (deterministik): system prompt
sebelum vs sesudah injeksi rules. Ini membuktikan fetch, parsing, injeksi, dan
fallback bekerja, serta mengukur biaya token.

**Yang TIDAK dicakup:** perbandingan **temuan AI** pada MR yang sama. Kredensial
AI provider tidak tersedia di mesin lokal (`AI_API_KEY`, `AI_BASE_URL`,
`AI_MODEL` semuanya unset), dan kredensial hanya ada di CI. Perbandingan temuan
akan terjadi pada pipeline MR core itu sendiri:
- api-test-core PR #109
- web-test-core PR #117

Pada kedua MR itu job `ai_code_review` menjalankan prompt baru (dengan fetch) dan
memposting komentar yang memuat baris `QA rules: qa-agent-skills@v0.1.0 (…)`,
sehingga ref yang benar-benar dipakai dapat diverifikasi dari komentar tersebut.

## Hasil render

| Core | Domain | Sebelum | Sesudah | Delta | Rule card | Knowledge |
|---|---|---|---|---|---|---|
| api-test-core | `api` | 6.472 char / 85 baris | 18.739 char / 260 baris | +12.267 | 8 | 3 |
| web-test-core | `web` | 6.008 char / 80 baris | 17.440 char / 256 baris | +11.432 | 9 | 3 |

Status line yang dicetak dan masuk ke komentar review:

```
QA rules: qa-agent-skills@v0.1.0 (8 rule card(s), 3 knowledge entrie(s))
QA rules: qa-agent-skills@v0.1.0 (9 rule card(s), 3 knowledge entrie(s))
```

## Apa yang masuk ke prompt

1. **Reviewer Policy (R1–R21) — teks penuh**, 19 sub-aturan dengan `Severity:`
   eksplisit. Menggantikan blok yang sebelumnya diduplikasi byte-per-byte di
   ketiga prompt core, jadi bagian ini tidak menambah duplikasi.
2. **Additional Rule Cards (index)** — satu baris per rule: id, severity, judul,
   tujuan satu kalimat.
   - `api`: QA-GEN-001, CODE-QUAL-001/002/003, AUTO-CONT-001/002, COMMIT-001
   - `web`: CODE-QUAL-001/002/003, AUTO-CONT-001/002, COMMIT-001, SCENARIO-GEN-001/002
3. **Knowledge Standards** — 3 entri dari `knowledge/index.json`: QATM (v2.1),
   ISTQB, DOC-TEMPLATES (v2.1). Hanya metadata + URL, bukan isi dokumen.

## Invarian yang diperiksa

| Pemeriksaan | Hasil |
|---|---|
| Tidak ada `\n---\n` liar (akan merusak split system/user) | ✅ lulus |
| Marker `<!-- QA_RULES:REVIEW-POLICY-R1-R21 -->` terpakai tepat sekali | ✅ lulus |
| Seksi `Output Requirements` prompt asli tetap utuh | ✅ lulus |
| Instruksi blok inline tetap utuh | ✅ lulus |
| 19 sub-aturan R1–R21 hadir dengan `Severity:` | ✅ lulus |
| Tidak ada nama produk internal di blok hasil fetch | ✅ lulus (`checks/no-internal-content.py` PASSED) |

## Uji fallback

| Skenario | Hasil |
|---|---|
| `QA_RULES_REF=v9.9.9` (tag tidak ada) | Prompt **tidak berubah**; status `UNAVAILABLE`; review lanjut |
| `QA_RULES_REF=v9.9.9` + `QA_RULES_REQUIRED=true` | `RuntimeError` — job gagal sesuai opt-in |
| Rate limit Contents API habis (60/jam) | Tetap berhasil via `raw.githubusercontent.com` |

## Temuan selama pengujian (dan perbaikannya)

1. **Kuota GitHub Contents API 60/jam tanpa token.** Satu review butuh ~9 file →
   kuota habis dalam ~7 review, dan gejalanya adalah review yang diam-diam
   kehilangan rules. Perbaikan: `raw.githubusercontent.com` jadi jalur primer
   (tidak kena kuota itu), Contents API tetap sebagai fallback.
2. **Ringkasan indeks menduplikasi judul** (`Title — Title`) karena pengambil
   ringkasan mengambil baris H1. Perbaikan: heading di-skip.
3. **Peringatan fallback terlalu panjang** untuk komentar review (mendaftar
   seluruh path). Perbaikan: diringkas jadi jumlah rule yang gagal.
4. **`execution-tags.md` memuat nama produk internal** (`inagov`, `meterai`, dst.)
   sehingga `checks/no-internal-content.py` FAILED — pelanggaran lama, bukan dari
   perubahan ini. Diperbaiki dengan placeholder; check kini PASSED.

## Berkas

- `api-test-core/prompt_old.txt`, `prompt_new.txt`, `status.txt`
- `web-test-core/prompt_old.txt`, `prompt_new.txt`, `status.txt`

Dihasilkan langsung oleh `apply_qa_rules()` pada branch `feat/qa-rules-fetch-at-review`
(api-test-core `422a95d`, web-test-core `248b5fa`).
## Bukti dari pipeline nyata (bukan lokal)

Kedua MR core menjalankan job review dengan prompt baru. Baris audit yang dicetak
`apply_qa_rules()` muncul di komentar review, sehingga ref yang dipakai terbukti:

**api-test-core PR #109** — https://github.com/peruri-qa/api-test-core/pull/109
```
**QA rules:** `QA rules: qa-agent-skills@v0.1.0 (8 rule card(s), 3 knowledge entrie(s))`
### 🔴 BLOCKER - Harus Diperbaiki
> **Status:** Tidak ada blocker
**Status:** APPROVED WITH SUGGESTIONS
```
Job `ai-pr-review`: **pass**. Dua putaran (sebelum dan sesudah perbaikan temuan
review) sama-sama **0 blocker**.

**web-test-core PR #117** — https://github.com/peruri-qa/web-test-core/pull/117
```
**QA rules:** `QA rules: qa-agent-skills@v0.1.0 (9 rule card(s), 3 knowledge entrie(s))`
**Status:** APPROVED WITH SUGGESTIONS
```
Job `ai-pr-review`: **pass**. Tidak ada seksi BLOCKER pada review.

Ini melengkapi kekosongan yang diakui di awal: fetch rules terbukti bekerja
**di dalam CI**, dengan kredensial CI, pada review sungguhan.

## Temuan review yang diperbaiki pada putaran kedua

AI review PR #109 menandai tiga hal yang benar dan sudah diperbaiki di komit
`c8d128d` (api) dan `66d41cf` (web):

1. `QA_RULES_DOMAIN` terkunci di kode → kini `os.getenv("QA_RULES_DOMAIN", …)`
   dengan validasi; nilai tak dikenal kembali ke default.
2. `inject_rules` bisa menduplikasi R1–R21 pada prompt yang belum dimigrasi →
   kini mendeteksi kebijakan inline dan hanya menambahkan indeks rule.
3. `ai_review_rules.py` tanpa newline di akhir file → ditambahkan.

Satu WARNING dari review **tidak** diubah karena disengaja: `apply_qa_rules()`
mengimpor `ai_review_rules` secara lokal di dalam fungsi. Itu melindungi core
bila modul belum terbawa saat deploy (mis. consumer menarik script lama), dan
sudah ditangani dengan `except ImportError` yang membuat review tetap jalan.
