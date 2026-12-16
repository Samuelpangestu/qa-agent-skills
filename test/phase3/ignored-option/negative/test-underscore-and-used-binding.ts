type Opts = { internal?: string; _reserved?: string };

declare function use(value: string): void;

async function f(options: Opts = {}): Promise<void> {
  const { internal = "x", _reserved = "y" } = options;
  await use(internal);
}
