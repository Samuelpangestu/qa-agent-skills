const config = { provider: "mailqa", account: undefined, subject: "Login Verification" };
const derived = { ...config, provider: "other" };
console.log(derived);
