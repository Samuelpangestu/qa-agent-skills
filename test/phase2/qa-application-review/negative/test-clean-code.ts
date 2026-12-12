// Clean application code following all QA rules
import { Request, Response } from 'express';
import { Pool } from 'pg';
import { z } from 'zod';
import bcrypt from 'bcrypt';
import rateLimit from 'express-rate-limit';
import helmet from 'helmet';

const pool = new Pool();

// QA-PRD-002 COMPLIANT: Input validation schema
const userSchema = z.object({
  email: z.string().email(),
  name: z.string().min(1).max(100)
});

// QA-PRD-004 COMPLIANT: Retry logic with timeout
async function callWithRetry(url: string, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      const response = await fetch(url, { signal: AbortSignal.timeout(5000) });
      return response.json();
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await new Promise(resolve => setTimeout(resolve, Math.pow(2, i) * 1000));
    }
  }
}

// QA-SEC-002 COMPLIANT: Password hashing
export async function hashPassword(password: string): Promise<string> {
  return bcrypt.hash(password, 10);
}

// QA-SEC-003 COMPLIANT: Authorization middleware
export function requireRole(role: string) {
  return (req: Request, res: Response, next: Function) => {
    if (req.headers['x-role'] !== role) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    next();
  };
}

export async function getUser(req: Request, res: Response) {
  const userId = req.params.id;
  
  // QA-SEC-001 COMPLIANT: Parameterized query
  const query = 'SELECT * FROM users WHERE id = $1';
  
  try {
    const result = await pool.query(query, [userId]);
    res.json(result.rows);
  } catch (error) {
    res.status(500).json({ error: 'Internal server error' });
  }
}

export async function createUser(req: Request, res: Response) {
  // QA-PRD-002 COMPLIANT: Input validation with Zod
  const validation = userSchema.safeParse(req.body);
  
  if (!validation.success) {
    return res.status(400).json({ error: validation.error.errors });
  }
  
  const { email, name } = validation.data;
  
  // QA-PRD-002 COMPLIANT: Transaction handling
  const client = await pool.connect();
  try {
    await client.query('BEGIN');
    const query = 'INSERT INTO users (email, name) VALUES ($1, $2) RETURNING *';
    const result = await client.query(query, [email, name]);
    await client.query('COMMIT');
    res.status(201).json(result.rows[0]);
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}
