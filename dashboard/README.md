# KPI Dashboard

Static HTML dashboard untuk memantau efektivitas AI review berdasarkan qa-agent-skills rules.

## Fitur

- **5 Metrik KPI**: Findings/MR, Fix Rate, False Positive Rate, Time to Resolve, Rule Coverage
- **4 Chart**: Severity Distribution, Trend per MR, Platform Distribution, Top Rule Violations
- **Tabel MR**: 20 MR terbaru dengan detail findings
- **Dark/Light Theme**: Toggle theme dengan penyimpanan preferensi
- **Responsive**: Mobile-friendly layout

## Cara Penggunaan

### 1. Collect Data

```bash
# Set environment variables
export GITHUB_TOKEN="your-github-token"
export GITLAB_TOKEN="your-gitlab-token"

# Collect data (default: 30 hari terakhir)
python3 collect_data.py

# Collect data untuk periode tertentu
python3 collect_data.py 60  # 60 hari terakhir
```

Data akan disimpan ke `data/mr_data.json`.

### 2. Buka Dashboard

Buka `index.html` di browser. Dashboard akan otomatis load data dari `data/mr_data.json`.

### 3. Deploy (Opsional)

Dashboard ini static HTML, bisa di-deploy ke:
- GitHub Pages
- GitLab Pages
- Netlify/Vercel
- S3 static hosting

## Metrik KPI

| Metrik | Deskripsi | Target |
|--------|-----------|--------|
| Findings/MR | Rata-rata temuan per MR | ≤ 2.0 |
| Fix Rate | % MR dengan temuan yang di-fix | ≥ 80% |
| False Positive Rate | % temuan yang tidak relevan | ≤ 15% |
| Time to Resolve | Rata-rata waktu MR creation → merge | ≤ 24h |
| Rule Coverage | Jumlah unique rules yang ter-trigger | ≥ 10 |

## Struktur Data

```json
{
  "mr_number": 455,
  "repo": "qa/api-test-automation",
  "platform": "gitlab",
  "created_at": "2026-12-03T17:44:07Z",
  "merged_at": "2026-12-03T18:30:00Z",
  "author": "username",
  "blockers": 0,
  "warnings": 2,
  "suggestions": 3,
  "total_findings": 5,
  "time_to_resolve_hours": 0.76,
  "rules_violated": ["QA-SEC-001", "QA-FE-003"],
  "mr_url": "https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/455"
}
```

## Repositories yang Dimonitor

### GitHub
- `peruri-qa/api-test-core`
- `peruri-qa/web-test-core`

### GitLab
- `qa/api-test-automation`
- `qa/web-test-automation`

## Teknologi

- **HTML5** + **CSS3** (vanilla, no framework)
- **Chart.js 4.4** (CDN)
- **Python 3** (data collector)
- **requests** library (API calls)
