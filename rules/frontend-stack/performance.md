---
id: QA-FE-004
title: "Performance Standards"
category: frontend-stack
severity: WARNING
domains: web
public: true
last_updated: 2026-12-04
source: React/Vue performance optimization, web-test-core review prompts
---

# QA-FE-004: Performance Standards

## Deskripsi

Standar performance optimization untuk frontend aplikasi untuk memastikan fast load times, smooth interactions, dan efficient resource usage. Rule ini mencakup code splitting, lazy loading, memoization, dan bundle size optimization.

## Kapan Berlaku

- Saat mengoptimasi performance aplikasi frontend
- Saat mengimplementasi route-based code splitting
- Saat menggunakan React.memo, useMemo, atau useCallback
- Saat mengimplementasi lazy loading untuk images dan components
- Saat analyzing bundle size

## Cara Patuh

### 1. Code Splitting (RECOMMENDED)

**RECOMMENDED:** Gunakan code splitting untuk mengurangi initial bundle size.

**❌ SALAH:**
```javascript
// All components in one bundle
import HomePage from './pages/HomePage';
import AboutPage from './pages/AboutPage';
import DashboardPage from './pages/DashboardPage';
import SettingsPage from './pages/SettingsPage';

function App() {
  return (
    <Router>
      <Route path="/" component={HomePage} />
      <Route path="/about" component={AboutPage} />
      <Route path="/dashboard" component={DashboardPage} />
      <Route path="/settings" component={SettingsPage} />
    </Router>
  );
}
```

**✅ BENAR:**
```javascript
// Route-based code splitting
import { lazy, Suspense } from 'react';

const HomePage = lazy(() => import('./pages/HomePage'));
const AboutPage = lazy(() => import('./pages/AboutPage'));
const DashboardPage = lazy(() => import('./pages/DashboardPage'));
const SettingsPage = lazy(() => import('./pages/SettingsPage'));

function App() {
  return (
    <Router>
      <Suspense fallback={<Loading />}>
        <Route path="/" component={HomePage} />
        <Route path="/about" component={AboutPage} />
        <Route path="/dashboard" component={DashboardPage} />
        <Route path="/settings" component={SettingsPage} />
      </Suspense>
    </Router>
  );
}
```

### 2. Memoization (RECOMMENDED)

**RECOMMENDED:** Gunakan React.memo, useMemo, dan useCallback untuk prevent unnecessary re-renders.

**❌ SALAH:**
```javascript
// Re-renders on every parent render
function ExpensiveComponent({ data, onClick }) {
  // Expensive computation
  const processed = data.map(item => heavyComputation(item));
  
  return (
    <div onClick={onClick}>
      {processed.map(item => <div key={item.id}>{item.value}</div>)}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// Memoized component
const ExpensiveComponent = React.memo(({ data, onClick }) => {
  // Memoized computation
  const processed = useMemo(
    () => data.map(item => heavyComputation(item)),
    [data]
  );
  
  return (
    <div onClick={onClick}>
      {processed.map(item => <div key={item.id}>{item.value}</div>)}
    </div>
  );
});

// Memoized callback
function ParentComponent() {
  const handleClick = useCallback(() => {
    console.log('clicked');
  }, []);
  
  return <ExpensiveComponent data={data} onClick={handleClick} />;
}
```

### 3. Lazy Loading Images (RECOMMENDED)

**RECOMMENDED:** Gunakan lazy loading untuk images di bawah the fold.

**❌ SALAH:**
```html
<!-- All images load immediately -->
<img src="hero.jpg" alt="Hero" />
<img src="product1.jpg" alt="Product 1" />
<img src="product2.jpg" alt="Product 2" />
<img src="product3.jpg" alt="Product 3" />
```

**✅ BENAR:**
```html
<!-- Lazy loading for below-the-fold images -->
<img src="hero.jpg" alt="Hero" /> <!-- Above the fold, load immediately -->
<img src="product1.jpg" alt="Product 1" loading="lazy" />
<img src="product2.jpg" alt="Product 2" loading="lazy" />
<img src="product3.jpg" alt="Product 3" loading="lazy" />
```

### 4. Virtualization (RECOMMENDED untuk Large Lists)

**RECOMMENDED:** Gunakan virtualization untuk large lists (100+ items).

**❌ SALAH:**
```javascript
// Render all 1000 items
function LargeList({ items }) {
  return (
    <div>
      {items.map(item => (
        <div key={item.id}>{item.name}</div>
      ))}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// Virtualized list
import { FixedSizeList } from 'react-window';

function LargeList({ items }) {
  return (
    <FixedSizeList
      height={600}
      itemCount={items.length}
      itemSize={50}
      width="100%"
    >
      {({ index, style }) => (
        <div style={style}>
          {items[index].name}
        </div>
      )}
    </FixedSizeList>
  );
}
```

### 5. Bundle Size Optimization (RECOMMENDED)

**RECOMMENDED:** Monitor dan optimize bundle size.

**Tools:**
- `webpack-bundle-analyzer` untuk visualisasi bundle
- `source-map-explorer` untuk React apps
- `lighthouse` untuk performance metrics

**Best Practices:**
- Tree shaking: gunakan ES6 imports
- Dynamic imports untuk large libraries
- Avoid moment.js, use date-fns atau day.js
- Use lodash-es instead of lodash

## Severity

- **BLOCKER:** No code splitting for large apps (>500KB bundle)
- **WARNING:** Missing memoization, no lazy loading, rendering large lists without virtualization
- **INFO:** Using bundle analysis tools, implementing advanced optimization

## Referensi

- [React Code Splitting](https://reactjs.org/docs/code-splitting.html)
- [React Performance Optimization](https://reactjs.org/docs/optimizing-performance.html)
- [Web Vitals](https://web.dev/vitals/)
- [Lighthouse Performance Scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring/)
