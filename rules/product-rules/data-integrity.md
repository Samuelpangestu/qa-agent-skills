---
id: QA-PRD-002
title: "Data Integrity Standards"
category: product-rules
severity: BLOCKER
domains: api, web
public: true
last_updated: 2026-12-04
source: Data integrity best practices, database design principles
---

# QA-PRD-002: Data Integrity Standards

## Deskripsi

Standar data integrity untuk memastikan data consistency, accuracy, dan reliability. Rule ini mencakup foreign key constraints, cascade rules, audit trails, dan data validation.

## Kapan Berlaku

- Saat mendesain database schema
- Saat mengimplementasi CRUD operations
- Saat mengimplementasi audit trails
- Saat validasi data relationships

## Cara Patuh

### 1. Foreign Key Constraints (BLOCKER)

**BLOCKER:** Enforce referential integrity dengan foreign key constraints.

**❌ SALAH:**
```sql
-- No foreign key constraint
CREATE TABLE orders (
  id INT PRIMARY KEY,
  user_id INT,  -- No constraint!
  total DECIMAL(10,2)
);
```

**✅ BENAR:**
```sql
-- Foreign key constraint
CREATE TABLE orders (
  id INT PRIMARY KEY,
  user_id INT NOT NULL,
  total DECIMAL(10,2),
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### 2. Cascade Rules (BLOCKER)

**BLOCKER:** Define explicit cascade rules untuk maintain data consistency.

**❌ SALAH:**
```sql
-- No cascade rule
CREATE TABLE order_items (
  id INT PRIMARY KEY,
  order_id INT,
  FOREIGN KEY (order_id) REFERENCES orders(id)
  -- What happens when order is deleted?
);
```

**✅ BENAR:**
```sql
-- Explicit cascade rule
CREATE TABLE order_items (
  id INT PRIMARY KEY,
  order_id INT NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE
);

-- Or use RESTRICT to prevent deletion
CREATE TABLE payments (
  id INT PRIMARY KEY,
  order_id INT NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE RESTRICT
);
```

### 3. Audit Trails (RECOMMENDED)

**RECOMMENDED:** Implement audit trails untuk track data changes.

**✅ BENAR:**
```javascript
// Audit trail implementation
class AuditLogger {
  static log(entityType, entityId, action, changes, userId) {
    db.query(
      `INSERT INTO audit_logs 
       (entity_type, entity_id, action, changes, user_id, created_at)
       VALUES (?, ?, ?, ?, ?, NOW())`,
      [entityType, entityId, action, JSON.stringify(changes), userId]
    );
  }
}

// Usage
function updateOrder(orderId, updates, userId) {
  const oldOrder = getOrder(orderId);
  
  db.query('UPDATE orders SET ? WHERE id = ?', [updates, orderId]);
  
  AuditLogger.log('order', orderId, 'update', {
    before: oldOrder,
    after: updates
  }, userId);
}
```

### 4. Data Validation (BLOCKER)

**BLOCKER:** Validate data before persistence.

**❌ SALAH:**
```javascript
// No validation
function createUser(data) {
  db.query('INSERT INTO users SET ?', data);
}
```

**✅ BENAR:**
```javascript
// Data validation
function createUser(data) {
  // Validate required fields
  if (!data.email || !data.name) {
    throw new Error('Email and name are required');
  }
  
  // Validate email format
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(data.email)) {
    throw new Error('Invalid email format');
  }
  
  // Validate uniqueness
  const existing = db.query('SELECT id FROM users WHERE email = ?', [data.email]);
  if (existing.length > 0) {
    throw new Error('Email already exists');
  }
  
  db.query('INSERT INTO users SET ?', data);
}
```

### 5. Transaction Management (BLOCKER)

**BLOCKER:** Use transactions untuk multi-step operations.

**❌ SALAH:**
```javascript
// No transaction
function transferFunds(fromAccount, toAccount, amount) {
  db.query('UPDATE accounts SET balance = balance - ? WHERE id = ?', [amount, fromAccount]);
  db.query('UPDATE accounts SET balance = balance + ? WHERE id = ?', [amount, toAccount]);
  // What if second query fails?
}
```

**✅ BENAR:**
```javascript
// Transaction management
async function transferFunds(fromAccount, toAccount, amount) {
  const connection = await db.getConnection();
  
  try {
    await connection.beginTransaction();
    
    await connection.query(
      'UPDATE accounts SET balance = balance - ? WHERE id = ?',
      [amount, fromAccount]
    );
    
    await connection.query(
      'UPDATE accounts SET balance = balance + ? WHERE id = ?',
      [amount, toAccount]
    );
    
    await connection.commit();
  } catch (error) {
    await connection.rollback();
    throw error;
  } finally {
    connection.release();
  }
}
```

## Severity

- **BLOCKER:** Missing foreign key constraints, missing cascade rules, missing data validation, missing transactions
- **WARNING:** Missing audit trails
- **INFO:** Comprehensive audit logging, advanced data integrity patterns

## Referensi

- [Database Integrity Constraints](https://en.wikipedia.org/wiki/Integrity_constraints)
- [Audit Trail Pattern](https://martinfowler.com/eaaDev/AuditTrail.html)
- [Transaction Management](https://www.baeldung.com/java-transactions)
