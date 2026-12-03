# Knowledge Registry

Registry tautan untuk standar dan template QA yang dipakai saat review maupun code generation.

## Prinsip

File ini adalah **indeks**, bukan salinan. Isi dokumen tidak disimpan di sini — hanya
metadata dan URL. Reviewer (AI) cukup mengetahui **standar mana yang berlaku**, lalu
merujuk ke sumber aslinya bila perlu detail.

Konsekuensi:

- Mengubah dokumen sumber **tidak** memerlukan perubahan di repo ini.
- `index.json` sengaja kecil (< 3 KB) agar aman di-fetch saat review berjalan.
- Bila fetch `index.json` gagal, review tetap jalan tanpa knowledge (pelengkap, bukan wajib).

## Struktur `index.json`

```json
{
  "version": "0.1.0",
  "updated": "YYYY-MM-DD",
  "entries": [
    {
      "id": "QATM",
      "title": "QA Test Management Standard",
      "kind": "standard",
      "scope": ["api", "web", "performance"],
      "url": "https://…",
      "version": "v2.1",
      "summary": "…"
    }
  ]
}
```

Field wajib: `id`, `title`, `kind`, `url`. Field opsional: `scope`, `version`, `summary`.

Nilai `kind` yang dipakai: `standard`, `template`, `reference`.

## Entri

Lihat [`index.json`](index.json) untuk daftar mesin-terbaca. Ringkasan manusia:

| ID | Judul | Jenis | Versi |
|----|-------|-------|-------|
| `QATM` | QA Test Management Standard | standard | v2.1 |
| `ISTQB` | ISTQB CTFL/CTAL-TM Notes | reference | — |
| `DOC-TEMPLATES` | QA Document Templates | template | v2.1 |

## Hubungan dengan `rules/`

- `rules/` = aturan **normatif** yang dipakai menilai temuan review (severity, kriteria).
- `knowledge/` = **referensi** standar eksternal yang menjadi dasar aturan tersebut.

Reviewer memakai `rules/` untuk memutuskan severity, dan `knowledge/` untuk menyebut
standar yang mendasari keputusan itu.

## Pemeliharaan

1. Tambah entri → ubah `index.json` **dan** tabel di atas.
2. Naikkan `version` bila ada entri baru/berubah.
3. Perbarui `updated` (format `YYYY-MM-DD`).
4. Catat perubahan di `../rules/CHANGELOG.md` bagian `Unreleased`.