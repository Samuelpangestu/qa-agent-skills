---
id: QA-SEC-005
title: "API Security Standards"
category: security-privacy
severity: BLOCKER
domains: api
public: true
last_updated: 2026-12-04
source: OWASP API Security Top 10, QA-GEN-002 security testing matrix
---

# QA-SEC-005: API Security Standards

## Deskripsi

Implementasi keamanan API yang komprehensif untuk melindungi dari serangan umum seperti rate limiting bypass, JWT vulnerabilities, CORS misconfiguration, dan API abuse. Rule ini mencakup semua aspek keamanan API modern.

## Kapan Berlaku

- Saat mengimplementasikan REST API endpoints
- Saat mengkonfigurasi CORS
- Saat mengimplementasikan rate limiting
- Saat menggunakan JWT untuk authentication
- Saat mengekspos API ke public internet

## Cara Patuh

### 1. Rate Limiting (WAJIB)

**WAJIB:** Implementasi rate limiting untuk mencegah API abuse dan DDoS attacks.

**❌ SALAH:**
```python
# No rate limiting
[EMAIL_REDACTED]@app.route('/api/login', methods=['POST'])
def login():
    # Unlimited login attempts
    username = request.json.get('username')
    password = request.json.get('password')
    # ... authentication logic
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
[EMAIL_REDACTED]@app.route('/api/login', methods=['POST'])[EMAIL_REDACTED]@limiter.limit("5 per minute")
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    # ... authentication logic

# Different limits for different endpoints
[EMAIL_REDACTED]@app.route('/api/register', methods=['POST'])[EMAIL_REDACTED]@limiter.limit("3 per hour")
def register():
    # Registration is more restricted
    pass

[EMAIL_REDACTED]@app.route('/api/data', methods=['GET'])[EMAIL_REDACTED]@limiter.limit("100 per minute")
def get_data():
    # Read operations have higher limits
    pass
```

### 2. CORS Configuration (WAJIB)

**WAJIB:** Konfigurasi CORS dengan benar untuk mencegah unauthorized cross-origin requests.

**❌ SALAH:**
```python
# Overly permissive CORS
from flask_cors import CORS

# Allow all origins (INSECURE!)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Or no CORS configuration at all (defaults may be insecure)
```

**✅ BENAR:**
```python
from flask_cors import CORS
import os

# Whitelist specific origins
ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'https://example.com,https://app.example.com').split(',')

CORS(app, resources={
    r"/api/*": {
        "origins": ALLOWED_ORIGINS,
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type", "Authorization"],
        "expose_headers": ["X-Total-Count"],
        "supports_credentials": True,
        "max_age": 600  # Cache preflight response for 10 minutes
    }
})

# Block sensitive endpoints from cross-origin requests
[EMAIL_REDACTED]@app.route('/api/admin/delete-user', methods=['POST'])
@cors(origins=[])  # No cross-origin access allowed
def delete_user():
    # Only same-origin requests allowed
    pass
```

### 3. JWT Security (WAJIB jika menggunakan JWT)

**WAJIB:** Implementasi JWT dengan aman, termasuk validation, expiration, dan secure storage.

**❌ SALAH:**
```python
import jwt

# Weak secret
SECRET_KEY = "secret123"

# No expiration
def create_token(user_id):
    return jwt.encode({'user_id': user_id}, SECRET_KEY, algorithm='HS256')

# No validation
def get_current_user():
    token = request.headers.get('Authorization')
    payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
    # No expiration check, no issuer check
    return payload['user_id']
```

**✅ BENAR:**
```python
import jwt
from datetime import datetime, timedelta
import os

SECRET_KEY = os.getenv('JWT_SECRET_KEY')  # Strong secret from environment
ALGORITHM = 'HS256'
ISSUER = 'your-app-name'
AUDIENCE = 'your-app-users'

def create_token(user_id):
    """Create JWT with proper security"""
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(hours=1),  # Expiration
        'iat': datetime.utcnow(),  # Issued at
        'iss': ISSUER,  # Issuer
        'aud': AUDIENCE,  # Audience
        'jti': str(uuid.uuid4())  # JWT ID (for revocation)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token):
    """Verify JWT with all security checks"""
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            issuer=ISSUER,
            audience=AUDIENCE,
            options={
                'verify_exp': True,
                'verify_iat': True,
                'verify_iss': True,
                'verify_aud': True,
                'require': ['exp', 'iat', 'iss', 'aud', 'user_id']
            }
        )
        return payload['user_id']
    except jwt.ExpiredSignatureError:
        raise Exception('Token has expired')
    except jwt.InvalidIssuerError:
        raise Exception('Invalid token issuer')
    except jwt.InvalidAudienceError:
        raise Exception('Invalid token audience')
    except jwt.InvalidTokenError as e:
        raise Exception(f'Invalid token: {str(e)}')
```

### 4. Input Validation & Sanitization (WAJIB)

**WAJIB:** Validasi dan sanitasi semua input dari API requests.

**❌ SALAH:**
```python
# No input validation
[EMAIL_REDACTED]@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    # Directly use input without validation
    name = data['name']
    email = data['email']
    age = data['age']
    # ... create user
```

**✅ BENAR:**
```python
from marshmallow import Schema, fields, validate, ValidationError

class UserSchema(Schema):
    name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100)
    )
    email = fields.Email(required=True)
    age = fields.Integer(
        validate=validate.Range(min=0, max=150)
    )
    role = fields.String(
        validate=validate.OneOf(['user', 'admin', 'moderator'])
    )

user_schema = UserSchema()
[EMAIL_REDACTED]@app.route('/api/users', methods=['POST'])
def create_user():
    try:
        # Validate input
        data = user_schema.load(request.get_json())
        
        # Sanitize input
        data['name'] = data['name'].strip()
        data['email'] = data['email'].lower()
        
        # ... create user with validated data
    except ValidationError as err:
        return jsonify({'errors': err.messages}), 400
```

### 5. API Versioning (RECOMMENDED)

**RECOMMENDED:** Implementasi API versioning untuk backward compatibility.

**✅ BENAR:**
```python
from flask import Blueprint

# Create versioned blueprints
api_v1 = Blueprint('api_v1', __name__, url_prefix='/api/v1')
api_v2 = Blueprint('api_v2', __name__, url_prefix='/api/v2')

# Version 1 endpoint
[EMAIL_REDACTED]@api_v1.route('/users', methods=['GET'])
def get_users_v1():
    # Old implementation
    users = User.query.all()
    return jsonify([{'id': u.id, 'name': u.name} for u in users])

# Version 2 endpoint with improvements
[EMAIL_REDACTED]@api_v2.route('/users', methods=['GET'])
def get_users_v2():
    # New implementation with pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    users = User.query.paginate(page=page, per_page=per_page)
    return jsonify({
        'users': [{'id': u.id, 'name': u.name, 'email': u.email} for u in users.items],
        'total': users.total,
        'page': users.page,
        'pages': users.pages
    })

# Register blueprints
app.register_blueprint(api_v1)
app.register_blueprint(api_v2)
```

### 6. Security Headers (WAJIB)

**WAJIB:** Tambahkan security headers untuk melindungi dari common web vulnerabilities.

**✅ BENAR:**
```python
@app.after_request
def add_security_headers(response):
    # Prevent clickjacking
    response.headers['X-Frame-Options'] = 'DENY'
    
    # Prevent MIME type sniffing
    response.headers['X-Content-Type-Options'] = 'nosniff'
    
    # Enable XSS protection
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # Enforce HTTPS
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    
    # Control referrer information
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    
    # Content Security Policy
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    
    # Remove server information
    response.headers['Server'] = 'Secure'
    
    return response
```

### 7. Error Handling (WAJIB)

**WAJIB:** Jangan expose sensitive information di error responses.

**❌ SALAH:**
```python
[EMAIL_REDACTED]@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    try:
        user = User.query.get(user_id)
        return jsonify(user.to_dict())
    except Exception as e:
        # Exposing internal error details
        return jsonify({
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500
```

**✅ BENAR:**
```python
import logging

logger = logging.getLogger(__name__)
[EMAIL_REDACTED]@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        return jsonify(user.to_dict())
    except Exception as e:
        # Log detailed error internally
        logger.error(f"Error fetching user {user_id}: {str(e)}", exc_info=True)
        
        # Return generic error to client
        return jsonify({
            'error': 'An internal error occurred',
            'message': 'Please try again later'
        }), 500
```

### 8. API Documentation Security (RECOMMENDED)

**RECOMMENDED:** Protect API documentation from unauthorized access.

**✅ BENAR:**
```python
# Protect Swagger/OpenAPI docs in production
import os

if os.getenv('ENVIRONMENT') == 'production':
    # Disable API docs in production
    app.config['SWAGGER_UI'] = False
else:
    # Require authentication for API docs in staging
    from flask_httpauth import HTTPBasicAuth
    auth = HTTPBasicAuth()
    
    @auth.verify_password
    def verify_password(username, password):
        # Check against environment variables
        return (username == os.getenv('API_DOCS_USER') and 
                password == os.getenv('API_DOCS_PASS'))
    
    # Protect Swagger UI
    @app.before_request
    def protect_swagger():
        if request.path.startswith('/swagger'):
            return auth.login_required(lambda: None)()
```

## Severity

- **BLOCKER:** Missing rate limiting, insecure CORS, JWT without expiration, exposing sensitive data in errors
- **WARNING:** Missing security headers, no API versioning, unprotected API docs
- **INFO:** Using recommended security practices

## Referensi

- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [OWASP JWT Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [OWASP CORS Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Origin_Resource_Sharing_Cheat_Sheet.html)
- [OWASP Rate Limiting Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html)
