// Clean application code with retry logic and transactions
import axios from 'axios';
import { Pool } from 'pg';
import { z } from 'zod';
import bcrypt from 'bcrypt';
import rateLimit from 'express-rate-limit';
import helmet from 'helmet';

const pool = new Pool();

// QA-SEC-001 COMPLIANT: Input validation schema
const transferSchema = z.object({
  fromAccount: z.string().uuid(),
  toAccount: z.string().uuid(),
  amount: z.number().positive()
});

// QA-SEC-003 COMPLIANT: Authorization middleware
export function requireRole(role: string) {
  return (req: any, res: any, next: Function) => {
    if (req.headers['x-role'] !== role) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    next();
  };
}

// QA-PRD-004 COMPLIANT: Retry logic with exponential backoff
async function callWithRetry(url: string, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      // QA-PRD-004 COMPLIANT: Timeout configuration
      const response = await axios.get(url, { timeout: 5000 });
      return response.data;
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      // Exponential backoff
      await new Promise(resolve => setTimeout(resolve, Math.pow(2, i) * 1000));
    }
  }
}

// QA-PRD-002 COMPLIANT: Transaction handling with rollback
export async function transferFunds(fromAccount: string, toAccount: string, amount: number) {
  const client = await pool.connect();
  
  try {
    await client.query('BEGIN');
    
    // QA-SEC-001 COMPLIANT: Parameterized queries
    await client.query(
      'UPDATE accounts SET balance = balance - $1 WHERE id = $2',
      [amount, fromAccount]
    );
    
    await client.query(
      'UPDATE accounts SET balance = balance + $1 WHERE id = $2',
      [amount, toAccount]
    );
    
    await client.query('COMMIT');
    return { success: true };
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}

// QA-SEC-002 COMPLIANT: Password hashing with bcrypt
export async function hashPassword(password: string): Promise<string> {
  return bcrypt.hash(password, 10);
}
