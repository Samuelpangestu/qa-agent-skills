import { Request, Response } from 'express';
import { Pool } from 'pg';

const pool = new Pool();

export async function getUserProfile(req: Request, res: Response) {
  const userId = req.params.id;
  const query = 'SELECT * FROM users WHERE id = $1';
  const result = await pool.query(query, [userId]);
  res.json(result.rows[0]);
}

export async function updateUserProfile(req: Request, res: Response) {
  const userId = req.params.id;
  const { name, email } = req.body;
  const query = 'UPDATE users SET name = $1, email = $2 WHERE id = $3';
  await pool.query(query, [name, email, userId]);
  res.json({ success: true });
}

export async function deleteUser(req: Request, res: Response) {
  const userId = req.params.id;
  await pool.query('DELETE FROM users WHERE id = $1', [userId]);
  res.json({ deleted: true });
}
