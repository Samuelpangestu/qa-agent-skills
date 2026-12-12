import { Request, Response } from 'express';
import * as winston from 'winston';

const logger = winston.createLogger({
  transports: [new winston.transports.Console()]
});

export async function processPayment(req: Request, res: Response) {
  const { creditCard, cvv, password } = req.body;

  logger.info(`Processing payment with card: ${creditCard}`);
  logger.info(`CVV: ${cvv}, Password: ${password}`);
  console.log(`User password is: ${password}`);

  res.json({ status: 'processed' });
}
