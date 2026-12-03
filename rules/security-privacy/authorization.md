---
id: QA-SEC-003
title: "Authorization Standards"
category: security-privacy
severity: BLOCKER
domains: api, web, mobile
public: true
last_updated: 2026-12-04
source: OWASP Top 10, QA-GEN-002 security testing matrix
---

# QA-SEC-003: Authorization Standards

## Deskripsi

Implementasi authorization yang aman untuk mengontrol akses ke resources berdasarkan role dan permissions. Rule ini mencakup role-based access control (RBAC), principle of least privilege, dan protection against privilege escalation attacks.

## Kapan Berlaku

- Saat mengimplementasikan access control untuk API endpoints
- Saat mengelola user roles dan permissions
- Saat membatasi akses ke resources berdasarkan ownership
- Saat mengimplementasikan admin features
- Saat melakukan authorization checks di middleware

## Cara Patuh

### 1. Role-Based Access Control (WAJIB)

**WAJIB:** Implementasi RBAC untuk mengontrol akses berdasarkan role user. Jangan hardcode role checks di setiap endpoint.

**❌ SALAH:**
```javascript
// Hardcoded role checks scattered everywhere
app.get('/admin/users', (req, res) => {
  if (req.user.role !== 'admin') {
    return res.status(403).json({ error: 'Forbidden' });
  }
  // Admin logic
});

app.delete('/users/:id', (req, res) => {
  if (req.user.role !== 'admin' && req.user.role !== 'manager') {
    return res.status(403).json({ error: 'Forbidden' });
  }
  // Delete logic
});
```

**✅ BENAR:**
```javascript
// Centralized permission system
const PERMISSIONS = {
  'admin': ['users:read', 'users:write', 'users:delete', 'reports:read', 'settings:manage'],
  'manager': ['users:read', 'users:write', 'reports:read'],
  'user': ['users:read:own', 'reports:read:own']
};

function hasPermission(userRole, permission) {
  const rolePermissions = PERMISSIONS[userRole] || [];
  return rolePermissions.includes(permission);
}

// Middleware for permission checks
function requirePermission(permission) {
  return (req, res, next) => {
    if (!hasPermission(req.user.role, permission)) {
      return res.status(403).json({ error: 'Insufficient permissions' });
    }
    next();
  };
}

// Clean endpoint definitions
app.get('/admin/users', requirePermission('users:read'), (req, res) => {
  // Admin logic
});

app.delete('/users/:id', requirePermission('users:delete'), (req, res) => {
  // Delete logic
});
```

### 2. Resource Ownership Validation (WAJIB)

**WAJIB:** Validasi bahwa user hanya bisa mengakses resources yang mereka own, kecuali memiliki permission untuk mengakses semua resources.

**❌ SALAH:**
```python
# No ownership check - any user can access any order
[EMAIL_REDACTED]@app.route('/api/orders/<order_id>')
@login_required
def get_order(order_id):
    order = Order.query.get(order_id)
    return jsonify(order.to_dict())  # Any logged-in user can access!
```

**✅ BENAR:**
```python
# Ownership validation
[EMAIL_REDACTED]@app.route('/api/orders/<order_id>')
@login_required
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    
    # Check if user owns this order OR has admin permission
    if order.user_id != current_user.id and not has_permission('orders:read:all'):
        return jsonify({'error': 'Access denied'}), 403
    
    return jsonify(order.to_dict())

# Helper function for ownership checks
def check_ownership(resource, user, permission_all=None):
    """
    Check if user owns the resource OR has permission to access all resources.
    
    Args:
        resource: Resource object with user_id attribute
        user: Current user object
        permission_all: Optional permission for accessing all resources
    
    Returns:
        True if authorized, False otherwise
    """
    if resource.user_id == user.id:
        return True
    
    if permission_all and has_permission(user, permission_all):
        return True
    
    return False
```

### 3. Principle of Least Privilege (WAJIB)

**WAJIB:** Berikan hanya permission minimum yang dibutuhkan untuk melakukan tugas. Default deny semua akses, kemudian grant permission secara eksplisit.

**❌ SALAH:**
```javascript
// Overly permissive - users have too many permissions by default
const DEFAULT_ROLE_PERMISSIONS = {
  'user': ['*']  // All permissions!
};

// Admin role with unnecessary permissions
const ADMIN_PERMISSIONS = [
  'users:read', 'users:write', 'users:delete',
  'orders:read', 'orders:write', 'orders:delete',
  'products:read', 'products:write', 'products:delete',
  'settings:read', 'settings:write',
  'logs:read', 'logs:delete',
  'database:admin'  // Too powerful!
];
```

**✅ BENAR:**
```javascript
// Least privilege - only necessary permissions
const ROLE_PERMISSIONS = {
  'user': [
    'profile:read:own',
    'profile:write:own',
    'orders:read:own',
    'orders:create'
  ],
  'manager': [
    'profile:read:own',
    'profile:write:own',
    'orders:read:all',
    'orders:create',
    'reports:read'
  ],
  'admin': [
    'profile:read:own',
    'profile:write:own',
    'users:read',
    'users:write',
    'orders:read:all',
    'orders:create',
    'reports:read',
    'settings:read',
    'settings:write'
  ]
};

// Default deny - no permissions unless explicitly granted
function checkPermission(user, permission) {
  const permissions = ROLE_PERMISSIONS[user.role] || [];
  return permissions.includes(permission);
}
```

### 4. Horizontal Privilege Escalation Protection (WAJIB)

**WAJIB:** Cegah horizontal privilege escalation dengan memvalidasi ownership di setiap request.

**❌ SALAH:**
```python
# Vulnerable to IDOR (Insecure Direct Object Reference)
[EMAIL_REDACTED]@app.route('/api/documents/<doc_id>/download')
@login_required
def download_document(doc_id):
    # Only checks if document exists, not if user can access it
    doc = Document.query.get_or_404(doc_id)
    return send_file(doc.file_path)
```

**✅ BENAR:**
```python
# Protected against IDOR
[EMAIL_REDACTED]@app.route('/api/documents/<doc_id>/download')
@login_required
def download_document(doc_id):
    doc = Document.query.get_or_404(doc_id)
    
    # Check ownership or permission
    if doc.owner_id != current_user.id:
        # Check if user has permission to access shared documents
        if not doc.is_shared_with(current_user.id):
            if not has_permission('documents:read:all'):
                return jsonify({'error': 'Access denied'}), 403
    
    return send_file(doc.file_path)
```

### 5. Vertical Privilege Escalation Protection (WAJIB)

**WAJIB:** Cegah vertical privilege escalation dengan memvalidasi role di setiap admin endpoint.

**❌ SALAH:**
```javascript
// Client-side role check only (easily bypassed)
app.post('/api/admin/create-user', (req, res) => {
  // No server-side role validation!
  const { username, role } = req.body;
  createUser(username, role);
  res.json({ success: true });
});
```

**✅ BENAR:**
```javascript
// Server-side role validation
app.post('/api/admin/create-user', 
  authenticateToken,           // Must be authenticated
  requirePermission('users:write'),  // Must have permission
  (req, res) => {
    const { username, role } = req.body;
    
    // Additional validation: can't create admin unless you are admin
    if (role === 'admin' && req.user.role !== 'admin') {
      return res.status(403).json({ 
        error: 'Only admins can create admin accounts' 
      });
    }
    
    createUser(username, role);
    res.json({ success: true });
  }
);
```

### 6. API Endpoint Authorization (WAJIB)

**WAJIB:** Setiap API endpoint harus memiliki authorization check. Jangan biarkan endpoint tanpa protection.

**❌ SALAH:**
```python
# Endpoint without authorization
[EMAIL_REDACTED]@app.route('/api/users')
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])  # Public access!
```

**✅ BENAR:**
```python
# Endpoint with authorization
[EMAIL_REDACTED]@app.route('/api/users')
@login_required
@require_permission('users:read')
def list_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])
```

## Severity

- **BLOCKER:** Missing authorization checks, IDOR vulnerabilities, privilege escalation
- **WARNING:** Overly permissive roles, missing ownership validation
- **INFO:** Using centralized permission system, detailed audit logging

## Referensi

- [OWASP Access Control Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Access_Control_Cheat_Sheet.html)
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP Insecure Direct Object Reference Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)
- [OWASP Top 10 - A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)
