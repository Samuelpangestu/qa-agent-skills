// Sample application code with SQL injection vulnerability
import { Request, Response } from 'express';
import { Pool } from 'pg';

const pool = new Pool();

export async function getUser(req: Request, res: Response) {
  const userId = req.params.id;
  
  // QA-SEC-001 VIOLATION: SQL injection vulnerability
  const query = `SELECT * FROM users WHERE id = ${userId}`;
  
  try {
    const result = await pool.query(query);
    res.json(result.rows);
  } catch (error) {
    res.status(500).json({ error: 'Internal server error' });
  }
}
