<!-- ai-mr-review:inadigital-api -->
## 🤖 AI Code Review

`d0fefb93` · `feat/KMS/add-test-case-knowledge-authoring-review` → `main` · core `api-test-core@main` · `inadigital/inadigital-pro`
37 file diubah · 8 peer file · 0 class di-import
QA rules: qa-agent-skills@v1.5.6 (10 rule card(s), 4 knowledge entrie(s))

> ℹ️ **MR besar:** diff direview dalam 2 bagian terpisah lalu digabung otomatis.
>
> Diff dipotong (low-signal atau terlalu besar): `src/main/resources/schemas/inagov/kms/knowledge-detail.json`, `src/main/resources/schemas/inagov/kms/knowledge-list.json`, `src/main/resources/schemas/inagov/kms/knowledge-master-substansi.json`, `src/main/resources/schemas/inagov/kms/review-history.json`, `src/main/resources/schemas/inagov/kms/review-submission-detail.json`, `src/main/resources/schemas/inagov/kms/review-submissions.json`.

### Executive Summary

**Perubahan:** Penambahan 102 automated API test cases untuk INAgov 2026 KMS (Knowledge Management System) mencakup authoring, review, upload, dan supporting data.

**Quick Stats:**
- Files Changed: 37
- Java Files: 4 | Feature Files: 18 | Config/Schema: 15
- Security Issues: 13 | Quality Issues: 3 | Suggestions: 113 (code only)

**MR Hygiene:**
- Title Format: Valid - Mengikuti format conventional commit `feat(scope): description`.
- Version Impact: tidak relevan (repo tanpa auto-versioning)
- Test Evidence: Present - Terdapat screenshot dan ringkasan hasil eksekusi (102/102 passed).
- Impacted Scenario Test: Covered - Screenshot dan deskripsi memvalidasi 102 scenario baru.

---

### MR Format & Test Evidence

> **Status:** Valid

**Title & Versioning Check:**
- Title saat ini: `feat(kms): add KMS knowledge API tests for API.KMS.001-102`
- Expected format: `<type>(<scope>): <description>`
- Predicted version impact: tidak relevan (repo tanpa auto-versioning)
- Assessment: Title sudah sesuai dengan format conventional commit dan mendeskripsikan perubahan dengan baik.

**Test Evidence Check:**
- MR description mencantumkan hasil test: Ya
- Test command/status/scope jelas: Ya (102/102 scenarios passed, 102/102 TC IDs validated)
- Hasil test tampak diperbarui setelah update code: Ya
- Format evidence: Screenshot/Image dan Text mention

**Impacted Scenario Check:**
- Scenario/project terdampak yang terdeteksi: API.KMS.001–102 (Knowledge Authoring, Review, Upload, Supporting)
- Test yang seharusnya dicantumkan: Sudah tercakup dalam bukti eksekusi lokal yang dilampirkan.

---

### 🔴 BLOCKER

> **Status:** 13 code findings

<details>
<summary><b>[SECURITY] SQL Injection via String Concatenation</b> - `KmsKnowledgeAuthoringSteps.java:365`, `KmsKnowledgeReviewSteps.java:540`, `KmsKnowledgeSupportingSteps.java:582`</summary>

**Masalah:**
Penggunaan string concatenation untuk query SQL (`DELETE FROM ... WHERE id = '...'`) melanggar aturan R26. Meskipun `id` divalidasi sebagai UUID via regex, aturan secara eksplisit menyatakan validasi UUID saja tidak cukup dan parameterized query wajib digunakan.

**Dampak:**
- Pelanggaran standar keamanan (R26 BLOCKER).
- Risiko inkonsistensi jika validasi regex dilemahkan di masa depan.

**Code Saat Ini:**
```java
String escaped = id.replace("'", "''");
DatabaseManager.executeUpdate("DELETE FROM kms_review_logs WHERE knowledge_id = '" + escaped + "'");
```

**Cara Fix:**
Gunakan parameterized query atau ORM query builder yang melakukan auto-escape. Jika `DatabaseManager` tidak mendukung parameterized query, gunakan method escape yang aman dari framework.

**Code Rekomendasi:**
```java
// Gunakan parameterized query jika DatabaseManager mendukungnya
DatabaseManager.executeUpdate("DELETE FROM kms_review_logs WHERE knowledge_id = ?", id);
```

**Referensi:**
- Review Policy R26: SQL Injection Prevention in Test Helpers

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:365`

**Evidence:** <code>&quot;DELETE FROM kms_review_logs WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:366`

**Evidence:** <code>&quot;DELETE FROM kms_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:367`

**Evidence:** <code>&quot;DELETE FROM dwh_kms_knowledge_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:368`

**Evidence:** <code>&quot;DELETE FROM kms_knowledge WHERE id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:540`

**Evidence:** <code>&quot;DELETE FROM kms_review_logs WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:541`

**Evidence:** <code>&quot;DELETE FROM kms_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:542`

**Evidence:** <code>&quot;DELETE FROM dwh_kms_knowledge_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:543`

**Evidence:** <code>&quot;DELETE FROM kms_knowledge WHERE id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:582`

**Evidence:** <code>&quot;DELETE FROM kms_review_logs WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:583`

**Evidence:** <code>&quot;DELETE FROM kms_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:584`

**Evidence:** <code>&quot;DELETE FROM dwh_kms_knowledge_views WHERE knowledge_id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

<details>
<summary>[R26] Dynamic SQL reaches a query execution sink</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:585`

**Evidence:** <code>&quot;DELETE FROM kms_knowledge WHERE id = &#x27;&quot; + escaped + &quot;&#x27;&quot;</code>

Interpolated or concatenated SQL can execute input as SQL syntax

</details>

### 🟡 WARNING

> **Status:** 3 code findings

<details>
<summary><b>[CODE-QUALITY] Inconsistent requireLastObject Status Check</b> - `KmsKnowledgeAuthoringSteps.java:558`</summary>

**Masalah:**
Method `requireLastObject` di `KmsKnowledgeAuthoringSteps` tidak memvalidasi status code response. Ini berbeda dengan implementasi di `KmsKnowledgeReviewSteps` (L729) dan `KmsKnowledgeSupportingSteps` (L777) yang melempar `AssertionError` jika status bukan 200.

**Dampak:**
- Response error (misal 400/500) akan tetap dipaksa parse sebagai JSON.
- Menyebabkan assertion failure yang membingungkan di langkah selanjutnya karena field bisnis tidak ada di error response.

**Code Saat Ini:**
```java
private JsonObject requireLastObject(String action) {
    Response response = apiClient.getLastResponse();
    if (response == null) {
        throw new AssertionError("Failed to " + action + ": no response");
    }
    try {
        return JsonParser.parseString(response.asString()).getAsJsonObject();
    // ...
```

**Cara Fix:**
Samakan implementasi dengan step class lainnya dengan menambahkan validasi status code sebelum parsing JSON.

**Code Rekomendasi:**
```java
private JsonObject requireLastObject(String action) {
    Response response = apiClient.getLastResponse();
    if (response == null) {
        throw new AssertionError("Failed to " + action + ": no response");
    }
    if (response.statusCode() != 200) {
        throw new AssertionError("Failed to " + action + ": " + describeLastResponse());
    }
    try {
        return JsonParser.parseString(response.asString()).getAsJsonObject();
    // ...
```

</details>

<details>
<summary>[R10-URL] Hardcoded URL detected</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:66`

**Evidence:** <code>URL: https://www.youtube.com/watch?v=8MunIomhnUo</code>

URLs should come from centralized config (environment variables, config files) to support multiple environments (dev/staging/prod)

</details>

<details>
<summary>[R10-URL] Hardcoded URL detected</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:103`

**Evidence:** <code>URL: https://vimeo.com/123456789</code>

URLs should come from centralized config (environment variables, config files) to support multiple environments (dev/staging/prod)

</details>

### 🟢 SUGGESTION

> **Status:** 113 code findings

<details>
<summary><b>[CODE-QUALITY] No-op encode Method</b> - `KmsKnowledgeAuthoringSteps.java:538`</summary>

**Saran:**
Method `encode(String value)` hanya mengembalikan nilai input tanpa modifikasi (no-op). Komentar menjelaskan alasannya (menghindari double encoding karena request layer sudah menanganinya), namun method ini tetap menambah cognitive load dan pemanggilan yang tidak perlu.

**Current:**
```java
private String encode(String value) {
    // The request layer already handles URL encoding; pre-encoding here causes %25xx double encoding.
    return value;
}
```

**Recommended:**
Hapus method `encode` dan panggil nilai string langsung di pemanggilan (misal `checkTitlePath() + "?title=" + title`), atau beri nama yang lebih deskriptif jika memang ditujukan sebagai placeholder untuk ekstensi masa depan.

**Benefit:** Mengurangi boilerplate dan meningkatkan keterbacaan kode.

</details>

<details>
<summary><b>[BDD-PATTERN] Abstraksi Step Request</b> - `my-knowledge-list.feature:47`</summary>

**Masalah:**
Scenario API.KMS.048 menggunakan raw HTTP step (`client send a "GET" request to...`) yang melanggar pola abstraksi BDD di file yang sama. Scenario lain di file ini menggunakan custom step seperti `client retrieves my knowledge with...`.

**Dampak:**
- Inkonsistensi pola Gherkin dalam satu feature file.
- URL dan query parameter terekspos di layer feature, mengurangi keterbacaan bisnis.

**Saran:**
Buat atau gunakan custom step definition yang menerima parameter `sort_by` untuk menjaga konsistensi dengan scenario API.KMS.045 dan API.KMS.046.

**Code Rekomendasi:**
```gherkin
When client retrieves my knowledge with sort_by "updated_at"
```

</details>

<details>
<summary><b>[TESTING] Asersi URL Upload Terlalu Lemah</b> - `upload-cover.feature:11`, `upload-document.feature:11-12`</summary>

**Masalah:**
Asersi pada response URL upload hanya memverifikasi keberadaan string `"https://"`. Ini tidak membuktikan bahwa file yang diupload diproses dengan benar atau disimpan dengan ekstensi yang sesuai.

**Dampak:**
- Test bisa lulus (false positive) jika backend mengembalikan URL valid tapi file gagal diproses/dikonversi.
- Tidak memvalidasi integritas path object storage.

**Saran:**
Verifikasi ekstensi file atau nama file di dalam URL (misal: `.jpg`, `.pdf`), atau buat custom step untuk memvalidasi struktur URL object storage secara lebih komprehensif.

**Code Rekomendasi:**
```gherkin
# Untuk cover image
And the response body with path "url" should contain with ".jpg"

# Untuk document
And the response body with path "pdf_url" should contain with ".pdf"
```

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleForNewTitle&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:67`

**Evidence:** <code>public void clientChecksKnowledgeTitleForNewTitle() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientFindsExistingKnowledgeTitleForTitleCheck&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:74`

**Evidence:** <code>public void clientFindsExistingKnowledgeTitleForTitleCheck() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleForCreatedExistingTitle&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:106`

**Evidence:** <code>public void clientChecksKnowledgeTitleForCreatedExistingTitle() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleForCreatedExistingTitleInDifferentCasing&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:111`

**Evidence:** <code>public void clientChecksKnowledgeTitleForCreatedExistingTitleInDifferentCasing() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleForCreatedExistingTitleWithSpaces&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:117`

**Evidence:** <code>public void clientChecksKnowledgeTitleForCreatedExistingTitleWithSpaces() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleForCreatedExistingTitleExcludingItsOwnId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:123`

**Evidence:** <code>public void clientChecksKnowledgeTitleForCreatedExistingTitleExcludingItsOwnId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleWithoutTitleParameter&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:133`

**Evidence:** <code>public void clientChecksKnowledgeTitleWithoutTitleParameter() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleWithEmptyTitle&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:138`

**Evidence:** <code>public void clientChecksKnowledgeTitleWithEmptyTitle() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientChecksKnowledgeTitleWithLongTitle&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:143`

**Evidence:** <code>public void clientChecksKnowledgeTitleWithLongTitle() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesKnowledgeTitleIsAvailable&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:148`

**Evidence:** <code>public void clientVerifiesKnowledgeTitleIsAvailable() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesKnowledgeTitleIsUnavailable&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:153`

**Evidence:** <code>public void clientVerifiesKnowledgeTitleIsUnavailable() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesKnowledgeDraftWithTitleOnly&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:160`

**Evidence:** <code>public void clientCreatesKnowledgeDraftWithTitleOnly() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesKnowledgeDraftWithAllOptionalFields&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:171`

**Evidence:** <code>public void clientCreatesKnowledgeDraftWithAllOptionalFields() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientUpdatesCreatedKnowledgeDraftWithValidData&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:182`

**Evidence:** <code>public void clientUpdatesCreatedKnowledgeDraftWithValidData() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesCreatedKnowledgeDraftDetailReflectsUpdate&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:197`

**Evidence:** <code>public void clientVerifiesCreatedKnowledgeDraftDetailReflectsUpdate() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSendsKnowledgeDraftWithPayloadVariant&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:222`

**Evidence:** <code>public void clientSendsKnowledgeDraftWithPayloadVariant(String variant) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsValidDocumentKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:234`

**Evidence:** <code>public void clientSubmitsValidDocumentKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsValidVideoKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:239`

**Evidence:** <code>public void clientSubmitsValidVideoKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsCreatedKnowledgeDraftForReview&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:244`

**Evidence:** <code>public void clientSubmitsCreatedKnowledgeDraftForReview() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsValidDocumentKnowledgeWithKeywordCount&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:261`

**Evidence:** <code>public void clientSubmitsValidDocumentKnowledgeWithKeywordCount(int keywordCount) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSendsKnowledgeSubmissionWithPayloadVariant&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:271`

**Evidence:** <code>public void clientSendsKnowledgeSubmissionWithPayloadVariant(String variant) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesKnowledgeResponseStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:281`

**Evidence:** <code>public void clientVerifiesKnowledgeResponseStatus(String expected) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesKnowledgeResponseIdMatchesCreatedDraft&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:293`

**Evidence:** <code>public void clientVerifiesKnowledgeResponseIdMatchesCreatedDraft() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesKnowledgeResponseHasId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:304`

**Evidence:** <code>public void clientVerifiesKnowledgeResponseHasId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCleansUpCreatedKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:316`

**Evidence:** <code>public void clientCleansUpCreatedKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;cleanupCreatedKnowledgeAfterScenario&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeAuthoringSteps.java:323`

**Evidence:** <code>public void cleanupCreatedKnowledgeAfterScenario() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesAndSubmitsReviewableKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:86`

**Evidence:** <code>public void clientCreatesAndSubmitsReviewableKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesPreparedKnowledgeHistoryAsAsn&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:100`

**Evidence:** <code>public void clientRetrievesPreparedKnowledgeHistoryAsAsn() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesMyKnowledgeHistoryContainsSubmissionAction&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:109`

**Evidence:** <code>public void clientVerifiesMyKnowledgeHistoryContainsSubmissionAction() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesKnowledgeDraftAsCoe&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:135`

**Evidence:** <code>public void clientCreatesKnowledgeDraftAsCoe() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesCoeDraftHistoryAsAsn&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:145`

**Evidence:** <code>public void clientRetrievesCoeDraftHistoryAsAsn() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewerIdentitiesAreMasked&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:154`

**Evidence:** <code>public void clientVerifiesReviewerIdentitiesAreMasked() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesHistoryForNonexistentKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:182`

**Evidence:** <code>public void clientRetrievesHistoryForNonexistentKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesReviewSubmissionsWithDefaultParameters&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:191`

**Evidence:** <code>public void clientRetrievesReviewSubmissionsWithDefaultParameters() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesReviewSubmissionsWithPage1Size10&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:197`

**Evidence:** <code>public void clientRetrievesReviewSubmissionsWithPage1Size10() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientFiltersReviewSubmissionsByStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:204`

**Evidence:** <code>public void clientFiltersReviewSubmissionsByStatus(String status) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSearchesReviewSubmissionsWithMatchingKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:212`

**Evidence:** <code>public void clientSearchesReviewSubmissionsWithMatchingKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesReviewSubmissionsWithPageSize&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:228`

**Evidence:** <code>public void clientRetrievesReviewSubmissionsWithPageSize(int pageSize) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryReviewSubmissionHasStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:235`

**Evidence:** <code>public void clientVerifiesEveryReviewSubmissionHasStatus(String status) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryReviewSubmissionMatchesSearchKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:250`

**Evidence:** <code>public void clientVerifiesEveryReviewSubmissionMatchesSearchKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewSubmissionPagination&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:266`

**Evidence:** <code>public void clientVerifiesReviewSubmissionPagination(int page, int size) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCollectsReviewSubmissionId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:282`

**Evidence:** <code>public void clientCollectsReviewSubmissionId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesCollectedReviewSubmissionDetail&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:296`

**Evidence:** <code>public void clientRetrievesCollectedReviewSubmissionDetail() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewSubmissionDetailHasRequiredFields&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:304`

**Evidence:** <code>public void clientVerifiesReviewSubmissionDetailHasRequiredFields() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesPreparedSubmissionReviewDetailAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:337`

**Evidence:** <code>public void clientRetrievesPreparedSubmissionReviewDetailAs(String role) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesReviewSubmissionDetailForNonexistentId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:346`

**Evidence:** <code>public void clientRetrievesReviewSubmissionDetailForNonexistentId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsApproveActionAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:355`

**Evidence:** <code>public void clientSubmitsApproveActionAs(String role) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsApproveActionOnNonexistentSubmissionAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:364`

**Evidence:** <code>public void clientSubmitsApproveActionOnNonexistentSubmissionAs(String role) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsRejectActionAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:372`

**Evidence:** <code>public void clientSubmitsRejectActionAs(String role, String variant) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSubmitsRequestRevisionActionAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:377`

**Evidence:** <code>public void clientSubmitsRequestRevisionActionAs(String role, String variant) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewActionStatusIs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:391`

**Evidence:** <code>public void clientVerifiesReviewActionStatusIs(String expected) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewActionNotesMatch&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:403`

**Evidence:** <code>public void clientVerifiesReviewActionNotesMatch() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesPreparedSubmissionStatusAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:415`

**Evidence:** <code>public void clientVerifiesPreparedSubmissionStatusAs(String role, String expected) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesPreparedSubmissionReviewHistoryAs&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:433`

**Evidence:** <code>public void clientRetrievesPreparedSubmissionReviewHistoryAs(String role) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewHistoryContainsSubmissionAction&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:442`

**Evidence:** <code>public void clientVerifiesReviewHistoryContainsSubmissionAction() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesReviewHistoryExposesReviewerIdentities&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:464`

**Evidence:** <code>public void clientVerifiesReviewHistoryExposesReviewerIdentities() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesReviewHistoryForNonexistentSubmission&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:487`

**Evidence:** <code>public void clientRetrievesReviewHistoryForNonexistentSubmission() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCleansUpReviewTestData&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:496`

**Evidence:** <code>public void clientCleansUpReviewTestData() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;cleanupCreatedKnowledgeAfterScenario&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeReviewSteps.java:501`

**Evidence:** <code>public void cleanupCreatedKnowledgeAfterScenario() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientValidatesSupportedYouTubeVideoUrl&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:90`

**Evidence:** <code>public void clientValidatesSupportedYouTubeVideoUrl() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientValidatesSupportedGoogleDriveVideoUrl&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:96`

**Evidence:** <code>public void clientValidatesSupportedGoogleDriveVideoUrl() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientValidatesUnsupportedVideoUrl&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:102`

**Evidence:** <code>public void clientValidatesUnsupportedVideoUrl() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientValidatesMalformedVideoUrl&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:107`

**Evidence:** <code>public void clientValidatesMalformedVideoUrl() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientValidatesVideoRequestWithoutUrl&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:112`

**Evidence:** <code>public void clientValidatesVideoRequestWithoutUrl() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesVideoUrlIsAccepted&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:118`

**Evidence:** <code>public void clientVerifiesVideoUrlIsAccepted() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesPriorityProgramMasterList&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:133`

**Evidence:** <code>public void clientRetrievesPriorityProgramMasterList() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSearchesPriorityProgramsWithMatchingKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:139`

**Evidence:** <code>public void clientSearchesPriorityProgramsWithMatchingKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryPriorityProgramMatchesSearchKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:154`

**Evidence:** <code>public void clientVerifiesEveryPriorityProgramMatchesSearchKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSearchesPriorityProgramsWithUnmatchedKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:169`

**Evidence:** <code>public void clientSearchesPriorityProgramsWithUnmatchedKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesTechnicalSubstanceMasterList&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:178`

**Evidence:** <code>public void clientRetrievesTechnicalSubstanceMasterList() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCollectsTechnicalSubstanceInstansiId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:184`

**Evidence:** <code>public void clientCollectsTechnicalSubstanceInstansiId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientFiltersTechnicalSubstancesByInstansiId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:197`

**Evidence:** <code>public void clientFiltersTechnicalSubstancesByInstansiId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryTechnicalSubstanceBelongsToInstansi&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:205`

**Evidence:** <code>public void clientVerifiesEveryTechnicalSubstanceBelongsToInstansi() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSearchesTechnicalSubstancesWithMatchingKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:221`

**Evidence:** <code>public void clientSearchesTechnicalSubstancesWithMatchingKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryTechnicalSubstanceMatchesSearchKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:240`

**Evidence:** <code>public void clientVerifiesEveryTechnicalSubstanceMatchesSearchKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientFiltersTechnicalSubstancesByInstansiIdAndKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:248`

**Evidence:** <code>public void clientFiltersTechnicalSubstancesByInstansiIdAndKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryTechnicalSubstanceMatchesBothFilters&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:257`

**Evidence:** <code>public void clientVerifiesEveryTechnicalSubstanceMatchesBothFilters() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesMyKnowledgeWithDefaultParameters&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:277`

**Evidence:** <code>public void clientRetrievesMyKnowledgeWithDefaultParameters() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesMyKnowledgeWithPage1Size10&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:283`

**Evidence:** <code>public void clientRetrievesMyKnowledgeWithPage1Size10() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientSearchesMyKnowledgeWithMatchingKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:290`

**Evidence:** <code>public void clientSearchesMyKnowledgeWithMatchingKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryMyKnowledgeMatchesSearchKeyword&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:305`

**Evidence:** <code>public void clientVerifiesEveryMyKnowledgeMatchesSearchKeyword() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientFiltersMyKnowledgeByStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:320`

**Evidence:** <code>public void clientFiltersMyKnowledgeByStatus(String status) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesEveryMyKnowledgeHasStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:328`

**Evidence:** <code>public void clientVerifiesEveryMyKnowledgeHasStatus(String status) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesMyKnowledgeWithPage&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:343`

**Evidence:** <code>public void clientRetrievesMyKnowledgeWithPage(int page) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesMyKnowledgeWithPageSize&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:350`

**Evidence:** <code>public void clientRetrievesMyKnowledgeWithPageSize(int pageSize) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesMyKnowledgeWithSortBy&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:357`

**Evidence:** <code>public void clientRetrievesMyKnowledgeWithSortBy(String sortBy) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesMyKnowledgePagination&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:365`

**Evidence:** <code>public void clientVerifiesMyKnowledgePagination(int page, int size) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesDraftForDeletion&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:381`

**Evidence:** <code>public void clientCreatesDraftForDeletion() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientDeletesCreatedDraftKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:392`

**Evidence:** <code>public void clientDeletesCreatedDraftKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesDeletedKnowledgeDetailNotFound&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:400`

**Evidence:** <code>public void clientVerifiesDeletedKnowledgeDetailNotFound() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesAndSubmitsKnowledgeForDeletion&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:412`

**Evidence:** <code>public void clientCreatesAndSubmitsKnowledgeForDeletion() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientAttemptsToDeleteSubmittedKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:425`

**Evidence:** <code>public void clientAttemptsToDeleteSubmittedKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesSubmittedKnowledgeStillExists&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:433`

**Evidence:** <code>public void clientVerifiesSubmittedKnowledgeStillExists() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCreatesAnotherUserKnowledgeDraft&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:447`

**Evidence:** <code>public void clientCreatesAnotherUserKnowledgeDraft() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientAttemptsToDeleteAnotherUserKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:460`

**Evidence:** <code>public void clientAttemptsToDeleteAnotherUserKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientAttemptsToDeleteNonexistentKnowledge&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:468`

**Evidence:** <code>public void clientAttemptsToDeleteNonexistentKnowledge() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCollectsOwnKnowledgeId&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:477`

**Evidence:** <code>public void clientCollectsOwnKnowledgeId() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesOwnKnowledgeDetail&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:491`

**Evidence:** <code>public void clientRetrievesOwnKnowledgeDetail() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesOwnKnowledgeDetailHasRequiredFields&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:499`

**Evidence:** <code>public void clientVerifiesOwnKnowledgeDetailHasRequiredFields() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesAnotherUserKnowledgeDetail&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:521`

**Evidence:** <code>public void clientRetrievesAnotherUserKnowledgeDetail() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesNonexistentKnowledgeDetail&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:529`

**Evidence:** <code>public void clientRetrievesNonexistentKnowledgeDetail() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientCleansUpSupportingKnowledgeTestData&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:538`

**Evidence:** <code>public void clientCleansUpSupportingKnowledgeTestData() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;cleanupCreatedKnowledgeAfterScenario&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeSupportingSteps.java:543`

**Evidence:** <code>public void cleanupCreatedKnowledgeAfterScenario() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientUploadsCoverImage&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:37`

**Evidence:** <code>public void clientUploadsCoverImage(String fileName) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientUploadsCoverImageWithoutFile&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:43`

**Evidence:** <code>public void clientUploadsCoverImageWithoutFile() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientUploadsDocument&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:49`

**Evidence:** <code>public void clientUploadsDocument(String fileName) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientUploadsDocumentWithoutFile&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:55`

**Evidence:** <code>public void clientUploadsDocumentWithoutFile() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesUploadedPptxConvertedToPdf&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:61`

**Evidence:** <code>public void clientVerifiesUploadedPptxConvertedToPdf() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientRetrievesCoeContributorStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:78`

**Evidence:** <code>public void clientRetrievesCoeContributorStatus() {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

<details>
<summary>[R9] Public method &#x27;clientVerifiesCoeContributorStatus&#x27; missing @Step annotation</summary>

`src/main/java/inadigital/api/steps/inagov/KmsKnowledgeUploadSteps.java:84`

**Evidence:** <code>public void clientVerifiesCoeContributorStatus(String expected) {</code>

Public methods in Steps classes should have @Step annotation for better test reporting and traceability

</details>

### Final Recommendation

**Status:** NEEDS CHANGES

**Reasoning:** See the verified code findings above. MR title advice is metadata and excluded from code finding counts.



> ♻️ 7 thread dari review sebelumnya dipertahankan, komentar inline hanya untuk baris yang berubah sejak review terakhir; temuan lain ada di ringkasan ini.

<!-- ai-review-sha:d0fefb9315ccad3098897fa32cb1f218e3d792f6 -->