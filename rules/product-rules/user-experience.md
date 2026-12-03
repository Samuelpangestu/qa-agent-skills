---
id: QA-PRD-003
title: "User Experience Standards"
category: product-rules
severity: WARNING
domains: web, mobile
public: true
last_updated: 2026-12-04
source: UX best practices, user-centered design principles
---

# QA-PRD-003: User Experience Standards

## Deskripsi

Standar user experience untuk memastikan aplikasi mudah digunakan, responsive, dan memberikan feedback yang jelas. Rule ini mencakup error handling, loading states, empty states, dan user feedback.

## Kapan Berlaku

- Saat mendesain user interfaces
- Saat mengimplementasi error handling
- Saat mengimplementasi loading states
- Saat mengimplementasi empty states
- Saat memberikan user feedback

## Cara Patuh

### 1. Error Handling (BLOCKER)

**BLOCKER:** Provide clear, actionable error messages.

**❌ SALAH:**
```javascript
// Generic error message
catch (error) {
  alert('Error occurred');
}

// Technical error message
catch (error) {
  alert('Error 500: Internal Server Error at line 42');
}
```

**✅ BENAR:**
```javascript
// Clear, actionable error message
catch (error) {
  showError({
    title: 'Unable to save changes',
    message: 'Please check your internet connection and try again.',
    action: {
      label: 'Retry',
      onClick: () => retrySave()
    }
  });
}

// Form validation error
if (!email) {
  setFieldError('email', 'Email address is required');
}
```

### 2. Loading States (BLOCKER)

**BLOCKER:** Show loading indicators untuk async operations.

**❌ SALAH:**
```javascript
// No loading state
function handleSubmit() {
  api.submit(data);
  // User doesn't know if request is in progress
}
```

**✅ BENAR:**
```javascript
// Loading state
function handleSubmit() {
  setLoading(true);
  api.submit(data)
    .then(() => {
      setLoading(false);
      showSuccess('Changes saved successfully');
    })
    .catch((error) => {
      setLoading(false);
      showError('Failed to save changes');
    });
}

// UI
<button disabled={loading}>
  {loading ? 'Saving...' : 'Save'}
</button>
```

### 3. Empty States (RECOMMENDED)

**RECOMMENDED:** Provide meaningful empty states dengan guidance.

**❌ SALAH:**
```javascript
// No empty state
function ProductList({ products }) {
  return (
    <div>
      {products.map(p => <ProductCard key={p.id} product={p} />)}
    </div>
  );
}
```

**✅ BENAR:**
```javascript
// Meaningful empty state
function ProductList({ products }) {
  if (products.length === 0) {
    return (
      <EmptyState
        icon="shopping-bag"
        title="No products found"
        description="Try adjusting your filters or browse our catalog"
        action={{
          label: 'Browse Catalog',
          onClick: () => navigate('/catalog')
        }}
      />
    );
  }
  
  return (
    <div>
      {products.map(p => <ProductCard key={p.id} product={p} />)}
    </div>
  );
}
```

### 4. User Feedback (BLOCKER)

**BLOCKER:** Provide immediate feedback untuk user actions.

**❌ SALAH:**
```javascript
// No feedback
function handleDelete(id) {
  api.delete(id);
  // User doesn't know if action succeeded
}
```

**✅ BENAR:**
```javascript
// Immediate feedback
function handleDelete(id) {
  showConfirmation({
    title: 'Delete item?',
    message: 'This action cannot be undone',
    onConfirm: async () => {
      try {
        await api.delete(id);
        showSuccess('Item deleted successfully');
        refreshList();
      } catch (error) {
        showError('Failed to delete item');
      }
    }
  });
}
```

### 5. Progressive Disclosure (RECOMMENDED)

**RECOMMENDED:** Show information progressively untuk avoid overwhelming users.

**✅ BENAR:**
```javascript
// Progressive disclosure
function ProductDetails({ product }) {
  const [showFullDescription, setShowFullDescription] = useState(false);
  
  return (
    <div>
      <h1>{product.name}</h1>
      <p>{product.shortDescription}</p>
      
      {!showFullDescription ? (
        <button onClick={() => setShowFullDescription(true)}>
          Read more
        </button>
      ) : (
        <div>
          <p>{product.fullDescription}</p>
          <button onClick={() => setShowFullDescription(false)}>
            Show less
          </button>
        </div>
      )}
    </div>
  );
}
```

## Severity

- **BLOCKER:** Missing error handling, missing loading states, missing user feedback
- **WARNING:** Missing empty states, poor progressive disclosure
- **INFO:** Using advanced UX patterns, micro-interactions

## Referensi

- [Nielsen Norman Group UX Guidelines](https://www.nngroup.com/articles/)
- [Material Design Guidelines](https://material.io/design)
- [Empty States Best Practices](https://uxdesign.cc/empty-states-in-web-apps-5d2c2c3b5c0c)
