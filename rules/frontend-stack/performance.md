---
id: QA-FE-004
title: "Performance Optimization Standards"
category: frontend-stack
severity: WARNING
domains: web
public: true
last_updated: 2026-12-04
source: Web performance best practices, Core Web Vitals
---

# QA-FE-004: Performance Optimization Standards

## Deskripsi

Standar optimasi performance frontend untuk memastikan aplikasi cepat, responsive, dan efisien. Rule ini mencakup code splitting, lazy loading, memoization, dan asset optimization.

## Kapan Berlaku

- Saat membuat komponen React/Vue/Angular
- Saat mengimplementasi routing dan navigation
- Saat loading images dan media
- Saat menggunakan heavy libraries
- Saat optimize bundle size

## Cara Patuh

### 1. Code Splitting (RECOMMENDED)

**RECOMMENDED:** Gunakan code splitting untuk memecah bundle menjadi chunks yang lebih kecil.

**❌ SALAH:**
```javascript
// Semua komponen dalam satu bundle besar
import HomePage from './pages/HomePage';
import DashboardPage from './pages/DashboardPage';
import SettingsPage from './pages/SettingsPage';

function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/dashboard" element={<DashboardPage />} />
      <Route path="/settings" element={<SettingsPage />} />
    </Routes>
  );
}
```

**✅ BENAR:**
```javascript
// Code splitting dengan React.lazy
import { lazy, Suspense } from 'react';

const HomePage = lazy(() => import('./pages/HomePage'));
const DashboardPage = lazy(() => import('./pages/DashboardPage'));
const SettingsPage = lazy(() => import('./pages/SettingsPage'));

function App() {
  return (
    <Suspense fallback={<Loading />}>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/settings" element={<SettingsPage />} />
      </Routes>
    </Suspense>
  );
}
```

### 2. Memoization (RECOMMENDED)

**RECOMMENDED:** Gunakan useMemo dan useCallback untuk prevent unnecessary re-renders.

**❌ SALAH:**
```javascript
function ProductList({ products, filter }) {
  // Computed setiap render
  const filteredProducts = products.filter(p => p.category === filter);
  
  // Function recreated setiap render
  const handleClick = (id) => {
    console.log('Clicked:', id);
  };
  
  return (
    <div>
      {filteredProducts.map(p => (
        <ProductItem key={p.id} product={p} onClick={handleClick} />
      ))}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
import { useMemo, useCallback } from 'react';

function ProductList({ products, filter }) {
  // Memoized computation
  const filteredProducts = useMemo(
    () => products.filter(p => p.category === filter),
    [products, filter]
  );
  
  // Memoized function
  const handleClick = useCallback((id) => {
    console.log('Clicked:', id);
  }, []);
  
  return (
    <div>
      {filteredProducts.map(p => (
        <ProductItem key={p.id} product={p} onClick={handleClick} />
      ))}
    </div>
  );
}
```

### 3. Image Optimization (BLOCKER)

**BLOCKER:** Optimize images untuk web (format, size, lazy loading).

**❌ SALAH:**
```html
<!-- Image besar tanpa optimization -->
<img src="hero-banner.png" alt="Hero" />

<!-- Tidak ada lazy loading -->
<img src="product-1.jpg" alt="Product 1" />
<img src="product-2.jpg" alt="Product 2" />
<img src="product-3.jpg" alt="Product 3" />
```

**✅ BENAR:**
```html
<!-- Optimized images -->
<img 
  src="hero-banner.webp" 
  srcset="hero-banner-400.webp 400w, hero-banner-800.webp 800w"
  sizes="(max-width: 600px) 400px, 800px"
  alt="Hero"
  loading="eager"
  width="800"
  height="400"
/>

<!-- Lazy loading untuk below-the-fold images -->
<img src="product-1.webp" alt="Product 1" loading="lazy" width="300" height="300" />
<img src="product-2.webp" alt="Product 2" loading="lazy" width="300" height="300" />
<img src="product-3.webp" alt="Product 3" loading="lazy" width="300" height="300" />
```

### 4. Virtual Scrolling (RECOMMENDED)

**RECOMMENDED:** Gunakan virtual scrolling untuk long lists (100+ items).

**❌ SALAH:**
```javascript
// Render semua 1000 items sekaligus
function ProductList({ products }) {
  return (
    <div>
      {products.map(p => (
        <ProductItem key={p.id} product={p} />
      ))}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// Virtual scrolling dengan react-window
import { FixedSizeList } from 'react-window';

function ProductList({ products }) {
  return (
    <FixedSizeList
      height={600}
      itemCount={products.length}
      itemSize={100}
      width="100%"
    >
      {({ index, style }) => (
        <div style={style}>
          <ProductItem product={products[index]} />
        </div>
      )}
    </FixedSizeList>
  );
}
```

### 5. Bundle Analysis (RECOMMENDED)

**RECOMMENDED:** Analyze bundle size secara berkala.

**✅ BENAR:**
```bash
# Install bundle analyzer
npm install --save-dev webpack-bundle-analyzer

# Add to webpack.config.js
const BundleAnalyzerPlugin = require('webpack-bundle-analyzer').BundleAnalyzerPlugin;

module.exports = {
  plugins: [
    new BundleAnalyzerPlugin({
      analyzerMode: 'static',
      reportFilename: 'bundle-report.html',
      openAnalyzer: false
    })
  ]
};

# Run analysis
npm run build
```

## Severity

- **BLOCKER:** Unoptimized images (>500KB), no lazy loading
- **WARNING:** No code splitting, no memoization, no virtual scrolling
- **INFO:** Bundle analysis, performance monitoring

## Referensi

- [React Code Splitting](https://reactjs.org/docs/code-splitting.html)
- [Web Performance Optimization](https://web.dev/performance/)
- [Core Web Vitals](https://web.dev/vitals/)
- [Image Optimization](https://web.dev/fast/#optimize-your-images)
