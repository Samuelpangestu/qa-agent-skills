---
id: QA-FE-003
title: "Accessibility Standards"
category: frontend-stack
severity: WARNING
domains: web
public: true
last_updated: 2026-12-04
source: WCAG 2.1 guidelines, web-test-core review prompts
---

# QA-FE-003: Accessibility Standards

## Deskripsi

Standar accessibility untuk memastikan aplikasi web dapat digunakan oleh semua orang, termasuk pengguna dengan disabilitas. Rule ini mencakup ARIA labels, keyboard navigation, color contrast, dan semantic HTML.

## Kapan Berlaku

- Saat membuat komponen UI baru
- Saat mengimplementasi form dan interactive elements
- Saat review accessibility compliance
- Saat testing dengan screen readers

## Cara Patuh

### 1. Semantic HTML (WAJIB)

**WAJIB:** Gunakan semantic HTML elements untuk structure dan meaning.

**❌ SALAH:**
```html
<!-- Non-semantic HTML -->
<div class="header">
  <div class="nav">
    <div class="link" onclick="navigate()">Home</div>
    <div class="link" onclick="navigate()">About</div>
  </div>
</div>

<div class="button" onclick="submit()">Submit</div>
```

**✅ BENAR:**
```html
<!-- Semantic HTML -->
<header>
  <nav>
    <a href="/">Home</a>
    <a href="/about">About</a>
  </nav>
</header>

<button type="submit">Submit</button>
```

### 2. ARIA Labels (WAJIB untuk Interactive Elements)

**WAJIB:** Tambahkan ARIA labels untuk interactive elements yang tidak memiliki visible text.

**❌ SALAH:**
```html
<!-- Icon button without label -->
<button>
  <i class="icon-close"></i>
</button>

<!-- Image without alt text -->
<img src="product.jpg" />

<!-- Custom input without label -->
<div class="custom-input">
  <input type="text" />
</div>
```

**✅ BENAR:**
```html
<!-- Icon button with aria-label -->
<button aria-label="Close dialog">
  <i class="icon-close"></i>
</button>

<!-- Image with alt text -->
<img src="product.jpg" alt="Product name and description" />

<!-- Input with label -->
<div class="custom-input">
  <label for="username">Username</label>
  <input type="text" id="username" name="username" />
</div>
```

### 3. Keyboard Navigation (WAJIB)

**WAJIB:** Pastikan semua interactive elements dapat diakses dengan keyboard.

**❌ SALAH:**
```javascript
// Click-only handler
<div onClick={handleClick} className="button">
  Click me
</div>

// Custom focus management
<div tabIndex={0} onKeyDown={handleKeyDown}>
  Custom element
</div>
```

**✅ BENAR:**
```javascript
// Keyboard-accessible button
<button onClick={handleClick} onKeyDown={handleKeyDown}>
  Click me
</button>

// Proper focus management
function CustomButton({ onClick, children }) {
  const handleKeyDown = (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      onClick(e);
    }
  };
  
  return (
    <div
      role="button"
      tabIndex={0}
      onClick={onClick}
      onKeyDown={handleKeyDown}
      className="button"
    >
      {children}
    </div>
  );
}
```

### 4. Color Contrast (WAJIB)

**WAJIB:** Pastikan color contrast ratio minimal 4.5:1 untuk normal text, 3:1 untuk large text.

**❌ SALAH:**
```css
/* Low contrast - fails WCAG AA */
.text {
  color: #999999;
  background-color: #ffffff;
}

.light-text {
  color: #cccccc;
  background-color: #eeeeee;
}
```

**✅ BENAR:**
```css
/* Good contrast - passes WCAG AA */
.text {
  color: #333333;
  background-color: #ffffff;
}

/* For decorative elements, use aria-hidden */
.decorative {
  color: #cccccc;
  background-color: #eeeeee;
}
```

### 5. Focus Indicators (WAJIB)

**WAJIB:** Pastikan focus indicators visible untuk keyboard navigation.

**❌ SALAH:**
```css
/* Remove focus outline */
*:focus {
  outline: none;
}

button:focus {
  outline: 0;
}
```

**✅ BENAR:**
```css
/* Visible focus indicators */
button:focus {
  outline: 2px solid #0066cc;
  outline-offset: 2px;
}

a:focus {
  outline: 2px solid #0066cc;
  outline-offset: 2px;
}

/* Custom focus styles */
.custom-button:focus {
  box-shadow: 0 0 0 3px rgba(0, 102, 204, 0.5);
}
```

### 6. Form Accessibility (WAJIB)

**WAJIB:** Form harus memiliki labels, error messages, dan proper ARIA attributes.

**❌ SALAH:**
```html
<!-- Form without labels -->
<form>
  <input type="text" placeholder="Name" />
  <input type="email" placeholder="Email" />
  <button>Submit</button>
</form>

<!-- Error message without ARIA -->
<div class="error">Invalid email</div>
<input type="email" />
```

**✅ BENAR:**
```html
<!-- Accessible form -->
<form>
  <div>
    <label for="name">Name</label>
    <input type="text" id="name" name="name" required />
  </div>
  
  <div>
    <label for="email">Email</label>
    <input
      type="email"
      id="email"
      name="email"
      required
      aria-describedby="email-error"
    />
    <div id="email-error" role="alert" class="error">
      Invalid email format
    </div>
  </div>
  
  <button type="submit">Submit</button>
</form>
```

## Severity

- **BLOCKER:** Missing ARIA labels for interactive elements, no keyboard navigation
- **WARNING:** Poor color contrast, missing focus indicators, non-semantic HTML
- **INFO:** Using accessibility testing tools, implementing ARIA best practices

## Referensi

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [ARIA Authoring Practices](https://www.w3.org/TR/wai-aria-practices-1.1/)
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [MDN Accessibility](https://developer.mozilla.org/en-US/docs/Web/Accessibility)
