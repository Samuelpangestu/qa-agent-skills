type LoginOptions = { provider?: string; account?: string; subject?: string };

declare function getOtpFromEmail(provider: string, email: string, account: string | undefined, subject: string): Promise<void>;

async function login(options: LoginOptions = {}): Promise<void> {
  const {
    provider = "mailqa",
    account = undefined,
    subject = "Login Verification",
  } = options;

  await getOtpFromEmail(provider, "user@example.invalid", account, subject);
}
