import express from 'express';

const app = express();

app.get('/api/data', (req, res) => {
  res.json({ data: 'sample' });
});

app.post('/api/submit', (req, res) => {
  res.json({ received: true });
});

app.delete('/api/item/:id', (req, res) => {
  res.json({ deleted: true });
});

export default app;
