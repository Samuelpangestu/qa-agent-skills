---
id: CODE-QUAL-003
title: "Assertion Quality"
category: code-quality
severity: WARNING
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md
---

# CODE-QUAL-003: Assertion Quality

## Deskripsi

Assertion harus meaningful dan membuktikan bahwa test benar-benar memverifikasi behavior yang diharapkan. Hindari self-comparison, vacuous assertions, dan assertions yang tidak membuktikan apa-apa.

## Kapan Berlaku

- Saat menulis assertions di test code
- Saat review MR yang menambahkan assertions
- Saat refactoring assertions yang lemah

## Cara Patuh

### 1. Meaningful Assertions

**WAJIB:** Assertions harus membuktikan behavior yang spesifik.

```java
// ❌ SALAH - Self-comparison (tidak membuktikan apa-apa)
assertThat(response.getBody()).isEqualTo(response.getBody());
assertEquals(result, result);

// ❌ SALAH - Vacuous assertion (hanya cek object tidak null)
assertNotNull(response);
assertThat(user).isNotNull();

// ✅ BENAR - Meaningful assertion
assertThat(response.getStatusCode()).isEqualTo(200);
assertThat(response.getBody().getName()).isEqualTo("John");
assertThat(users).hasSize(5);
```

### 2. API Response Assertions

**WAJIB:** Verifikasi status code, body, dan schema.

```java
// ❌ SALAH - Hanya cek status code
assertEquals(200, response.getStatusCode());

// ❌ SALAH - Hanya cek body tidak null
assertNotNull(response.getBody());

// ✅ BENAR - Complete API assertion
// 1. Status code
assertEquals(200, response.getStatusCode());

// 2. Response body structure
assertNotNull(response.getBody());
assertThat(response.getBody().get("id")).isNotNull();
assertThat(response.getBody().get("name")).isEqualTo("John");

// 3. Schema validation (jika ada)
assertThat(response.getBody()).matchesJsonSchema(schema);
```

### 3. Web Element Assertions

**WAJIB:** Verifikasi element state dan content.

```java
// ❌ SALAH - Hanya cek element ada
assertTrue(element.isDisplayed());

// ❌ SALAH - Self-comparison
assertEquals(element.getText(), element.getText());

// ✅ BENAR - Meaningful web assertions
// 1. Element visibility
assertTrue(element.isDisplayed());

// 2. Element content
assertEquals("Welcome, John", element.getText());

// 3. Element state
assertTrue(button.isEnabled());
assertFalse(checkbox.isSelected());

// 4. CSS properties (jika relevan)
assertEquals("rgb(0, 0, 255)", element.getCssValue("color"));
```

### 4. Collection Assertions

**WAJIB:** Verifikasi size, content, dan order.

```java
// ❌ SALAH - Hanya cek collection tidak null
assertNotNull(users);

// ❌ SALAH - Vacuous assertion
assertTrue(users != null);

// ✅ BENAR - Meaningful collection assertions
// 1. Size
assertEquals(5, users.size());

// 2. Content
assertThat(users).extracting("name").contains("John", "Jane");

// 3. Order (jika relevan)
assertThat(users).extracting("name").containsExactly("Alice", "Bob", "Charlie");

// 4. Filtering
assertThat(users).filteredOn("role", "admin").hasSize(2);
```

### 5. Negative Assertions

**WAJIB:** Gunakan negative assertions untuk membuktikan absence.

```java
// ❌ SALAH - Weak negative assertion
assertFalse(users.contains(null));  // Tidak membuktikan apa-apa

// ✅ BENAR - Meaningful negative assertions
// 1. Absence of element
assertThat(users).doesNotContain(invalidUser);

// 2. Absence of property
assertThat(response.getBody()).doesNotContainKey("password");

// 3. Error message
assertThat(exception.getMessage()).contains("Invalid credentials");

// 4. Status code negative
assertThat(response.getStatusCode()).isNotEqualTo(200);
```

### 6. Schema Validation

**WAJIB:** Gunakan schema validation untuk API responses.

```java
// ❌ SALAH - Manual validation (verbose dan error-prone)
assertNotNull(response.getBody().get("id"));
assertNotNull(response.getBody().get("name"));
assertEquals("string", response.getBody().get("name").getClass().getSimpleName());

// ✅ BENAR - Schema validation
JsonSchema schema = JsonSchemaFactory.getInstance()
    .getSchema(schemaResource);
Set<ValidationMessage> errors = schema.validate(response.getBody());
assertTrue(errors.isEmpty(), "Schema validation failed: " + errors);

// Atau dengan library assertion
assertThat(response.getBody()).matchesJsonSchema(schema);
```

### 7. Async Assertions

**WAJIB:** Gunakan proper waiting untuk async operations.

```java
// ❌ SALAH - Thread.sleep (flaky)
Thread.sleep(5000);
assertEquals("completed", getStatus());

// ❌ SALAH - Polling manual (verbose)
for (int i = 0; i < 10; i++) {
    if (getStatus().equals("completed")) break;
    Thread.sleep(500);
}

// ✅ BENAR - Awaitility atau web-first assertions
// Awaitility (Java)
await().atMost(10, SECONDS)
    .until(() -> getStatus().equals("completed"));

// Playwright (web-first)
assertThat(page.locator(".status")).hasText("completed");
```

## Severity

| Violation | Severity |
|-----------|----------|
| Self-comparison assertions | WARNING |
| Vacuous assertions (hanya cek not null) | WARNING |
| Missing schema validation untuk API | SUGGESTION |
| Thread.sleep untuk async | WARNING |
| Manual polling | SUGGESTION |

## Referensi

- [R17: Self-comparison/Vacuous Assertions](r01-r21-review-policy.md#r17-self-comparisonvacuous-assertions)
- [R19: Snapshot vs Web-First Assertions](r01-r21-review-policy.md#r19-snapshot-vs-web-first-assertions)
- [R21: Schema Keywords](r01-r21-review-policy.md#r21-schema-keywords)
