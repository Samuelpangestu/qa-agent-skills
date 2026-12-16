type SendOptions = {
  provider?: string;
  subject?: string;
  account?: string;
  locale?: string;
};

declare function detectMailProvider(email: string): string;
declare function sendOtpEmail(provider: string, subject: string, account: string | undefined, message: string): Promise<void>;

async function sendOtp(options: SendOptions = {}): Promise<void> {
  const {
    provider = "mailqa",
    subject = "Login Verification",
    account = undefined,
    locale = "id-ID",
  } = options;

  const resolved = detectMailProvider("user@example.invalid");
  const message = `locale=${locale}`;
  await sendOtpEmail(provider, "Login Verification", undefined, message);
}
