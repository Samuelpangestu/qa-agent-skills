// Sample application code without input validation
import { Request, Response } from 'express';

export async function createUser(req: Request, res: Response) {
  const { email, name } = req.body;
  
  // QA-SEC-001 VIOLATION: No input validation
  // QA-SEC-001 VIOLATION: No XSS protection
  const user = {
    email: email,
    name: name
  };
  
  await database.save(user);
  res.json({ success: true });
}
