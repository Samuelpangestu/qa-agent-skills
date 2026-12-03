---
id: QA-SEC-001
title: "Input Validation Standards"
category: security-privacy
severity: BLOCKER
domains: api, web, mobile
public: true
last_updated: 2026-12-04
source: OWASP Top 10, QA-GEN-002 security testing matrix
---

# QA-SEC-001: Input Validation Standards

## Deskripsi

Semua input dari user harus divalidasi dan disanitasi untuk mencegah injection attacks (SQL injection, XSS, command injection) dan memastikan data integrity. Rule ini berlaku untuk semua endpoint API, form web, dan input mobile.

## Kapan Berlaku

- Saat menerima input dari user (form, API request, query parameters)
- Saat memproses data dari external sources (file upload, third-party API)
- Saat menyimpan data ke database
- Saat menampilkan data kembali ke user

## Cara Patuh

### 1. Server-Side Validation (WAJIB)

**WAJIB:** Validasi semua input di server-side, jangan hanya mengandalkan client-side validation.

**❌ SALAH:**
```javascript
// Hanya validasi di client-side
const validateEmail = (email) => {
  return email.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/);
};

// API endpoint tanpa validasi
app.post('/api/users', (req, res) => {
  const { email } = req.body;
  db.query(`INSERT INTO users (email) VALUES ('${email}')`);
});
```

**✅ BENAR:**
```javascript
// Validasi di server-side
const validateEmail = (email) => {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!regex.test(email)) {
    throw new ValidationError('Invalid email format');
  }
  return email.toLowerCase().trim();
};

// API endpoint dengan validasi + parameterized query
app.post('/api/users', (req, res) => {
  try {
    const email = validateEmail(req.body.email);
    db.query('INSERT INTO users (email) VALUES (?)', [email]);
    res.status(201).json({ success: true });
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});
```

### 2. Parameterized Queries (WAJIB untuk Database)

**WAJIB:** Gunakan parameterized queries atau prepared statements untuk semua database operations. Jangan pernah concatenate user input ke SQL query.

**❌ SALAH:**
```python
# SQL Injection vulnerable
def get_user(username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return db.execute(query)
```

**✅ BENAR:**
```python
# Parameterized query
def get_user(username):
    query = "SELECT * FROM users WHERE username = ?"
    return db.execute(query, (username,))
```

### 3. Input Sanitization (WAJIB untuk HTML Output)

**WAJIB:** Sanitasi semua input sebelum ditampilkan di HTML untuk mencegah XSS attacks.

**❌ SALAH:**
```javascript
// XSS vulnerable
app.get('/profile', (req, res) => {
  const username = req.query.username;
  res.send(`<h1>Welcome, ${username}</h1>`);
});
```

**✅ BENAR:**
```javascript
// Sanitized output
const escapeHtml = (str) => {
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
};

app.get('/profile', (req, res) => {
  const username = escapeHtml(req.query.username);
  res.send(`<h1>Welcome, ${username}</h1>`);
});
```

### 4. Whitelist Validation (RECOMMENDED)

**RECOMMENDED:** Gunakan whitelist validation (hanya terima input yang diketahui valid) daripada blacklist validation (menolak input yang diketahui invalid).

**❌ KURANG AMAN:**
```javascript
// Blacklist - bisa di-bypass
const sanitizeInput = (input) => {
  return input.replace(/<script>/g, '');
};
```

**✅ LEBIH AMAN:**
```javascript
// Whitelist - hanya terima karakter yang diizinkan
const sanitizeInput = (input) => {
  return input.replace(/[^a-zA-Z0-9@._-]/g, '');
};
```

### 5. Type Validation (WAJIB)

**WAJIB:** Validasi tipe data untuk semua input. Jangan asumsikan input selalu string.

**❌ SALAH:**
```javascript
app.post('/api/products', (req, res) => {
  const { price, quantity } = req.body;
  // Tidak ada validasi tipe
  const total = price * quantity;
});
```

**✅ BENAR:**
```javascript
app.post('/api/products', (req, res) => {
  const { price, quantity } = req.body;
  
  if (typeof price !== 'number' || price < 0) {
    return res.status(400).json({ error: 'Invalid price' });
  }
  if (!Number.isInteger(quantity) || quantity < 0) {
    return res.status(400).json({ error: 'Invalid quantity' });
  }
  
  const total = price * quantity;
  res.json({ total });
});
```

### 6. Length Validation (WAJIB)

**WAJIB:** Validasi panjang input untuk mencegah buffer overflow dan DoS attacks.

**Contoh:**
```javascript
const validateUsername = (username) => {
  if (username.length < 3 || username.length > 50) {
    throw new ValidationError('Username must be 3-50 characters');
  }
  return username;
};
```

## Severity

- **BLOCKER:** SQL injection, XSS, command injection vulnerabilities
- **WARNING:** Missing type validation, missing length validation
- **INFO:** Using blacklist instead of whitelist validation

## Referensi

- [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [QA-GEN-002: Test Case Development Standards](../qa-generation/test-case-standards.md)
