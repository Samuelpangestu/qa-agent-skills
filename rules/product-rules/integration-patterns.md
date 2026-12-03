---
id: QA-PRD-004
title: "Integration Patterns Standards"
category: product-rules
severity: WARNING
domains: api, web
public: true
last_updated: 2026-12-04
source: Integration patterns, API design best practices
---

# QA-PRD-004: Integration Patterns Standards

## Deskripsi

Standar integration patterns untuk third-party services dan APIs. Rule ini mencakup retry logic, circuit breakers, timeout handling, dan graceful degradation.

## Kapan Berlaku

- Saat mengintegrasikan third-party APIs
- Saat mengimplementasi external service calls
- Saat mendesain resilient systems
- Saat mengimplementasi fallback mechanisms

## Cara Patuh

### 1. Retry Logic (BLOCKER)

**BLOCKER:** Implementasi retry logic untuk transient failures.

**❌ SALAH:**
```javascript
// No retry logic
async function callExternalAPI() {
  return await fetch('https://api.example.com/data');
}
```

**✅ BENAR:**
```javascript
// Retry logic with exponential backoff
async function callExternalAPI(retries = 3, delay = 1000) {
  for (let i = 0; i < retries; i++) {
    try {
      const response = await fetch('https://api.example.com/data');
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return await response.json();
    } catch (error) {
      if (i === retries - 1) throw error;
      
      // Exponential backoff
      await new Promise(resolve => 
        setTimeout(resolve, delay * Math.pow(2, i))
      );
    }
  }
}
```

### 2. Circuit Breaker Pattern (RECOMMENDED)

**RECOMMENDED:** Gunakan circuit breaker untuk prevent cascade failures.

**✅ BENAR:**
```javascript
class CircuitBreaker {
  constructor(failureThreshold = 5, resetTimeout = 60000) {
    this.failureCount = 0;
    this.failureThreshold = failureThreshold;
    this.resetTimeout = resetTimeout;
    this.state = 'CLOSED'; // CLOSED, OPEN, HALF_OPEN
    this.lastFailureTime = null;
  }
  
  async call(fn) {
    if (this.state === 'OPEN') {
      if (Date.now() - this.lastFailureTime >= this.resetTimeout) {
        this.state = 'HALF_OPEN';
      } else {
        throw new Error('Circuit breaker is OPEN');
      }
    }
    
    try {
      const result = await fn();
      this.onSuccess();
      return result;
    } catch (error) {
      this.onFailure();
      throw error;
    }
  }
  
  onSuccess() {
    this.failureCount = 0;
    this.state = 'CLOSED';
  }
  
  onFailure() {
    this.failureCount++;
    this.lastFailureTime = Date.now();
    
    if (this.failureCount >= this.failureThreshold) {
      this.state = 'OPEN';
    }
  }
}

// Usage
const paymentBreaker = new CircuitBreaker();

async function processPayment(paymentData) {
  return await paymentBreaker.call(() => 
    paymentGateway.charge(paymentData)
  );
}
```

### 3. Timeout Handling (BLOCKER)

**BLOCKER:** Set timeouts untuk external API calls.

**❌ SALAH:**
```javascript
// No timeout
async function fetchData() {
  return await fetch('https://api.example.com/data');
  // Could hang indefinitely
}
```

**✅ BENAR:**
```javascript
// Timeout handling
async function fetchData(timeout = 5000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch('https://api.example.com/data', {
      signal: controller.signal
    });
    clearTimeout(timeoutId);
    return await response.json();
  } catch (error) {
    clearTimeout(timeoutId);
    if (error.name === 'AbortError') {
      throw new Error('Request timeout');
    }
    throw error;
  }
}
```

### 4. Graceful Degradation (RECOMMENDED)

**RECOMMENDED:** Implementasi fallback mechanisms saat service unavailable.

**❌ SALAH:**
```javascript
// No fallback
async function getRecommendations(userId) {
  return await recommendationService.get(userId);
  // If service is down, entire feature fails
}
```

**✅ BENAR:**
```javascript
// Graceful degradation
async function getRecommendations(userId) {
  try {
    return await recommendationService.get(userId);
  } catch (error) {
    console.error('Recommendation service failed:', error);
    
    // Fallback to cached data
    const cached = await cache.get(`recommendations:${userId}`);
    if (cached) {
      return cached;
    }
    
    // Fallback to default recommendations
    return getDefaultRecommendations();
  }
}
```

### 5. Idempotency (RECOMMENDED)

**RECOMMENDED:** Implementasi idempotency keys untuk prevent duplicate operations.

**✅ BENAR:**
```javascript
// Idempotency key
async function createPayment(paymentData) {
  const idempotencyKey = generateIdempotencyKey();
  
  return await paymentGateway.charge({
    ...paymentData,
    idempotency_key: idempotencyKey
  });
}

function generateIdempotencyKey() {
  return `${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
}
```

### 6. Rate Limiting Awareness (RECOMMENDED)

**RECOMMENDED:** Respect third-party API rate limits.

**✅ BENAR:**
```javascript
class RateLimiter {
  constructor(maxRequests, timeWindow) {
    this.maxRequests = maxRequests;
    this.timeWindow = timeWindow;
    this.requests = [];
  }
  
  async acquire() {
    const now = Date.now();
    this.requests = this.requests.filter(
      time => now - time < this.timeWindow
    );
    
    if (this.requests.length >= this.maxRequests) {
      const oldestRequest = this.requests[0];
      const waitTime = this.timeWindow - (now - oldestRequest);
      await new Promise(resolve => setTimeout(resolve, waitTime));
    }
    
    this.requests.push(now);
  }
}

// Usage
const apiLimiter = new RateLimiter(100, 60000); // 100 requests per minute

async function callAPI() {
  await apiLimiter.acquire();
  return await fetch('https://api.example.com/data');
}
```

## Severity

- **BLOCKER:** Missing retry logic, missing timeout handling
- **WARNING:** Missing circuit breaker, missing graceful degradation
- **INFO:** Using idempotency keys, advanced rate limiting

## Referensi

- [Circuit Breaker Pattern](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Retry Pattern](https://docs.microsoft.com/en-us/azure/architecture/patterns/retry)
- [Idempotency in APIs](https://stripe.com/docs/api/idempotent_requests)
- [Rate Limiting Strategies](https://stripe.com/blog/rate-limiters)
