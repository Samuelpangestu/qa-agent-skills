type HandlerOptions = { provider?: string; subject?: string };

declare function send(provider: string, subject: string): Promise<void>;

async function handler({ provider = "mailqa", subject = "Login Verification" }: HandlerOptions): Promise<void> {
  await send("derived-provider", "Login Verification");
}
