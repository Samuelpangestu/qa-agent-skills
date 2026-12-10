// Clean application code following all QA rules
import { Request, Response } from 'express';
import { Pool } from 'pg';
import { z } from 'zod';

const pool = new Pool();

// Input validation schema
const userSchema = z.object({
  email: z.string().email(),
  name: z.string().min(1).max(100)
});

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
  // QA-SEC-001 COMPLIANT: Input validation
  const validation = userSchema.safeParse(req.body);
  
  if (!validation.success) {
    return res.status(400).json({ error: validation.error.errors });
  }
  
  const { email, name } = validation.data;
  
  // QA-SEC-001 COMPLIANT: Parameterized query
  const query = 'INSERT INTO users (email, name) VALUES ($1, $2) RETURNING *';
  
  try {
    const result = await pool.query(query, [email, name]);
    res.status(201).json(result.rows[0]);
  } catch (error) {
    res.status(500).json({ error: 'Internal server error' });
  }
}
