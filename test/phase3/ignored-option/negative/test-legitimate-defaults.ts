type RenderOptions = { width?: number; label?: string; tag?: string | undefined };

declare function render(width: number, label: string, tag: string | undefined): void;

async function show(options: RenderOptions = {}): Promise<void> {
  const {
    width = 100,
    label = "default",
    tag = undefined,
  } = options;

  const summary = `width=${width} label=${label} tag=${tag}`;
  console.log(summary, "default", 100);
  render(width, label, tag);
}
