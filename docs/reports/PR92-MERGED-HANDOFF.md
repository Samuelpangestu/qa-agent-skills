# PR#92 MERGED — v1.5.0 Availability Diagnostic (Residual Closure f530d780)

**Date:** 2026-12-14 11:03 WIB
**SHA:** a3e4299 (main)
**Status:** MERGED, branch deleted, tree clean

## Actions
| Action | Result |
|--------|--------|
| Merge PR#92 | MERGED a3e4299 |
| Branch cleanup | docs/v150-availability-fix-report deleted (remote+local) |
| Tree | Clean |

## Artifacts
- `docs/reports/v150-availability-fix.md` (+135)
- `outbox/v150-availability-diagnostic-14dec2026.md` (+33)

## Key Finding
Tag v1.5.0 never created — release checklist step skipped. All v1.5.0 code on main, changelog+plugin.json bumped, consumer pins set, but `git tag -a v1.5.0` never executed. Fix requires Pingu/Samuel: `git tag -a v1.5.0 5a8b9a7 && git push origin v1.5.0`.

## Constraints
- No v1.5.1/v1.5.2
- No retagging
- HB freeze, severity architecture intact
- 281!466, #16, #45-#92, dec9c39, tests/round2 untouched
