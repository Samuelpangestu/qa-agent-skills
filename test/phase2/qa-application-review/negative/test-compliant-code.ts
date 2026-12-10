// Clean application code with retry logic and transactions
import axios from 'axios';
import { Pool } from 'pg';

const pool = new Pool();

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
    
    // QA-PRD-002 COMPLIANT: Parameterized queries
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
