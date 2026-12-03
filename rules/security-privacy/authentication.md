---
id: QA-SEC-002
title: "Authentication Standards"
category: security-privacy
severity: BLOCKER
domains: api, web, mobile
public: true
last_updated: 2026-12-04
source: OWASP Top 10, QA-GEN-002 security testing matrix
---

# QA-SEC-002: Authentication Standards

## Deskripsi

Implementasi autentikasi yang aman untuk melindungi akses sistem. Rule ini mencakup password storage, session management, multi-factor authentication, dan protection against brute force attacks.

## Kapan Berlaku

- Saat mengimplementasikan login/authentication system
- Saat mengelola user sessions
- Saat menyimpan credentials
- Saat mengimplementasikan password reset flows
- Saat menambahkan MFA/2FA

## Cara Patuh

### 1. Password Storage (WAJIB)

**WAJIB:** Jangan pernah menyimpan password dalam plain text. Gunakan hashing algorithm yang kuat dengan salt.

**❌ SALAH:**
```python
# Plain text password storage
def register_user(username, password):
    db.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
```

**✅ BENAR:**
```python
# Secure password hashing with bcrypt
import bcrypt

def register_user(username, password):
    # Generate salt and hash password
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    
    db.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, hashed)
    )

def verify_password(username, password):
    user = db.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,)
    ).fetchone()
    
    if user and bcrypt.checkpw(password.encode('utf-8'), user.password_hash):
        return True
    return False
```

**Algoritma yang Direkomendasikan:**
- bcrypt (cost factor ≥ 12)
- Argon2id
- PBKDF2 (≥ 600,000 iterations)

**Algoritma yang Dilarang:**
- MD5
- SHA1
- SHA256 tanpa salt
- Custom hashing algorithms

### 2. Session Management (WAJIB)

**WAJIB:** Implementasi session management yang aman untuk mencegah session hijacking dan fixation.

**❌ SALAH:**
```javascript
// Predictable session ID
const sessionId = Date.now().toString();
res.cookie('session', sessionId);

// Session without expiration
app.use(session({
  secret: 'mysecret',
  resave: false,
  saveUninitialized: true
  // No expiration set
}));
```

**✅ BENAR:**
```javascript
// Secure session configuration
const crypto = require('crypto');

app.use(session({
  secret: crypto.randomBytes(64).toString('hex'),
  resave: false,
  saveUninitialized: false,
  cookie: {
    secure: true,        // HTTPS only
    httpOnly: true,      // No JavaScript access
    sameSite: 'strict',  // CSRF protection
    maxAge: 3600000      // 1 hour expiration
  },
  name: '__session',     // Don't use default 'connect.sid'
  genid: () => crypto.randomBytes(32).toString('hex')
}));

// Regenerate session ID after login
app.post('/login', (req, res) => {
  req.session.regenerate(() => {
    req.session.userId = user.id;
    res.redirect('/dashboard');
  });
});
```

### 3. Brute Force Protection (WAJIB)

**WAJIB:** Implementasi rate limiting dan account lockout untuk mencegah brute force attacks.

**❌ SALAH:**
```python
# No rate limiting
@app.route('/login', methods=['POST'])
def login():
    username = request.json['username']
    password = request.json['password']
    # Unlimited attempts
    if verify_password(username, password):
        return jsonify({'token': generate_token()})
    return jsonify({'error': 'Invalid credentials'}), 401
```

**✅ BENAR:**
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/login', methods=['POST'])
@limiter.limit("5 per minute")  # Max 5 attempts per minute
def login():
    username = request.json['username']
    password = request.json['password']
    
    # Track failed attempts
    failed_attempts = get_failed_attempts(username)
    
    if failed_attempts >= 5:
        # Account locked for 15 minutes
        if not is_locked(username):
            lock_account(username, minutes=15)
        return jsonify({'error': 'Account locked'}), 429
    
    if verify_password(username, password):
        clear_failed_attempts(username)
        return jsonify({'token': generate_token()})
    
    record_failed_attempt(username)
    
    # Generic error message (don't reveal if username exists)
    return jsonify({'error': 'Invalid credentials'}), 401
```

### 4. Multi-Factor Authentication (RECOMMENDED)

**RECOMMENDED:** Implementasi MFA untuk akun sensitif (admin, financial, dll).

**Contoh TOTP Implementation:**
```python
import pyotp

def enable_mfa(user_id):
    # Generate secret
    secret = pyotp.random_base32()
    
    # Store secret encrypted in database
    db.execute(
        "UPDATE users SET mfa_secret = ? WHERE id = ?",
        (encrypt(secret), user_id)
    )
    
    # Return provisioning URI for QR code
    totp = pyotp.TOTP(secret)
    return totp.provisioning_uri(
        name=get_user_email(user_id),
        issuer_name="YourApp"
    )

def verify_mfa(user_id, code):
    user = db.execute(
        "SELECT mfa_secret FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()
    
    if not user or not user.mfa_secret:
        return False
    
    secret = decrypt(user.mfa_secret)
    totp = pyotp.TOTP(secret)
    
    # Verify with 1 step tolerance for clock skew
    return totp.verify(code, valid_window=1)
```

### 5. Password Reset Flow (WAJIB)

**WAJIB:** Implementasi password reset yang aman dengan token yang expire dan single-use.

**❌ SALAH:**
```python
# Predictable reset token
@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.json['email']
    token = hashlib.md5(email.encode()).hexdigest()  # Predictable!
    send_reset_email(email, token)

@app.route('/reset-password/<token>', methods=['POST'])
def reset_password_confirm(token):
    # No expiration check
    # Token can be reused
    new_password = request.json['password']
    db.execute(
        "UPDATE users SET password = ? WHERE reset_token = ?",
        (hash_password(new_password), token)
    )
```

**✅ BENAR:**
```python
import secrets
from datetime import datetime, timedelta

@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.json['email']
    user = get_user_by_email(email)
    
    if user:
        # Generate cryptographically secure token
        token = secrets.token_urlsafe(32)
        expires_at = datetime.utcnow() + timedelta(hours=1)
        
        # Store token with expiration
        db.execute(
            """UPDATE users 
               SET reset_token = ?, reset_token_expires = ?
               WHERE id = ?""",
            (hash_token(token), expires_at, user.id)
        )
        
        send_reset_email(email, token)
    
    # Always return success (don't reveal if email exists)
    return jsonify({'message': 'If email exists, reset link sent'})

@app.route('/reset-password/<token>', methods=['POST'])
def reset_password_confirm(token):
    token_hash = hash_token(token)
    
    user = db.execute(
        """SELECT id, reset_token_expires 
           FROM users 
           WHERE reset_token = ?""",
        (token_hash,)
    ).fetchone()
    
    if not user:
        return jsonify({'error': 'Invalid token'}), 400
    
    # Check expiration
    if datetime.utcnow() > user.reset_token_expires:
        return jsonify({'error': 'Token expired'}), 400
    
    new_password = request.json['password']
    
    # Update password and invalidate token
    db.execute(
        """UPDATE users 
           SET password_hash = ?, reset_token = NULL, reset_token_expires = NULL
           WHERE id = ?""",
        (hash_password(new_password), user.id)
    )
    
    return jsonify({'message': 'Password reset successful'})
```

### 6. JWT Best Practices (WAJIB jika menggunakan JWT)

**WAJIB:** Implementasi JWT yang aman dengan proper validation dan expiration.

**❌ SALAH:**
```javascript
// Weak secret
const token = jwt.sign({ userId: user.id }, 'secret123');

// No expiration
const token = jwt.sign({ userId: user.id }, process.env.JWT_SECRET);

// Trusting client-provided token without validation
app.get('/profile', (req, res) => {
  const token = req.headers.authorization;
  const decoded = jwt.decode(token); // No verification!
  res.json({ user: decoded });
});
```

**✅ BENAR:**
```javascript
const jwt = require('jsonwebtoken');
const crypto = require('crypto');

// Strong secret (minimum 256 bits)
const JWT_SECRET = process.env.JWT_SECRET || crypto.randomBytes(64).toString('hex');
const JWT_EXPIRES_IN = '1h';

// Sign token with expiration
function generateToken(userId) {
  return jwt.sign(
    { userId },
    JWT_SECRET,
    {
      expiresIn: JWT_EXPIRES_IN,
      algorithm: 'HS256',
      issuer: 'your-app',
      audience: 'your-app-users'
    }
  );
}

// Verify token with all checks
function verifyToken(token) {
  try {
    return jwt.verify(token, JWT_SECRET, {
      algorithms: ['HS256'],  // Only accept specific algorithms
      issuer: 'your-app',
      audience: 'your-app-users'
    });
  } catch (error) {
    if (error.name === 'TokenExpiredError') {
      throw new Error('Token expired');
    }
    throw new Error('Invalid token');
  }
}

// Middleware for protected routes
function authenticateToken(req, res, next) {
  const authHeader = req.headers['authorization'];
  const token = authHeader && authHeader.split(' ')[1];
  
  if (!token) {
    return res.status(401).json({ error: 'Access token required' });
  }
  
  try {
    const decoded = verifyToken(token);
    req.userId = decoded.userId;
    next();
  } catch (error) {
    return res.status(403).json({ error: error.message });
  }
}
```

## Severity

- **BLOCKER:** Plain text passwords, predictable session IDs, no rate limiting
- **WARNING:** Missing MFA, weak JWT configuration, no token expiration
- **INFO:** Using recommended but not required security features

## Referensi

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- [OWASP JSON Web Tokens Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
