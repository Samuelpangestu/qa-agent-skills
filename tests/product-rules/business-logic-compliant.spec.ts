import { test, expect } from '@playwright/test';

const VALID_TRANSITIONS: Record<string, string[]> = {
  pending: ['processing', 'cancelled'],
  processing: ['shipped', 'cancelled'],
  shipped: ['delivered'],
  delivered: [],
  cancelled: [],
};

function isValidTransition(currentStatus: string, newStatus: string): boolean {
  return VALID_TRANSITIONS[currentStatus]?.includes(newStatus) ?? false;
}

function validateDiscount(subtotal: number, discount: number, hasExistingDiscount: boolean): void {
  if (discount < 0) {
    throw new Error('Discount cannot be negative');
  }
  if (discount > subtotal * 0.5) {
    throw new Error('Discount cannot exceed 50% of subtotal');
  }
  if (hasExistingDiscount) {
    throw new Error('Cannot stack discounts');
  }
}

function calculateShippingCost(subtotal: number, country: string, shippingMethod: string, weight: number): number {
  if (subtotal >= 100) {
    return 0;
  }
  if (country !== 'US') {
    return 15 + weight * 2;
  }
  if (shippingMethod === 'express') {
    return 25;
  }
  return 10;
}

test.describe('Order Workflow - QA-PRD-001 Compliant', () => {
  test('valid workflow transition from pending to processing', async () => {
    const currentStatus = 'pending';
    const newStatus = 'processing';
    expect(isValidTransition(currentStatus, newStatus)).toBe(true);
  });

  test('invalid workflow transition from pending to delivered', async () => {
    const currentStatus = 'pending';
    const newStatus = 'delivered';
    expect(isValidTransition(currentStatus, newStatus)).toBe(false);
  });

  test('valid workflow transition from processing to shipped', async () => {
    const currentStatus = 'processing';
    const newStatus = 'shipped';
    expect(isValidTransition(currentStatus, newStatus)).toBe(true);
  });

  test('valid workflow transition from shipped to delivered', async () => {
    const currentStatus = 'shipped';
    const newStatus = 'delivered';
    expect(isValidTransition(currentStatus, newStatus)).toBe(true);
  });

  test('cannot transition from delivered state', async () => {
    const currentStatus = 'delivered';
    const newStatus = 'processing';
    expect(isValidTransition(currentStatus, newStatus)).toBe(false);
  });

  test('cannot transition from cancelled state', async () => {
    const currentStatus = 'cancelled';
    const newStatus = 'processing';
    expect(isValidTransition(currentStatus, newStatus)).toBe(false);
  });
});

test.describe('Business Rule - Discount Validation - QA-PRD-001 Compliant', () => {
  test('rejects negative discount', async () => {
    expect(() => validateDiscount(100, -10, false)).toThrow('Discount cannot be negative');
  });

  test('rejects discount exceeding 50% of subtotal', async () => {
    expect(() => validateDiscount(100, 60, false)).toThrow('Discount cannot exceed 50% of subtotal');
  });

  test('rejects stacking discounts on already discounted order', async () => {
    expect(() => validateDiscount(100, 20, true)).toThrow('Cannot stack discounts');
  });

  test('accepts valid discount within limits', async () => {
    expect(() => validateDiscount(100, 30, false)).not.toThrow();
  });

  test('accepts discount at exactly 50% boundary', async () => {
    expect(() => validateDiscount(100, 50, false)).not.toThrow();
  });

  test('accepts zero discount', async () => {
    expect(() => validateDiscount(100, 0, false)).not.toThrow();
  });
});

test.describe('Edge Case - Shipping Cost - QA-PRD-001 Compliant', () => {
  test('free shipping for orders over $100', async () => {
    expect(calculateShippingCost(150, 'US', 'standard', 5)).toBe(0);
  });

  test('free shipping at exactly $100 boundary', async () => {
    expect(calculateShippingCost(100, 'US', 'standard', 5)).toBe(0);
  });

  test('international shipping cost calculation', async () => {
    expect(calculateShippingCost(50, 'ID', 'standard', 3)).toBe(21);
  });

  test('express shipping cost for domestic orders under $100', async () => {
    expect(calculateShippingCost(50, 'US', 'express', 3)).toBe(25);
  });

  test('standard shipping cost for domestic orders under $100', async () => {
    expect(calculateShippingCost(50, 'US', 'standard', 3)).toBe(10);
  });

  test('international express shipping still uses international rate when under $100', async () => {
    expect(calculateShippingCost(50, 'ID', 'express', 3)).toBe(21);
  });
});
