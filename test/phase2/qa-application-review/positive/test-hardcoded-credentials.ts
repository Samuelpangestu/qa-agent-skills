// Sample application code with hardcoded credentials
import { Request, Response } from 'express';

const API_KEY = 'sk-1234567890abcdef';
const DB_PASSWORD = 'supersecretpassword123';

export async function connectToDatabase(req: Request, res: Response) {
  // QA-SEC-002 VIOLATION: Hardcoded credentials
  const connection = await Database.connect({
    host: 'localhost',
    user: 'admin',
    password: DB_PASSWORD
  });
  
  res.json({ status: 'connected' });
}
