---
id: QA-FE-005
title: "Frontend Security Standards"
category: frontend-stack
severity: BLOCKER
domains: web
public: true
last_updated: 2026-12-04
source: OWASP Top 10, frontend security best practices
---

# QA-FE-005: Frontend Security Standards

## Deskripsi

Standar keamanan untuk frontend aplikasi untuk mencegah common vulnerabilities seperti XSS, CSRF, dan data exposure. Rule ini mencakup input sanitization, secure storage, CSP headers, dan secure API communication.

## Kapan Berlaku

- Saat mengimplementasi form handling dan user input
- Saat menyimpan sensitive data di client-side
- Saat mengkonfigurasi Content Security Policy
- Saat melakukan API calls dengan authentication
- Saat menggunakan third-party libraries

## Cara Patuh

### 1. XSS Prevention (BLOCKER)

**BLOCKER:** Sanitize semua user input sebelum render ke DOM.

**❌ SALAH:**
```javascript
// Vulnerable to XSS
function Comment({ text }) {
  return <div dangerouslySetInnerHTML={{ __html: text }} />;
}

// Direct DOM manipulation
element.innerHTML = userInput;
```

**✅ BENAR:**
```javascript
// Safe rendering
function Comment({ text }) {
  return <div>{text}</div>;
}

// If HTML is needed, use a sanitizer
import DOMPurify from 'dompurify';

function Comment({ text }) {
  const cleanHtml = DOMPurify.sanitize(text);
  return <div dangerouslySetInnerHTML={{ __html: cleanHtml }} />;
}
```

### 2. Secure Token Storage (BLOCKER)

**BLOCKER:** Jangan store sensitive tokens di localStorage atau sessionStorage.

**❌ SALAH:**
```javascript
// Insecure storage
localStorage.setItem('authToken', token);
localStorage.setItem('apiKey', apiKey);
```

**✅ BENAR:**
```javascript
// Use httpOnly cookies (set by backend)
// Frontend cannot access httpOnly cookies

// If must use client-side storage, use sessionStorage for short-lived tokens
sessionStorage.setItem('tempToken', token);

// Clear on logout
function logout() {
  sessionStorage.clear();
  localStorage.clear();
}
```

### 3. Content Security Policy (RECOMMENDED)

**RECOMMENDED:** Implementasi CSP headers untuk prevent XSS dan code injection.

**Backend Configuration:**
```javascript
// Express.js example
app.use((req, res, next) => {
  res.setHeader(
    'Content-Security-Policy',
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:;"
  );
  next();
});
```

**Meta Tag (Fallback):**
```html
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'">
```

### 4. CSRF Protection (BLOCKER)

**BLOCKER:** Implementasi CSRF tokens untuk state-changing requests.

**❌ SALAH:**
```javascript
// No CSRF protection
fetch('/api/delete-account', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  }
});
```

**✅ BENAR:**
```javascript
// CSRF token from cookie
function getCsrfToken() {
  const match = document.cookie.match(/csrf_token=([^;]+)/);
  return match ? match[1] : null;
}

fetch('/api/delete-account', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-CSRF-Token': getCsrfToken()
  },
  credentials: 'include' // Include cookies
});
```

### 5. Secure API Communication (BLOCKER)

**BLOCKER:** Selalu gunakan HTTPS untuk API calls.

**❌ SALAH:**
```javascript
// Insecure HTTP
fetch('http://api.example.com/data');
```

**✅ BENAR:**
```javascript
// Secure HTTPS
fetch('https://api.example.com/data', {
  headers: {
    'Authorization': `Bearer ${token}`
  }
});
```

### 6. Dependency Security (RECOMMENDED)

**RECOMMENDED:** Regularly audit dependencies untuk known vulnerabilities.

**Tools:**
- `npm audit` - check for vulnerabilities
- `npm audit fix` - auto-fix vulnerabilities
- `snyk` - advanced dependency scanning
- `dependabot` - automated dependency updates

**Best Practices:**
- Lock dependencies with package-lock.json
- Use exact versions in production
- Regular security audits
- Update dependencies regularly

## Severity

- **BLOCKER:** XSS vulnerabilities, insecure token storage, missing CSRF protection, HTTP API calls
- **WARNING:** Missing CSP headers, unsecured dependencies
- **INFO:** Using security scanning tools, implementing advanced security measures

## Referensi

- [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [MDN Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP)
- [React Security Best Practices](https://reactjs.org/docs/security.html)
