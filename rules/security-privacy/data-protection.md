---
id: QA-SEC-004
title: "Data Protection Standards"
category: security-privacy
severity: BLOCKER
domains: api, web, mobile
public: true
last_updated: 2026-12-04
source: OWASP Top 10, GDPR guidelines, QA-GEN-002 security testing matrix
---

# QA-SEC-004: Data Protection Standards

## Deskripsi

Implementasi proteksi data yang aman untuk melindungi informasi sensitif (PII, financial data, credentials) dari unauthorized access, disclosure, dan tampering. Rule ini mencakup encryption at rest and in transit, data classification, secure storage, dan compliance dengan privacy regulations.

## Kapan Berlaku

- Saat menyimpan data sensitif (PII, passwords, financial data)
- Saat mentransmisikan data melalui network
- Saat mengimplementasikan logging dan auditing
- Saat mengelola data retention dan deletion
- Saat mengimplementasikan backup dan recovery

## Cara Patuh

### 1. Data Classification (WAJIB)

**WAJIB:** Klasifikasi semua data berdasarkan sensitivity level dan terapkan kontrol keamanan yang sesuai.

**Klasifikasi Data:**

```yaml
# Data Classification Matrix
classification:
  public:
    description: "Data yang boleh diakses publik"
    examples:
      - Company website content
      - Public documentation
      - Marketing materials
    controls:
      - No encryption required
      - No access restrictions
  
  internal:
    description: "Data untuk internal use only"
    examples:
      - Internal memos
      - Employee directories
      - Internal tools data
    controls:
      - Authentication required
      - Access logging
      - No encryption at rest required
  
  confidential:
    description: "Data sensitif yang memerlukan proteksi"
    examples:
      - User PII (name, email, phone)
      - Financial records
      - Business contracts
    controls:
      - Encryption at rest (AES-256)
      - Encryption in transit (TLS 1.3)
      - Access control (RBAC)
      - Audit logging
      - Data retention policy
  
  restricted:
    description: "Data sangat sensitif dengan proteksi maksimal"
    examples:
      - Passwords (hashed)
      - Credit card numbers (PCI-DSS)
      - Health records (HIPAA)
      - API keys and secrets
    controls:
      - Strong encryption (AES-256-GCM)
      - Key management system (KMS)
      - Multi-factor authentication
      - Strict access control
      - Complete audit trail
      - Data masking in logs
      - Automatic deletion after retention period
```

**Implementasi:**
```python
from enum import Enum
from dataclasses import dataclass

class DataClassification(Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"
    RESTRICTED = "restricted"

@dataclass
class DataProtectionPolicy:
    classification: DataClassification
    encrypt_at_rest: bool
    encrypt_in_transit: bool
    require_authentication: bool
    require_authorization: bool
    audit_logging: bool
    retention_days: int
    mask_in_logs: bool

# Define policies for each classification
PROTECTION_POLICIES = {
    DataClassification.PUBLIC: DataProtectionPolicy(
        classification=DataClassification.PUBLIC,
        encrypt_at_rest=False,
        encrypt_in_transit=False,
        require_authentication=False,
        require_authorization=False,
        audit_logging=False,
        retention_days=-1,  # No limit
        mask_in_logs=False
    ),
    DataClassification.INTERNAL: DataProtectionPolicy(
        classification=DataClassification.INTERNAL,
        encrypt_at_rest=False,
        encrypt_in_transit=True,
        require_authentication=True,
        require_authorization=False,
        audit_logging=True,
        retention_days=365,
        mask_in_logs=False
    ),
    DataClassification.CONFIDENTIAL: DataProtectionPolicy(
        classification=DataClassification.CONFIDENTIAL,
        encrypt_at_rest=True,
        encrypt_in_transit=True,
        require_authentication=True,
        require_authorization=True,
        audit_logging=True,
        retention_days=180,
        mask_in_logs=True
    ),
    DataClassification.RESTRICTED: DataProtectionPolicy(
        classification=DataClassification.RESTRICTED,
        encrypt_at_rest=True,
        encrypt_in_transit=True,
        require_authentication=True,
        require_authorization=True,
        audit_logging=True,
        retention_days=90,
        mask_in_logs=True
    )
}
```

### 2. Encryption at Rest (WAJIB untuk Confidential & Restricted)

**WAJIB:** Enkripsi data sensitif saat disimpan di database, file system, atau storage.

**❌ SALAH:**
```python
# Storing sensitive data in plain text
class User:
    def __init__(self, name, email, ssn, credit_card):
        self.name = name
        self.email = email
        self.ssn = ssn  # Plain text SSN!
        self.credit_card = credit_card  # Plain text credit card!
    
    def save(self):
        db.execute(
            "INSERT INTO users (name, email, ssn, credit_card) VALUES (?, ?, ?, ?)",
            (self.name, self.email, self.ssn, self.credit_card)
        )
```

**✅ BENAR:**
```python
from cryptography.fernet import Fernet
import os

class EncryptedField:
    def __init__(self, key=None):
        # Use environment variable or KMS for key management
        self.key = key or os.getenv('ENCRYPTION_KEY')
        if not self.key:
            raise ValueError("Encryption key not configured")
        self.cipher = Fernet(self.key.encode())
    
    def encrypt(self, data):
        if data is None:
            return None
        return self.cipher.encrypt(data.encode()).decode()
    
    def decrypt(self, encrypted_data):
        if encrypted_data is None:
            return None
        return self.cipher.decrypt(encrypted_data.encode()).decode()

class User:
    def __init__(self, name, email, ssn, credit_card):
        self.name = name
        self.email = email
        
        # Encrypt sensitive fields
        encryption = EncryptedField()
        self.ssn_encrypted = encryption.encrypt(ssn)
        self.credit_card_encrypted = encryption.encrypt(credit_card)
    
    def save(self):
        db.execute(
            """INSERT INTO users (name, email, ssn_encrypted, credit_card_encrypted) 
               VALUES (?, ?, ?, ?)""",
            (self.name, self.email, self.ssn_encrypted, self.credit_card_encrypted)
        )
    
    def get_ssn(self):
        encryption = EncryptedField()
        return encryption.decrypt(self.ssn_encrypted)
```

**Database-Level Encryption:**
```sql
-- PostgreSQL: Column-level encryption with pgcrypto
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(255),
    ssn_encrypted BYTEA,  -- Encrypted column
    credit_card_encrypted BYTEA,  -- Encrypted column
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Encrypt on insert
INSERT INTO users (name, email, ssn_encrypted, credit_card_encrypted)
VALUES (
    'John Doe',
    '[EMAIL_REDACTED]@example.com',
    pgp_sym_encrypt('123-45-6789', 'encryption_key'),
    pgp_sym_encrypt('4111111111111111', 'encryption_key')
);

-- Decrypt on select
SELECT 
    name,
    email,
    pgp_sym_decrypt(ssn_encrypted, 'encryption_key') AS ssn,
    pgp_sym_decrypt(credit_card_encrypted, 'encryption_key') AS credit_card
FROM users
WHERE id = 1;
```

### 3. Encryption in Transit (WAJIB)

**WAJIB:** Enkripsi semua data yang ditransmisikan melalui network menggunakan TLS/SSL.

**❌ SALAH:**
```python
# HTTP connection (not encrypted)
import requests

response = requests.get('http://api.example.com/users')  # Insecure!
data = response.json()
```

**✅ BENAR:**
```python
# HTTPS connection (encrypted)
import requests

# Force HTTPS
response = requests.get('https://api.example.com/users', verify=True)
data = response.json()

# Configure TLS settings
import ssl
context = ssl.create_default_context()
context.minimum_version = ssl.TLSVersion.TLSv1_2  # Minimum TLS 1.2
context.set_ciphers('ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256')

session = requests.Session()
session.verify = True
response = session.get('https://api.example.com/users')
```

**Web Server Configuration:**
```nginx
# Nginx: Force HTTPS and configure TLS
server {
    listen 443 ssl http2;
    server_name example.com;
    
    # SSL Configuration
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    ssl_protocols TLSv1.2 TLSv1.3;  # Only TLS 1.2+
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    ssl_prefer_server_ciphers off;
    
    # HSTS (HTTP Strict Transport Security)
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    
    # Security headers
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-XSS-Protection "1; mode=block" always;
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name example.com;
    return 301 https://$server_name$request_uri;
}
```

### 4. Data Masking in Logs (WAJIB untuk Confidential & Restricted)

**WAJIB:** Mask sensitive data di logs untuk mencegah data leakage.

**❌ SALAH:**
```python
import logging

logger = logging.getLogger(__name__)

def process_payment(user_id, credit_card, amount):
    # Logging sensitive data!
    logger.info(f"Processing payment for user {user_id}")
    logger.info(f"Credit card: {credit_card}")  # Plain text credit card!
    logger.info(f"Amount: {amount}")
    
    # Process payment...
```

**✅ BENAR:**
```python
import logging
import re

logger = logging.getLogger(__name__)

def mask_credit_card(card_number):
    """Mask credit card number, show only last 4 digits"""
    if not card_number:
        return None
    # Remove spaces and dashes
    clean_card = re.sub(r'[\s-]', '', str(card_number))
    if len(clean_card) < 4:
        return '****'
    return '*' * (len(clean_card) - 4) + clean_card[-4:]

def mask_email(email):
    """Mask email address"""
    if not email or '@' not in email:
        return '***@***.***'
    local, domain = email.split('@', 1)
    if len(local) <= 2:
        masked_local = '*' * len(local)
    else:
        masked_local = local[0] + '*' * (len(local) - 2) + local[-1]
    return f"{masked_local}@{domain}"

def mask_ssn(ssn):
    """Mask SSN, show only last 4 digits"""
    if not ssn:
        return None
    clean_ssn = re.sub(r'[\s-]', '', str(ssn))
    if len(clean_ssn) < 4:
        return '***-**-****'
    return '***-**-' + clean_ssn[-4:]

class SensitiveDataFilter(logging.Filter):
    """Filter to mask sensitive data in log messages"""
    
    def filter(self, record):
        if isinstance(record.msg, str):
            # Mask credit card patterns
            record.msg = re.sub(
                r'\b(?:\d[ -]*?){13,16}\b',
                lambda m: mask_credit_card(m.group()),
                record.msg
            )
            # Mask email patterns
            record.msg = re.sub(
                r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
                lambda m: mask_email(m.group()),
                record.msg
            )
            # Mask SSN patterns
            record.msg = re.sub(
                r'\b\d{3}-\d{2}-\d{4}\b',
                lambda m: mask_ssn(m.group()),
                record.msg
            )
        return True

# Apply filter to logger
logger.addFilter(SensitiveDataFilter())

def process_payment(user_id, credit_card, amount):
    # Safe logging with masked data
    logger.info(f"Processing payment for user {user_id}")
    logger.info(f"Credit card: {mask_credit_card(credit_card)}")  # Shows: ************1234
    logger.info(f"Amount: ${amount}")
    
    # Process payment...
```

### 5. Data Retention and Deletion (WAJIB)

**WAJIB:** Implementasi data retention policy dan automatic deletion untuk data yang sudah tidak diperlukan.

**❌ SALAH:**
```python
# No data retention policy - data kept forever
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.created_at = datetime.now()
        # No deletion mechanism
```

**✅ BENAR:**
```python
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler

class DataRetentionPolicy:
    def __init__(self, retention_days):
        self.retention_days = retention_days
    
    def should_delete(self, created_at):
        """Check if data should be deleted based on retention policy"""
        cutoff_date = datetime.now() - timedelta(days=self.retention_days)
        return created_at < cutoff_date

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.created_at = datetime.now()
        self.deleted_at = None
    
    def soft_delete(self):
        """Mark user as deleted (soft delete)"""
        self.deleted_at = datetime.now()
        db.execute(
            "UPDATE users SET deleted_at = ? WHERE id = ?",
            (self.deleted_at, self.id)
        )
    
    def hard_delete(self):
        """Permanently delete user and all associated data"""
        # Delete associated data first
        db.execute("DELETE FROM user_sessions WHERE user_id = ?", (self.id,))
        db.execute("DELETE FROM user_logs WHERE user_id = ?", (self.id,))
        db.execute("DELETE FROM users WHERE id = ?", (self.id,))

# Automatic cleanup job
def cleanup_expired_data():
    """Delete data that has exceeded retention period"""
    
    # Delete soft-deleted users older than 30 days
    cutoff_date = datetime.now() - timedelta(days=30)
    db.execute(
        """DELETE FROM users 
           WHERE deleted_at IS NOT NULL 
           AND deleted_at < ?""",
        (cutoff_date,)
    )
    
    # Delete old logs (retention: 90 days)
    log_cutoff = datetime.now() - timedelta(days=90)
    db.execute(
        "DELETE FROM audit_logs WHERE created_at < ?",
        (log_cutoff,)
    )
    
    # Delete old sessions (retention: 7 days)
    session_cutoff = datetime.now() - timedelta(days=7)
    db.execute(
        "DELETE FROM user_sessions WHERE created_at < ?",
        (session_cutoff,)
    )
    
    logger.info("Data cleanup completed")

# Schedule cleanup job to run daily
scheduler = BackgroundScheduler()
scheduler.add_job(cleanup_expired_data, 'interval', days=1)
scheduler.start()
```

### 6. GDPR Compliance (RECOMMENDED)

**RECOMMENDED:** Implementasi GDPR requirements untuk user data protection.

**Right to Access:**
```python
[EMAIL_REDACTED]@app.route('/api/user/data-export')
@login_required
def export_user_data():
    """Export all user data (GDPR Right to Access)"""
    user_data = {
        'profile': {
            'name': current_user.name,
            'email': current_user.email,
            'created_at': current_user.created_at.isoformat()
        },
        'orders': [order.to_dict() for order in current_user.orders],
        'activity_logs': [log.to_dict() for log in current_user.activity_logs]
    }
    
    # Generate JSON export
    export_file = json.dumps(user_data, indent=2)
    
    return Response(
        export_file,
        mimetype='application/json',
        headers={'Content-Disposition': 'attachment;filename=user_data_export.json'}
    )
```

**Right to Erasure (Right to be Forgotten):**
```python
[EMAIL_REDACTED]@app.route('/api/user/delete-account', methods=['POST'])
@login_required
def delete_account():
    """Delete user account and all associated data (GDPR Right to Erasure)"""
    
    # Confirm deletion
    if not request.json.get('confirm'):
        return jsonify({'error': 'Confirmation required'}), 400
    
    user_id = current_user.id
    
    # Delete all associated data
    db.execute("DELETE FROM user_sessions WHERE user_id = ?", (user_id,))
    db.execute("DELETE FROM user_logs WHERE user_id = ?", (user_id,))
    db.execute("DELETE FROM orders WHERE user_id = ?", (user_id,))
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    
    # Logout user
    logout_user()
    
    logger.info(f"User {user_id} deleted account (GDPR Right to Erasure)")
    
    return jsonify({'message': 'Account deleted successfully'})
```

## Severity

- **BLOCKER:** Storing PII in plain text, transmitting data without encryption, logging sensitive data
- **WARNING:** Missing data retention policy, incomplete data masking
- **INFO:** GDPR compliance features, detailed audit logging

## Referensi

- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [OWASP Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [GDPR Official Regulation](https://gdpr-info.eu/)
- [PCI-DSS Requirements](https://www.pcisecuritystandards.org/pci_security/)
