// Sample application code without transaction handling
import { Pool } from 'pg';

const pool = new Pool();

export async function transferFunds(fromAccount: string, toAccount: string, amount: number) {
  // QA-PRD-002 VIOLATION: No transaction handling
  // QA-PRD-002 VIOLATION: No rollback on failure
  
  await pool.query(`UPDATE accounts SET balance = balance - ${amount} WHERE id = '${fromAccount}'`);
  await pool.query(`UPDATE accounts SET balance = balance + ${amount} WHERE id = '${toAccount}'`);
  
  return { success: true };
}
