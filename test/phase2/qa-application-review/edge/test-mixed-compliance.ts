import { Request, Response } from 'express';
import { Pool } from 'pg';
import { z } from 'zod';

const pool = new Pool();

const orderSchema = z.object({
  productId: z.string().uuid(),
  quantity: z.number().int().positive()
});

export async function createOrder(req: Request, res: Response) {
  const validation = orderSchema.safeParse(req.body);
  if (!validation.success) {
    return res.status(400).json({ error: validation.error.errors });
  }
  const { productId, quantity } = validation.data;
  const query = 'INSERT INTO orders (product_id, quantity) VALUES ($1, $2) RETURNING *';
  try {
    const result = await pool.query(query, [productId, quantity]);
    res.status(201).json(result.rows[0]);
  } catch (error) {
    res.status(500).json({ error: 'Internal server error' });
  }
}

export async function getOrder(req: Request, res: Response) {
  const orderId = req.params.id;
  const query = 'SELECT * FROM orders WHERE id = $1';
  const result = await pool.query(query, [orderId]);
  if (result.rows.length === 0) {
    return res.status(404).json({ error: 'Order not found' });
  }
  res.json(result.rows[0]);
}
