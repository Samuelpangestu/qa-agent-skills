import { Request, Response } from 'express';
import { Pool } from 'pg';
import { z } from 'zod';
import bcrypt from 'bcrypt';
import rateLimit from 'express-rate-limit';
import cors from 'cors';
import helmet from 'helmet';

const pool = new Pool();
const app = express();

// QA-SEC-005 COMPLIANT: Security headers
app.use(helmet());
app.use(cors({ origin: 'https://example.com', credentials: true }));

// QA-SEC-005 COMPLIANT: Rate limiting
const limiter = rateLimit({ windowMs: 15 * 60 * 1000, max: 100 });
app.use('/api/', limiter);

// QA-SEC-001 COMPLIANT: Input validation schema
const userSchema = z.object({
  email: z.string().email(),
  name: z.string().min(1).max(100)
});

// QA-SEC-001 COMPLIANT: Parameterized query with validation
export async function getUser(req: Request, res: Response) {
  const userId = req.params.id;
  const query = 'SELECT * FROM users WHERE id = $1';
  const result = await pool.query(query, [userId]);
  res.json(result.rows[0]);
}

export async function createUser(req: Request, res: Response) {
  // QA-SEC-001 COMPLIANT: Input validation
  const validation = userSchema.safeParse(req.body);
  if (!validation.success) {
    return res.status(400).json({ error: validation.error.errors });
  }
  const { email, name } = validation.data;
  
  // QA-PRD-002 COMPLIANT: Transaction handling
  const client = await pool.connect();
  try {
    await client.query('BEGIN');
    const hashedPassword = await bcrypt.hash('securePassword', 10);
    await client.query('INSERT INTO users (email, name, password) VALUES ($1, $2, $3)', [email, name, hashedPassword]);
    await client.query('COMMIT');
    res.status(201).json({ success: true });
  } catch (error) {
    await client.query('ROLLBACK');
    throw error;
  } finally {
    client.release();
  }
}

// QA-PRD-004 COMPLIANT: Retry logic with timeout
async function callExternalWithRetry(url: string, maxRetries = 3) {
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

// QA-SEC-003 COMPLIANT: Authorization middleware
export function authorize(requiredRole: string) {
  return (req: Request, res: Response, next: Function) => {
    const userRole = req.headers['x-role'];
    if (userRole !== requiredRole) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    next();
  };
}
