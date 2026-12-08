# Analisis 7 Rule FAIL — Usulan Jalan Keluar

**Tanggal:** 7 Desember 2026  
**Status:** Accepted — Implementation in progress (see docs/SAST-IMPLEMENTATION.md)  
**Konteks:** 7 rule (QA-PRD-002, QA-PRD-004, QA-SEC-001-005) gagal saat testing via MR test

---

## Ringkasan Eksekutif

Ketujuh rule yang gagal memiliki **root cause yang sama**: AI review saat ini hanya me-review **test code** (Gherkin feature files), bukan **application code**. Rule-rule ini dirancang untuk mendeteksi pelanggaran di application code, sehingga tidak dapat di-enforce via test code review.

**Rekomendasi Utama:** MR testing bukan metode yang tepat untuk 7 rule ini. Diperlukan pendekatan alternatif: static analysis tools atau integrasi dengan application code review.

---

## Analisis Per Rule

### 1. QA-PRD-002: Data Integrity Standards

**Scope Rule:**
- Foreign key constraints
- Cascade rules
- Audit trails
- Data validation
- Transaction management

**Mengapa Gagal:**
Rule ini mendeteksi pelanggaran di **database schema** dan **application-level data validation**. MR test hanya berisi test code (Gherkin), tidak ada database schema atau application code yang bisa di-review.

**Contoh Violation yang Tidak Terdeteksi:**
```sql
-- SALAH: No foreign key constraint
CREATE TABLE orders (
  id INT PRIMARY KEY,
  user_id INT,  -- No constraint!
  total DECIMAL(10,2)
);
```

```javascript
// SALAH: No data validation
function createUser(data) {
  db.query('INSERT INTO users SET ?', data);
}
```

**Usulan Jalan Keluar:**

**Opsi A: Static Analysis Tools (RECOMMENDED)**
- **Tool:** SonarQube, SQLFluff, atau custom linter
- **Cara kerja:** Scan database migration files dan application code
- **Kelebihan:** Automated, bisa detect pattern violation
- **Kekurangan:** Perlu setup dan maintenance

**Opsi B: Manual Review**
- **Reviewer:** Database engineer / Backend lead
- **Cara kerja:** Review setiap PR yang mengubah schema atau data layer
- **Kelebihan:** Akurat, bisa detect complex violations
- **Kekurangan:** Time-consuming, tidak scalable

**Opsi C: Extend AI Review Scope**
- **Cara kerja:** AI reviewer diperluas untuk me-review application code (bukan hanya test code)
- **Kelebihan:** Automated, consistent
- **Kekurangan:** Perlu development effort, risk false positive

**Rekomendasi:** **Opsi A** (Static Analysis) + **Opsi B** (Manual Review untuk complex cases)

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah benar dan comprehensive
- **Yang perlu diubah:** Metode enforcement, bukan rule-nya

---

### 2. QA-PRD-004: Integration Patterns Standards

**Scope Rule:**
- Retry logic
- Circuit breaker pattern
- Timeout handling
- Graceful degradation
- Idempotency
- Rate limiting awareness

**Mengapa Gagal:**
Rule ini mendeteksi **application-level architectural patterns**. MR test hanya berisi test code, tidak ada application code yang mengimplementasi integration patterns.

**Contoh Violation yang Tidak Terdeteksi:**
```javascript
// SALAH: No retry logic, no timeout
async function callExternalAPI() {
  return await fetch('https://api.example.com/data');
}
```

```javascript
// SALAH: No circuit breaker
async function processPayment(paymentData) {
  return await paymentGateway.charge(paymentData);
}
```

**Usulan Jalan Keluar:**

**Opsi A: Static Analysis + AST Parsing (RECOMMENDED)**
- **Tool:** Custom ESLint rules, ArchUnit, atau custom linter
- **Cara kerja:** Parse AST untuk detect missing patterns (retry, timeout, circuit breaker)
- **Kelebihan:** Automated, bisa detect pattern absence
- **Kekurangan:** Complex rules, perlu maintenance

**Opsi B: Architecture Review**
- **Reviewer:** Senior developer / Architect
- **Cara kerja:** Review setiap PR yang mengubah integration layer
- **Kelebihan:** Akurat, bisa detect architectural violations
- **Kekurangan:** Time-consuming

**Opsi C: Template-Based Approach**
- **Cara kerja:** Sediakan template untuk integration patterns, developer tinggal pakai
- **Kelebihan:** Consistent, mudah digunakan
- **Kekurangan:** Tidak enforce compliance

**Rekomendasi:** **Opsi A** (Static Analysis) untuk automated detection, **Opsi B** (Architecture Review) untuk complex cases

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah benar
- **Yang perlu diubah:** Metode enforcement

---

### 3. QA-SEC-001: Input Validation Standards

**Scope Rule:**
- Server-side validation
- Parameterized queries
- Input sanitization
- Whitelist validation
- Type validation
- Length validation

**Mengapa Gagal:**
Rule ini mendeteksi **security vulnerabilities di application code** (SQL injection, XSS, dll). MR test hanya berisi test code, tidak ada application code yang bisa di-review untuk vulnerabilities.

**Contoh Violation yang Tidak Terdeteksi:**
```python
# SALAH: SQL Injection vulnerable
def get_user(username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return db.execute(query)
```

```javascript
// SALAH: XSS vulnerable
app.get('/profile', (req, res) => {
  const username = req.query.username;
  res.send(`<h1>Welcome, ${username}</h1>`);
});
```

**Usulan Jalan Keluar:**

**Opsi A: SAST Tools (RECOMMENDED)**
- **Tool:** SonarQube, Snyk, Semgrep, atau OWASP ZAP
- **Cara kerja:** Static Application Security Testing (SAST) untuk detect vulnerabilities
- **Kelebihan:** Industry standard, comprehensive, automated
- **Kekurangan:** Perlu setup, bisa ada false positive

**Opsi B: Security Review**
- **Reviewer:** Security engineer
- **Cara kerja:** Manual security review untuk setiap PR
- **Kelebihan:** Akurat, bisa detect complex vulnerabilities
- **Kekurangan:** Time-consuming, butuh security expertise

**Opsi C: Pre-commit Hooks**
- **Tool:** git-secrets, gitleaks, custom hooks
- **Cara kerja:** Scan code sebelum commit
- **Kelebihan:** Early detection, automated
- **Kekurangan:** Terbatas pada pattern-based detection

**Rekomendasi:** **Opsi A** (SAST Tools) adalah **WAJIB** untuk security rules. Ini industry standard.

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah sesuai OWASP standards
- **Yang perlu diubah:** Metode enforcement (harus pakai SAST tools)

---

### 4. QA-SEC-002: Authentication Standards

**Scope Rule:**
- Password storage (bcrypt, Argon2)
- Session management
- Brute force protection
- Multi-factor authentication
- Password reset flow
- JWT best practices

**Mengapa Gagal:**
Rule ini mendeteksi **authentication vulnerabilities di application code**. MR test tidak berisi application code.

**Contoh Violation yang Tidak Terdeteksi:**
```python
# SALAH: Plain text password
def register_user(username, password):
    db.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
```

```javascript
// SALAH: Predictable session ID
const sessionId = Date.now().toString();
res.cookie('session', sessionId);
```

**Usulan Jalan Keluar:**

**Opsi A: SAST + Secret Detection (RECOMMENDED)**
- **Tool:** SonarQube, git-secrets, gitleaks, trufflehog
- **Cara kerja:** Detect insecure patterns dan secret leakage
- **Kelebihan:** Automated, comprehensive
- **Kekurangan:** Perlu setup

**Opsi B: Security Review**
- **Reviewer:** Security engineer
- **Cara kerja:** Manual review untuk authentication implementation
- **Kelebihan:** Akurat
- **Kekurangan:** Time-consuming

**Rekomendasi:** **Opsi A** (SAST + Secret Detection)

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah sesuai OWASP standards
- **Yang perlu diubah:** Metode enforcement

---

### 5. QA-SEC-003: Authorization Standards

**Scope Rule:**
- Role-Based Access Control (RBAC)
- Resource ownership validation
- Principle of least privilege
- Horizontal privilege escalation protection
- Vertical privilege escalation protection
- API endpoint authorization

**Mengapa Gagal:**
Rule ini mendeteksi **authorization vulnerabilities di application code**. MR test tidak berisi application code.

**Contoh Violation yang Tidak Terdeteksi:**
```python
# SALAH: No ownership check - IDOR vulnerability
@app.route('/api/orders/<order_id>')
@login_required
def get_order(order_id):
    order = Order.query.get(order_id)
    return jsonify(order.to_dict())  # Any logged-in user can access!
```

```javascript
// SALAH: Client-side role check only
app.post('/api/admin/create-user', (req, res) => {
  // No server-side role validation!
  const { username, role } = req.body;
  createUser(username, role);
  res.json({ success: true });
});
```

**Usulan Jalan Keluar:**

**Opsi A: SAST + Custom Rules (RECOMMENDED)**
- **Tool:** SonarQube, Semgrep dengan custom rules
- **Cara kerja:** Detect missing authorization checks, IDOR patterns
- **Kelebihan:** Automated
- **Kekurangan:** Complex rules, perlu tuning

**Opsi B: Security Review + Penetration Testing**
- **Reviewer:** Security engineer
- **Cara kerja:** Manual review + penetration testing
- **Kelebihan:** Comprehensive, bisa detect complex vulnerabilities
- **Kekurangan:** Time-consuming, expensive

**Rekomendasi:** **Opsi A** (SAST) + **Opsi B** (Security Review untuk critical endpoints)

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah sesuai OWASP standards
- **Yang perlu diubah:** Metode enforcement

---

### 6. QA-SEC-004: Data Protection Standards

**Scope Rule:**
- Data classification
- Encryption at rest
- Encryption in transit
- Data masking in logs
- Data retention and deletion
- GDPR compliance

**Mengapa Gagal:**
Rule ini mendeteksi **data protection violations di application code**. MR test tidak berisi application code.

**Contoh Violation yang Tidak Terdeteksi:**
```python
# SALAH: Storing PII in plain text
class User:
    def __init__(self, name, email, ssn, credit_card):
        self.name = name
        self.email = email
        self.ssn = ssn  # Plain text SSN!
        self.credit_card = credit_card  # Plain text credit card!
```

```python
# SALAH: Logging sensitive data
logger.info(f"Credit card: {credit_card}")  # Plain text credit card!
```

**Usulan Jalan Keluar:**

**Opsi A: SAST + Secret Detection (RECOMMENDED)**
- **Tool:** SonarQube, git-secrets, gitleaks
- **Cara kerja:** Detect PII in plain text, insecure logging
- **Kelebihan:** Automated
- **Kekurangan:** Perlu tuning untuk reduce false positive

**Opsi B: Data Protection Review**
- **Reviewer:** Security engineer / Data protection officer
- **Cara kerja:** Manual review untuk data handling
- **Kelebihan:** Akurat
- **Kekurangan:** Time-consuming

**Rekomendasi:** **Opsi A** (SAST + Secret Detection)

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah sesuai GDPR dan security best practices
- **Yang perlu diubah:** Metode enforcement

---

### 7. QA-SEC-005: API Security Standards

**Scope Rule:**
- Rate limiting
- CORS configuration
- JWT security
- Input validation & sanitization
- API versioning
- Security headers
- Error handling
- API documentation security

**Mengapa Gagal:**
Rule ini mendeteksi **API security vulnerabilities di application code**. MR test tidak berisi application code.

**Contoh Violation yang Tidak Terdeteksi:**
```python
# SALAH: No rate limiting
@app.route('/api/login', methods=['POST'])
def login():
    # Unlimited login attempts
    username = request.json.get('username')
    password = request.json.get('password')
```

```python
# SALAH: Overly permissive CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})  # Allow all origins!
```

```python
# SALAH: JWT without expiration
def create_token(user_id):
    return jwt.encode({'user_id': user_id}, SECRET_KEY, algorithm='HS256')
    # No expiration!
```

**Usulan Jalan Keluar:**

**Opsi A: SAST + API Security Scanner (RECOMMENDED)**
- **Tool:** SonarQube, OWASP ZAP, Snyk
- **Cara kerja:** Detect API security vulnerabilities
- **Kelebihan:** Automated, comprehensive
- **Kekurangan:** Perlu setup

**Opsi B: API Security Review**
- **Reviewer:** Security engineer
- **Cara kerja:** Manual review untuk API implementation
- **Kelebihan:** Akurat
- **Kekurangan:** Time-consuming

**Rekomendasi:** **Opsi A** (SAST + API Security Scanner)

**Apakah Rule Perlu Diperbaiki?**
- **TIDAK** — Rule sudah sesuai OWASP API Security Top 10
- **Yang perlu diubah:** Metode enforcement

---

## Kesimpulan dan Rekomendasi

### Root Cause
Ketujuh rule gagal karena **AI review saat ini hanya me-review test code**, bukan application code. Rule-rule ini dirancang untuk application-level violations.

### Apakah Rule Perlu Diperbaiki?
**TIDAK** — Semua 7 rule sudah benar dan comprehensive. Rule sudah sesuai dengan:
- OWASP Top 10
- OWASP API Security Top 10
- GDPR
- Industry best practices

**Yang perlu diubah:** Metode enforcement, bukan rule-nya.

### Metode Enforcement yang Tepat

#### Untuk QA-SEC Rules (5 rules)
**WAJIB menggunakan SAST (Static Application Security Testing) tools:**
- **SonarQube** (recommended) — comprehensive, industry standard
- **Snyk** — good for dependency scanning
- **Semgrep** — customizable rules
- **OWASP ZAP** — for runtime testing

**Timeline:**
- Week 1-2: Setup SonarQube/SAST tools
- Week 3-4: Configure rules dan integrate dengan CI/CD
- Week 5-6: Testing dan tuning
- Week 7-8: Rollout ke semua project

#### Untuk QA-PRD Rules (2 rules)
**Menggunakan static analysis + manual review:**
- **QA-PRD-002 (Data Integrity):** SQLFluff untuk schema, SonarQube untuk application code
- **QA-PRD-004 (Integration Patterns):** Custom ESLint rules atau ArchUnit

**Timeline:**
- Week 1-3: Setup static analysis tools
- Week 4-6: Develop custom rules
- Week 7-8: Testing dan rollout

### Alternatif: Extend AI Review Scope

Jika ingin tetap menggunakan AI review untuk 7 rule ini:
1. **Perluas scope AI reviewer** untuk me-review application code (bukan hanya test code)
2. **Develop custom prompts** untuk setiap rule
3. **Testing ulang** dengan application code

**Risiko:**
- False positive tinggi
- Perlu development effort besar
- Sulit maintain

**Rekomendasi:** Tetap gunakan SAST tools untuk security rules, karena ini industry standard dan lebih reliable.

### Action Items

1. **JANGAN ubah 7 rule ini** — rule sudah benar
2. **Setup SAST tools** untuk QA-SEC rules (SonarQube recommended)
3. **Setup static analysis** untuk QA-PRD rules
4. **Integrate dengan CI/CD** agar automated
5. **Training** untuk developer dan QA tentang tools baru
6. **Monitoring** dan tuning untuk reduce false positive

### Status Akhir 7 Rule

| Rule | Status | Metode Enforcement yang Tepat | Priority |
|------|--------|-------------------------------|----------|
| QA-PRD-002 | FAIL via MR test | Static Analysis (SQLFluff + SonarQube) | Medium |
| QA-PRD-004 | FAIL via MR test | Static Analysis (Custom ESLint/ArchUnit) | Medium |
| QA-SEC-001 | FAIL via MR test | SAST (SonarQube/Snyk) | **HIGH** |
| QA-SEC-002 | FAIL via MR test | SAST + Secret Detection | **HIGH** |
| QA-SEC-003 | FAIL via MR test | SAST + Security Review | **HIGH** |
| QA-SEC-004 | FAIL via MR test | SAST + Secret Detection | **HIGH** |
| QA-SEC-005 | FAIL via MR test | SAST + API Security Scanner | **HIGH** |

**Catatan:** QA-SEC rules adalah **HIGH priority** karena menyangkut security vulnerabilities yang bisa menyebabkan data breach.

---

## Penutup

MR testing **bukan metode yang tepat** untuk 7 rule ini. Rule-rule ini memerlukan **static analysis tools** (SAST untuk security rules) atau **manual review** (untuk complex architectural patterns).

**Rekomendasi utama:**
1. Setup SAST tools (SonarQube) untuk QA-SEC rules
2. Setup static analysis untuk QA-PRD rules
3. Integrate dengan CI/CD
4. Training untuk tim

**Jangan ubah rule** — rule sudah benar. Yang perlu diubah adalah metode enforcement.

---

**Dibuat oleh:** QA Platform Team  
**Tanggal:** 7 Desember 2026  
**Status:** ✅ Accepted — Implementation Complete  
**Updated:** 8 Desember 2026

## Implementation Status

### ✅ Completed (8 Desember 2026)

1. **qa-application-review skill (v1.0.0)**
   - Agent-executable static analysis patterns for all 7 FAIL rules
   - Validation scripts: `scripts/validate-qa-prd-rules.sh` and `scripts/validate-qa-sec-rules.sh`
   - Can run without SAST tools installed
   - Documentation: `skills/qa-application-review/SKILL.md`

2. **SAST Implementation Proposal**
   - SonarQube + Semgrep setup plan
   - 8-week timeline: setup → integrate → configure → rollout
   - Zero cost (open source tools)
   - Documentation: `docs/SAST-IMPLEMENTATION.md`

3. **Developer Action Items**
   - 501!546 BLOCKER documented (combined run-suite tag)
   - 5 stale rules MRs identified for re-review
   - Documentation: `docs/DEVELOPER-ACTION-ITEMS.md`

4. **Stale Rules Re-Review Guide**
   - Process for re-reviewing 5 MRs with outdated rules
   - Per-MR checklist and expected outcomes
   - Documentation: `docs/STALE-RULES-REVIEW-GUIDE.md`

5. **Confluence Sync**
   - 1315799042 (QA Skills Testing) v7
   - 1315209273 (Hasil Test) v8
   - 1315995657 (Cara Pakai) v3
   - 1315242284 (Kontribusi) v3

### 🔄 In Progress

- **PR #13:** All changes committed and pushed
  - Branch: `docs/sast-implementation-and-developer-actions`
  - Status: MERGEABLE, checks PASS
  - Files: 17 changed (2 new skills, 2 scripts, 3 docs, 4 Confluence refs)

### ⏳ Pending (External Approval)

- **SAST Tool Installation:** Requires Infrastructure/DevOps/Security approval
  - Template: `docs/SAST-IMPLEMENTATION.md` section 3 (Activation Steps)
  - Timeline: 8 weeks after approval

### 📋 Developer Actions (Read-Only)

- **501!546:** BLOCKER — combined run-suite tag incorrect (must fix)
- **5 stale MRs:** Re-review with v0.7.0 required
  - 501!547, 501!548 (v0.3.0 → v0.7.0)
  - 281!452 (module unavailable → v0.7.0)
  - 281!453 (v0.2.0 → v0.7.0)
  - 281!458 (v0.4.0 → v0.7.0)

## Next Steps

1. Merge PR #13 (ready)
2. Request SAST approval from Infrastructure/DevOps/Security teams
3. Trigger re-review for 5 stale MRs
4. Notify developers about action items
5. Monitor SAST implementation progress
