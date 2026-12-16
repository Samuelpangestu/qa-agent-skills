interface Options {
  reasonValue?: string;
}
async function reject(page: Page, options: Options) {
  await minion.rejectRenewal(page, email,
    options.reasonValue ?? "other: Rejected by Example automation");
  const reasonPattern = new RegExp(
    options.reasonValue ?? 'Rejected by Example automation',
    'i'
  );
  await waitForEmailValue({ pattern: reasonPattern });
}
