---
id: CODE-QUAL-002
title: "DRY Principle (Don't Repeat Yourself)"
category: code-quality
severity: WARNING
domains: api, web, performance
public: true
last_updated: 2026-12-03
source: ai_mr_api_automation_prompt.md, ai_mr_web_automation_prompt.md
---

# CODE-QUAL-002: DRY Principle (Don't Repeat Yourself)

## Deskripsi

Kode yang sama tidak boleh diulang di banyak tempat. Jika ada logika yang digunakan berulang, ekstrak menjadi method, helper, atau utility function.

## Kapan Berlaku

- Saat menulis test code baru
- Saat review MR yang menambahkan duplikasi
- Saat refactoring untuk mengurangi duplikasi

## Cara Patuh

### 1. Step Definitions

**WAJIB:** Reuse step definitions yang sudah ada.

```gherkin
# ❌ SALAH - Duplikasi step
Scenario: User login with valid credentials
  Given user opens browser
  When user enters username "admin"
  And user enters password "secret"
  And user clicks login button
  Then user should see dashboard

Scenario: Admin login with valid credentials
  Given user opens browser  # DUPLIKAT
  When user enters username "superadmin"  # DUPLIKAT
  And user enters password "supersecret"  # DUPLIKAT
  And user clicks login button  # DUPLIKAT
  Then user should see dashboard  # DUPLIKAT

# ✅ BENAR - Parameterized steps
Scenario Outline: User login with valid credentials
  Given user opens browser
  When user login with username "<username>" and password "<password>"
  Then user should see "<dashboard>"

  Examples:
    | username    | password   | dashboard  |
    | admin       | secret     | dashboard  |
    | superadmin  | supersecret| dashboard  |
```

### 2. Helper Methods

**WAJIB:** Ekstrak logika berulang ke helper methods.

```java
// ❌ SALAH - Duplikasi di setiap test
@Test
public void testCreateUser() {
    User user = new User();
    user.setName("John");
    user.setEmail("john@example.com");
    user.setRole("admin");
    userRepository.save(user);
    // ... test logic
}

@Test
public void testUpdateUser() {
    User user = new User();  // DUPLIKAT
    user.setName("John");     // DUPLIKAT
    user.setEmail("john@example.com");  // DUPLIKAT
    user.setRole("admin");    // DUPLIKAT
    userRepository.save(user);  // DUPLIKAT
    // ... test logic
}

// ✅ BENAR - Helper method
private User createTestUser(String name, String email, String role) {
    User user = new User();
    user.setName(name);
    user.setEmail(email);
    user.setRole(role);
    return userRepository.save(user);
}

@Test
public void testCreateUser() {
    User user = createTestUser("John", "john@example.com", "admin");
    // ... test logic
}

@Test
public void testUpdateUser() {
    User user = createTestUser("John", "john@example.com", "admin");
    // ... test logic
}
```

### 3. Test Data

**WAJIB:** Gunakan data factory atau fixture untuk data yang berulang.

```java
// ❌ SALAH - Duplikasi data setup
@Test
public void testOrderWithDiscount() {
    Product product = new Product("Laptop", 1000.0);
    productRepository.save(product);
    
    Customer customer = new Customer("John", "john@example.com");
    customerRepository.save(customer);
    
    Order order = new Order(customer);
    order.addProduct(product, 1);
    // ... test logic
}

// ✅ BENAR - Data factory
class TestDataFactory {
    static Product createProduct(String name, double price) {
        Product product = new Product(name, price);
        return productRepository.save(product);
    }
    
    static Customer createCustomer(String name, String email) {
        Customer customer = new Customer(name, email);
        return customerRepository.save(customer);
    }
}

@Test
public void testOrderWithDiscount() {
    Product product = TestDataFactory.createProduct("Laptop", 1000.0);
    Customer customer = TestDataFactory.createCustomer("John", "john@example.com");
    Order order = new Order(customer);
    order.addProduct(product, 1);
    // ... test logic
}
```

### 4. Configuration

**WAJIB:** Centralize configuration values.

```java
// ❌ SALAH - Hardcoded values di banyak tempat
driver.manage().timeouts().implicitlyWait(30, TimeUnit.SECONDS);
driver.manage().timeouts().implicitlyWait(30, TimeUnit.SECONDS);

// ✅ BENAR - Centralized config
public class Config {
    public static final int IMPLICIT_WAIT = 30;
}

driver.manage().timeouts().implicitlyWait(Config.IMPLICIT_WAIT, TimeUnit.SECONDS);
```

## Severity

| Violation | Severity |
|-----------|----------|
| Duplikasi step definitions | WARNING |
| Duplikasi helper methods | WARNING |
| Duplikasi test data setup | SUGGESTION |
| Duplikasi configuration | WARNING |

## Referensi

- [R7/R9: DRY](r01-r21-review-policy.md#r7r9-dry)
- [CODE-QUAL-001: Centralized Configuration](centralized-config.md)
