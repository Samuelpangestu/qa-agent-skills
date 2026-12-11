// R26: SQL injection - string concatenation in query
export function deleteUser(userId: string) {
  // SQL injection vulnerability - should be BLOCKER per R26
  const query = `DELETE FROM users WHERE id = '${userId}'`;
  return db.execute(query);
}

export function findUser(email: string) {
  // Another SQL injection - should be BLOCKER per R26
  const query = 'SELECT * FROM users WHERE email = \'' + email + '\'';
  return db.execute(query);
}
