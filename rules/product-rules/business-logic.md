---
id: QA-PRD-001
title: "Business Logic Validation Standards"
category: product-rules
severity: WARNING
domains: api, web
public: true
last_updated: 2026-12-04
source: Business logic testing best practices
---

# QA-PRD-001: Business Logic Validation Standards

## Deskripsi

Standar validasi business logic untuk memastikan aplikasi memenuhi requirements dan edge cases. Rule ini mencakup workflow validation, state transitions, dan business rule enforcement.

## Kapan Berlaku

- Saat mengimplementasi business workflows
- Saat mengimplementasi state machines
- Saat validasi business rules
- Saat testing edge cases

## Cara Patuh

### 1. Workflow Validation (WAJIB)

**WAJIB:** Validasi semua workflow steps dan transitions.

**❌ SALAH:**
```javascript
// No workflow validation
function processOrder(order) {
  order.status = 'completed';
  saveOrder(order);
}
```

**✅ BENAR:**
```javascript
// Workflow validation
const VALID_TRANSITIONS = {
  'pending': ['processing', 'cancelled'],
  'processing': ['shipped', 'cancelled'],
  'shipped': ['delivered'],
  'delivered': [],
  'cancelled': []
};

function processOrder(order, newStatus) {
  if (!VALID_TRANSITIONS[order.status].includes(newStatus)) {
    throw new Error(`Invalid transition from ${order.status} to ${newStatus}`);
  }
  
  order.status = newStatus;
  saveOrder(order);
}
```

### 2. State Machine Implementation (RECOMMENDED)

**RECOMMENDED:** Gunakan state machine pattern untuk complex workflows.

**✅ BENAR:**
```javascript
class OrderStateMachine {
  constructor(initialState) {
    this.state = initialState;
    this.transitions = {
      'pending': {
        'process': 'processing',
        'cancel': 'cancelled'
      },
      'processing': {
        'ship': 'shipped',
        'cancel': 'cancelled'
      },
      'shipped': {
        'deliver': 'delivered'
      }
    };
  }
  
  transition(action) {
    const nextState = this.transitions[this.state]?.[action];
    if (!nextState) {
      throw new Error(`Invalid action ${action} in state ${this.state}`);
    }
    this.state = nextState;
    return this.state;
  }
}
```

### 3. Business Rule Enforcement (WAJIB)

**WAJIB:** Enforce all business rules at the application layer.

**❌ SALAH:**
```javascript
// No business rule validation
function applyDiscount(order, discount) {
  order.total -= discount;
  saveOrder(order);
}
```

**✅ BENAR:**
```javascript
// Business rule enforcement
function applyDiscount(order, discount) {
  // Rule: Discount cannot exceed 50%
  if (discount > order.subtotal * 0.5) {
    throw new Error('Discount cannot exceed 50% of subtotal');
  }
  
  // Rule: Discount cannot be negative
  if (discount < 0) {
    throw new Error('Discount cannot be negative');
  }
  
  // Rule: Cannot apply discount to already discounted orders
  if (order.hasDiscount) {
    throw new Error('Cannot stack discounts');
  }
  
  order.total -= discount;
  order.hasDiscount = true;
  saveOrder(order);
}
```

### 4. Edge Case Handling (RECOMMENDED)

**RECOMMENDED:** Handle edge cases explicitly.

**✅ BENAR:**
```javascript
function calculateShippingCost(order) {
  // Edge case: Free shipping for orders over $100
  if (order.subtotal >= 100) {
    return 0;
  }
  
  // Edge case: International shipping
  if (order.country !== 'US') {
    return calculateInternationalShipping(order.weight);
  }
  
  // Edge case: Express shipping
  if (order.shippingMethod === 'express') {
    return 25;
  }
  
  // Default case
  return 10;
}
```

## Severity

- **BLOCKER:** Missing workflow validation, missing business rule enforcement
- **WARNING:** Missing state machine pattern, missing edge case handling
- **INFO:** Using state machine libraries, comprehensive edge case coverage

## Referensi

- [State Machine Pattern](https://en.wikipedia.org/wiki/State_pattern)
- [Business Rules Engine](https://martinfowler.com/bliki/RulesEngine.html)
