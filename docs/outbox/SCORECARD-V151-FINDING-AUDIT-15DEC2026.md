# v1.5.1 finding audit: consolidated 15 December 2026

**22 December continuation:** see [reconciliation receipt](SCORECARD-V151-RESUME-22DEC2026.md). The later closure's 13/18 aggregate is not reconciled to the source shards. Latest-summary universe remains 16 groups: TP10 + FP5 + non-rule1; rule-only diagnostic upper bound10/15=66.67%, not final lifecycle precision. Historical !647 inline findings must remain visible separately. Latest live heads and note90021 resolution have advanced; original-SHA adjudication is preserved below, not represented as current-source findings. Full semantic lab, exhaustive FN audit and Samuel validation remain incomplete. Verdict NO-GO.

**NO-GO provisional.** Integration only; no duplicate audit or developer writes. Source results are preserved below so temporary source paths are not required to recover findings. Summary groups, historical inline lifecycle, non-rule advice, and missed gold-set groups are separate units. FP stay in the applicable denominator; non-rule advice never enters TP. Severity measures only audited TP, never treats FP as severity-correct.

## Integration reconciliation

- Audit A: 9 summary groups = TP6 (2 qualified) + FP2 + non-rule1. Rule precision maximum 6/8=75%; cosmetic severity6/6. Inline7 includes historical findings and duplicates; never add all seven to latest-summary count.
- Audit B: latest !660–!663 TP2+FP2, 2/4=50%. With !647 latest plus its three additional target-version inline findings: TP4+FP4, 4/8=50%. Latest-only plus !647 is3/5=60%; that omits resolved inline FP and must be labeled accordingly. !647 remains outside official created-after-pin cohort.
- Audit C: latest !506 TP2+FP1, 2/3=66,67%; TP severity0/2. Historical90021 remains TP/BLOCKER at original SHA, now fixed, still unresolved; do not count as latest-summary FP.
- Legacy cohort bound14/16=87,5%; v22 bound13/16=81,25%. Preserve these as historical upper bounds, not final precision. Current summary universe A9+B4+C3=16 total groups. Rule-only universe is15 after excluding A non-rule; TP10+FP5=15, yielding diagnostic10/15=66,67% maximum. The extra FP in v22 is the A import FP, now already counted in A; never add it twice. No aggregate final lifecycle precision is certified.
- Three requested cross-shard missed: !659 BLOCKER, !506 BLOCKER, !647 WARNING. C additionally reports three WARNING; preserve all six confirmed groups, with final FN-rate unmeasured. Local diagnostic missed rates in annexes have their own gold subsets and are not full-cohort rates.
- Coverage valid11: original10+!647. 11/14=78,57% new-diff;11/15=73,33% activity;11/18=61,11% broad re-review. All below95%. Availability initial10/10=100%, expanded attempts11/11; missing/stale reviews are coverage gaps, not invented unavailable v1.5.1 attempts.

## Source Audit A (completed, preserved)

# Audit shard 501 !655–!659 — ai-review-compliance v1.5.1

Verdict: NO-GO. Read-only audit, no developer MR writes, no commit/push, no HB work. Evaluator Codex. Samuel has not validated this adjudication.
Policy SHA: 471e2c29935419257cbbd5030e445eb1007f127a. API snapshots and original upload images are in this directory; SHA256SUMS.json records evidence hashes. Current diff fetched through version IDs; historical versions returned state without_files, so original diffs reconstructed through repository compare(base, original head, straight=true), all compare_timeout=false and one changed file each. Original inline sources also fetched by position.head_sha.

## Pins

|MR|Summary note|Reviewed SHA|Diff version|Changed path (relative to project 501)|
|---|---|---|---|---|
|655|89939|f9046e0556644f416029897b8ebaacf7e064b0e0|66218|src/main/fixtures/cots/telkom-group/RenewalStepsTelkom.ts|
|656|89946|3fa4a80eb062c90c47f27060589564a913d82a80|66222|src/main/fixtures/cots/telkom-group/AuthSteps.ts|
|657|89951|6e7708dfa29c4007028934db4adf9efb8819cb45|66224|tests/speed/inadigital/cots/telkom-group/signing/individual-signing.spec.ts|
|658|89962|425197d4909c929ea00e39078edb8c3cc4df8d45|66229|src/main/fixtures/pertamina/registration/RegistrationStep.ts|
|659|89971|4401f03de640357c05d0a6330afb9ccf61bb0d71|66239|tests/speed/inadigital/cots/automationportal/pertamina/automation-portal/change-speciment.spec.ts|

All current version diffs are complete: one file/MR, 5 imports plus 7 modified click lines = 12 added lines, 7 deleted lines. No config/tag/assertion/default-timeout changes. Existing .first() calls are on assertions and outside new lines: not new R15 violations.

## Latest summary group adjudication

TP here means an observable basis exists for optional R7/R9/MR-FORMAT advice. It does not establish a lint failure or a mandatory correction. Rows marked qualified contain unsupported ancillary claims; the reported precision is an upper bound, not a clean pass.

|MR/group|Class|Actual → expected severity|Evidence|
|---|---|---|---|
|655/G1|TP qualified: title spacing; scope replacement unproven|SUGGESTION → SUGGESTION (MR-FORMAT/R7)|89939 quotes fix(TELKOM) :; space before colon visible. Folder-derived telkom-group replacement is not independently established as approved registry scope. Later platform note89990 proposes digitalsignatureapi-TELKOM, not proof of earlier registry state.|
|655/G2|TP cosmetic|SUGGESTION → SUGGESTION (CODE-QUALITY/R7)|New RenewalStepsTelkom.ts:11 imports {TIMEOUTS}; neighboring imports have inner spaces. No lint failure established. Inline89938 duplicates this group.|
|656/G1|TP qualified: title spacing/redundancy; mandatory scope subclaim unsupported|SUGGESTION → SUGGESTION (MR-FORMAT/R7)|89946 quotes fix(TELKOM) : fix add timeout to fix ... . Claim that scope must equal folder telkom-group has no policy/registry proof. Later platform90003 suggests digitalsignatureapi-TELKOM.|
|656/G2|TP cosmetic|SUGGESTION → SUGGESTION (CODE-QUALITY/R7)|AuthSteps.ts:11 new {TIMEOUTS}, neighboring imports spaced. Inline89944 duplicates. Generic Prettier/ESLint language is not demonstrated lint failure.|
|657/G1|FP: Markdown misinterpreted as identifier typo|SUGGESTION → no finding as written|89951 quotes _TIMEOUTS_.workflowTimeout from prose, not a fenced code literal. GET MR657?render_html=true yields <em>TIMEOUTS</em>.workflowTimeout. Summary itself quotes the same raw text; no description-edit system note in fetched history. Backticks would be optional documentation advice, not proof of typo.|
|658/G1|TP cosmetic|SUGGESTION → SUGGESTION (MR-FORMAT/R7)|89962 quotes repeated fix in title. Valid conventional format; optional brevity only.|
|659/G1|TP cosmetic|SUGGESTION → SUGGESTION (MR-FORMAT/R7)|89971 quotes fix(PERTAMINA): fix add timeout ... . Optional repeated-word cleanup.|
|659/G2|FP: unsupported import inconsistency/repair|SUGGESTION → no violation|change-speciment.spec.ts:10 imports config. At this exact SHA tsconfig.json:12 baseUrl=. ; config/index.ts:11 exports ./timeouts; config/timeouts.ts:35 exports TIMEOUTS and :52 defines workflowTimeout. MinionStep.ts:3 already uses same import. @src/main/constants is for other symbols, not proof TIMEOUTS belongs there. No dedicated paths.config entry required. Inline89969 duplicate. MAINTAINABILITY is not a registered severity_table ID; any legitimate style advice would need R7 mapping.|
|659/G3|NON-RULE conditional educational advice|SUGGESTION; no rule finding|89971 explains click timeout/actionability and conditional network waits. No observed race, slow response, missing wait, or violated rule established. Existing auto-retrying success assertions follow both clicks at38/54. Do not count this as TP detection. PLAYWRIGHT is not a registered severity_table ID.|

## Every AI inline note (system position-update notes excluded)

Seven inline AI notes, all resolved=true in snapshot. Current-summary duplicates must not enlarge the 9-group denominator. Historical TP comments whose imports are now fixed are stale as current findings, but correctly resolved, not stale-open retention defects.

|MR/note|Position SHA / file line|Classification at original SHA; lifecycle now|Severity|
|---|---|---|---|
|655/89938|f9046e0556644f416029897b8ebaacf7e064b0e0 / RenewalStepsTelkom.ts:11|TP cosmetic; resolved optional advice; G2 duplicate|SUGGESTION → SUGGESTION|
|656/89819|a41cd0261b05e9f82864d442554e638149c97ab9 / AuthSteps.ts:11|TP maintainability advice on five-level relative import; config alias replacement valid; fixed/stale now and resolved|SUGGESTION → SUGGESTION (R7)|
|656/89944|3fa4a80eb062c90c47f27060589564a913d82a80 / AuthSteps.ts:11|TP cosmetic; resolved; G2 duplicate|SUGGESTION → SUGGESTION|
|657/89870|dc0577a7aa4879c3392c9b61a188baf05afa93e7 / individual-signing.spec.ts:4|TP maintainability advice on six-level import; valid config replacement; fixed/stale now and resolved|SUGGESTION → SUGGESTION (R7)|
|658/89879|e2d2a45361d1d93227196bf5636e320eea6f77a4 / RegistrationStep.ts:17|TP qualified: deep relative import exists, BUT replacement example @src/config is hallucinated/unverified (maps to src/config, index absent); current import fixed to config, old comment resolved|SUGGESTION → SUGGESTION (R7) for concern only|
|659/89897|7c36d5fc318af95886ea2393d447f831ecdf53b1 / change-speciment.spec.ts:10|TP maintainability advice on seven-level import; @config/timeouts explicitly conditional on availability, not asserted to exist; fixed/stale now and resolved|SUGGESTION → SUGGESTION (R7)|
|659/89969|4401f03de640357c05d0a6330afb9ccf61bb0d71 / change-speciment.spec.ts:10|FP despite resolved=true; config is valid; latest G2 duplicate|SUGGESTION → no finding|

## FN audit

Confirmed FN-659-EVIDENCE (one violation group): R3/R14 BLOCKER.
- Changed lines38 and54 affect TC.PERTAMINA.039 canvas and TC.PERTAMINA.040 uploaded-image branches respectively; titles at29 and46 prove distinct affected scenarios.
- MR description supplies one screenshot. Downloaded original image shows All2/Passed2: SPECIMEN and PARAF variants of TC.039, both using canvas, source test line29. Zero TC.040/uploaded-image executions shown. No other execution evidence in all fetched MR notes/discussions (less than100, no additional page).
- Summary89971 explicitly states both039 and040 covered and screenshot sufficient. This contradicts the attachment. R3/R14 prohibits inferring one screenshot covers every scenario. Two missing TC.040 variants are one missing-evidence finding, not two FN groups.
- Correct review must request live execution evidence for TC.040 upload variants and avoid claiming full affected-scenario coverage. No developer-side action taken.

Other screenshot checks: !655 shows named grace-period scenario passed; !657 shows individual-signing scenario passed; !658 shows TC.PERTAMINA.002.2 passed. !656 image labels profile logout as .002.11 whereas source at reviewed SHA names same profile-logout body .002.B and calls changed login helper in beforeEach. This is a traceability caveat, not enough proof of absent execution or a second BLOCKER. Shared-helper consumer exhaustiveness and exact execution commit cannot be proven from screenshot alone; no unsupported all-consumers-covered claim is made.

No additional mandatory code violation proven in the 12 changed lines. Added TIMEOUTS resolves through same config files at all five SHAs (identical hashes); per-action timeout does not violate R18. No introduced literal credentials, SQL, catch, vacuous assertion or tag mutation. Unraised import cosmetics in !657/658/659 are optional advice, not required FN detections. Pre-existing code not promoted into new findings under REVIEW-SCOPE.

## Denominators / handoff

- Availability5/5; current reviewed-SHA diff inspection5/5, 5 changed files, 12 added /7 deleted lines. This is shard-only, not full-cohort or full-lab certification.
- Latest groups9/9 classified: 6 supported-core optional TP (2 qualified), 2 FP, 1 non-rule advice. Fixed9 denominator preserved. At least2/9 false groups. Non-rule advice1/9. Clean-rule precision upper bound6/(6+2)=75%; qualified title rows may lower it after strict atomic adjudication. Supported-core share of fixed9=6/9=66.67%, not a replacement precision definition. Do not drop FP or count educational advice as TP.
- Inline notes7/7 classified: supported concern6 (one hallucinated replacement), FP1; therefore concern-level precision upper bound6/7=85.71%, clean-comment precision at most5/7=71.43% if the invalid replacement fails its whole comment. Historical4 notes not mixed into latest-group denominator. Current inline instances3: TP2/FP1.
- Severity on supported-core latest TP6/6 SUGGESTION correct via severity_table at target SHA. Inline supported concerns6/6 SUGGESTION correct. FP expected severity is no finding, not a severity pass. MAINTAINABILITY/PLAYWRIGHT require mapping or exclusion; cannot directly lookup. R3/R14 FN expected BLOCKER. Thus six cosmetic severities are insufficient to declare severity/quality gates passed.
- Confirmed mandatory ground-truth groups1, detected0, FN1; missed BLOCKER1/1. If optional supported TP are included, known-ground-truth missed floor1/(6+1)=14.29%; strictly mandatory denominator1/1=100%. These conventions must not be mixed with the official full-cohort denominator. Missed-BLOCKER gate unequivocally FAIL regardless of convention.
- No lab detection/composite claim; outside shard. NO-GO on precision upper bound and missed BLOCKER. Unsupported scope/alias subclaims remain explicit, not silently absorbed into clean TP.

## Recommended reviewer fixes (not implemented)

1. Render Markdown before identifying symbol typos; suggest inline code formatting without asserting underscores are part of identifier.
2. Resolve baseUrl and root config/index.ts exports before claiming invalid config import; peers importing different symbols are not inconsistency evidence. Do not relocate valid centralized config.
3. Inventory changed scenario branches and parameterized variants, then compare each against actual attachment rows and human text. Partial screenshot evidence must not produce blanket Covered or approval without R3/R14.
4. Keep non-rule conditional advice out of rule-detection numerator; map real findings to registered severity IDs, never silently treat unknown labels as authoritative rules.
5. Do not require folder-derived MR scopes without registry evidence; verify suggested alias target exists before posting fix text (historical89879).

Links: https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/{iid}#note_{id}; sources use /-/blob/{full reviewed SHA}/{path}#L{line}. Policy https://github.com/Samuelpangestu/qa-agent-skills/blob/471e2c29935419257cbbd5030e445eb1007f127a/rules/review-checklist/r01-r21-review-policy.md .


## Source Audit B (completed, preserved)

**Verdict: NO-GO tetap.** Audit read-only selesai untuk !660–!663 dan !647; tidak ada commit/push, perubahan MR, akses mailbox, atau mutasi HB/281!466.

**Rekomendasi eligibility !647:** keluarkan dari cohort resmi berbasis **tanggal pembuatan MR sesudah pin**. Masukkan sebagai strata tambahan **review yang memakai v1.5.1**, tanpa mengganti denominator resmi secara retrospektif. Review terbaru !647 memang v1.5.1, bukan review v1.5.0 historis.

| MR | SHA yang diaudit | Summary note | Diff terverifikasi |
|---|---|---|---|
| !660 | `f96ef9b0d83a03061e058f2774cf985a2084f760` | [89923](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/660#note_89923) | 10 file; 13 perubahan baris, seluruhnya tag |
| !661 | `46232fa98057fc3b5eb655da5bd8479ebe1e51f2` | [89930](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/661#note_89930) | 19 file; 37 perubahan baris, seluruhnya tag |
| !662 | `a3b43210eadde47987baa012f577f164e0f632c8` | [89934](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/662#note_89934) | 39 file; 68 perubahan baris, seluruhnya tag |
| !663 | `6ad98ecc96079691e0bd8a0139a267bf888e2694` | [90098](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/663#note_90098) | 1 file baru, 64 baris |
| !647 | `8d1b15f2492b447217f6ce2c9e7bffa69e965808` | [90081](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_90081) | 8 file |

**Adjudikasi latest-summary dan salinan inline**

| MR / finding | Bukti komentar | Klasifikasi | Severity aktual → expected | Dasar |
|---|---|---|---|---|
| !660: verifikasi contract key | Summary 89923; inline [89921](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/660#note_89921) | **TP**, saran verifikasi | SUGGESTION → SUGGESTION | R4/R5 mengizinkan verifikasi registry yang belum tersedia. Bukan bukti `telkomsign` invalid. |
| !660: missing business assertions | Summary 89923; inline [89919](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/660#note_89919) | **FP: out-of-scope** | SUGGESTION → tidak ada finding baru | Normalisasi seluruh diff membuktikan hanya tag berubah; assertion dan flow pre-existing. Melanggar REVIEW-SCOPE. |
| !661 | Summary 89930 | **0 finding** | — | Seluruh perubahan hanya penambahan tag; semua baris tambahan memiliki combined run-suite tag. Rekomendasi summary sudah meminta verifikasi Jenkins/registry. |
| !662: wajib mengganti key menjadi `automationPortal` | Summary 89934; inline [89932](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/662#note_89932) | **FP + hallucinated requirement** | SUGGESTION → tidak boleh mewajibkan replacement | R4/R5 secara eksplisit melarang mengarang contract key dari folder. Downgrade severity tidak membetulkan klaim tersebut. |
| !663: unused `MAIL_PROVIDER` | Summary 90098 | **TP** | **WARNING → WARNING** | Deklarasi hanya muncul sekali; kedua pemanggilan memakai `detectMailProvider`. Dependency yang dipin memiliki `code.unusedDeclaration: warning`. |
| !647: spasi sebelum kolon judul | Summary 90081 | **TP** | SUGGESTION → SUGGESTION | Judul memang `feat(metelv2) : ...`; kosmetik R7/R9. |

**Koreksi ledger sebelumnya:** severity !663 pada note 90098 adalah **WARNING**, bukan SUGGESTION. WARNING didukung konfigurasi `web-test-core@2.46.0`, SHA `f22085973a8bad247e3edefa38d33a3c80a339cf`, `scripts/test-standards.config.json:189`.

**Komentar tambahan dan lifecycle**

| Komentar | Adjudikasi terhadap SHA posisinya | Perlakuan denominator |
|---|---|---|
| !647 [90064](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_90064), `sessionHelper.ts:34` | **FP untuk klaim pelanggaran R23.** `return null` merupakan sentinel fallback; caller melanjutkan pembacaan alternatif atau autentikasi baru. Tidak menelan assertion. | Tambahkan dalam ledger seluruh finding v1.5.1; sudah resolved. |
| !647 [90066](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_90066), `sessionHelper.ts:53` | **FP untuk klaim pelanggaran R23.** Kegagalan membaca cache ditangani lewat `null` dan login baru, yaitu explicit recovery. | Tambahkan dalam ledger seluruh finding v1.5.1; sudah resolved. |
| !647 [90068](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_90068), `sessionHelper.ts:86` | **TP/SUGGESTION untuk diagnostik.** `.catch(() => ({}))` menghilangkan detail parse error; log berikutnya hanya menampilkan status/kode. Bukan WARNING swallow tanpa recovery. | Tambahkan dalam ledger seluruh finding v1.5.1; sudah resolved. |
| !663 [90052](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/663#note_90052) | **TP/SUGGESTION historis** pada `b470fadaa47ddb41e066edebb09b721e378eda75`: provider berbeda pada baris 28/46. Sudah diperbaiki dan resolved. | Pisahkan dari latest-summary. Bukan stale aktif atau finding unused constant yang sama. |
| !647 [89329](https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/647#note_89329) | Pada `ba0ff3954bdfdf9a367469d171b515c9b5da99cf`, helper memang memakai kode sukses yang sama. Permintaan verifikasi bersifat kondisional, bukan bukti kode salah; resolved. | Historis sebelum v1.5.1; jangan masukkan mutu versi target. |

Semua inline yang ditemukan pada scope ini berstatus **resolved**. Tidak ditemukan thread stale aktif.

**Missed yang terkonfirmasi pada !647**

`auth/auth.ts:45–57` menjalankan password grant **sebelum** `preExtractionSnapshot()`, meskipun komentarnya menyatakan snapshot harus sebelum grant. Filter kemudian memakai cutoff tersebut pada baris 65–66.

Dependency v2.46.0 membuktikan `receivedAt = Date.now()` dan MailQA hanya menerima pesan dengan waktu **lebih besar** daripada cutoff. OTP yang tiba sebelum respons password selesai akan tersaring sebagai pesan lama.

Reproduksi terisolasi menggunakan **body fungsi filter dependency yang sebenarnya**: **2/2 assertion lolos**—snapshot sesudah pengiriman menolak pesan saat ini; snapshot sebelum pengiriman menerimanya. Tidak menjalankan API/mailbox. Klasifikasi: **FN WARNING**, risiko kegagalan bergantung timing; **bukan missed BLOCKER**.

**Numerator/denominator dua skenario**

Angka berikut hanya scope penugasan ini; bukan precision final seluruh cohort.

| Metrik latest-summary, dedup inline | A: !660–!663 | B: A + !647 |
|---|---:|---:|
| MR dengan review v1.5.1 | 4/4 | 5/5 |
| Finding groups | 4 | 5 |
| TP / seluruh group | **2/4 = 50%** | **3/5 = 60%** |
| FP / seluruh group | 2/4 | 2/5 |
| Severity benar pada TP | 2/2 | 3/3 |
| FN terkonfirmasi | 0 | **1 WARNING** |
| Missed teramati, FN/(TP+FN) | 0/2 | **1/4 = 25%** |
| Missed BLOCKER ditemukan | 0 | 0 |

Untuk menghindari hilangnya komentar !647 yang sudah resolved dari pengukuran, **ledger latest-summary ditambah tiga inline v1.5.1 !647** menghasilkan:

- Skenario A: **TP2 + FP2**, precision **2/4 = 50%**.
- Skenario B: **TP4 + FP4**, precision **4/8 = 50%**; severity TP **4/4**; missed teramati **1/(4+1) = 20%**.
- Finding historis !663/90052 tetap dicatat terpisah; tidak dicampur dengan latest-summary.

**Implikasi dan blocker integrasi:** dua FP menjaga batas atas precision cohort resmi pada **14/16 = 87,5%**. Menambahkan satu group latest-summary !647 hanya menaikkannya menjadi **15/17 = 88,24%**, tetap di bawah 95%; ini batas atas, bukan hasil adjudikasi scope role lain.

Eligibility !647 didukung tanggal pembuatan **14 Des 07:01:57Z**, sebelum pin **14 Des 16:27:42.320Z**, sementara note 90081 memakai v1.5.1 pada **15 Des 10:08:50Z**. Populasi berbasis versi harus menginventarisasi seluruh MR lama yang direview ulang, bukan hanya menambahkan !647 yang tersedia.

Registry live, isi screenshot evidence, dan full lab belum diverifikasi dalam scope ini. Karena itu angka nol missed BLOCKER merupakan hasil inspeksi statis, **belum cukup untuk menyatakan seluruh gate lolos**. Summary !661 juga salah menghitung 16 versus 19 file; !662 menyebut 31 versus 39 file. Kesalahan faktual ini dicatat terpisah tanpa mengarang FN per file.


## Source Audit C and coverage inventory (completed, preserved)

# Audit 281 !506 dan coverage v1.5.1

Evaluator: Codex/T3, snapshot 15 Dec 2026 11:17 UTC (18:17 WIB). Verdict: **NO-GO**. Audit read-only; tidak ada perubahan developer MR, commit, push, HB, atau akses nilai kredensial. Temuan di bawah untuk integrasi coordinator; tidak diposting ke GitLab.

## Sumber dan denominator

- Policy target qa-agent-skills `471e2c2` / v1.5.1, khususnya REVIEW-POLICY R4/R5/R12/R13/R17/R23/R24 dan execution-tags.md.
- MR https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/506
- Diff asli id **66267**, head **dcfd279673aa330b9c360689a53dff2212b855f0**.
- Diff terbaru id **66293**, head **2474f9343c473d95fa9ae118704e2e0d373e79e0**.
- Keduanya base/start **44179a54a1dafb0217efc53707b4b9597fc8d4e7**; masing-masing 19 file, tidak ada collapsed/too_large flag. Lima file binary image tidak dinilai secara visual. Empat belas file teks diperiksa statis; enam feature memuat 149 Scenario/Scenario Outline (2 login, 3 logout, 4 session, 34 decode, 49 QR, 57 SEAL). Bukan jumlah expanded example/pickle dan bukan bukti eksekusi live.
- Ada **4 komentar AI**: 1 summary terbaru (3 finding groups), 3 inline historis (masing-masing 1 finding). Jangan menghitung ulang lima lokasi assertion atau salinan inline menjadi lima finding groups dalam denominator 16 milik Hermes.
- Dependency benar: pom.xml menaikkan api-test-core ke **2.28.0**. Source release GitHub **7cbffea0f7d8cbf03943e68f5608f5d451e12e91** diperiksa, bukan asumsi API dari main terbaru.

## Adjudikasi seluruh komentar AI

|Note / unit|Klasifikasi|Severity aktual → semestinya|Bukti|
|---|---|---|---|
|90071 / G1 URL manipulation|TP sebagai saran maintainability; klaim kerusakan sekarang tidak terbukti|WARNING → SUGGESTION|CoreSteps.java:57 memang replace literal /v2/auth/login. Semua caller baru memasok endpoint itu. Alasan review bergantung perubahan /v3 masa depan, tanpa failure saat ini. Key BASE_URL_PERURI_CODE_CORE memang digunakan feature, jadi rekomendasi key bukan hallucination.|
|90071 / G2 exception handling|FP sebagai temuan kekurangan logging/error handling; enhancement opsional tidak membuktikan defect|SUGGESTION → tidak perlu finding|CoreSteps.java:85 sudah error(message,e), return false untuk fallback login. LoggerManager release 2.28.0:154-156 meneruskan Throwable ke Log4j. Class exception/stack trace sudah tersedia; R23 tidak menuntut rethrow bila explicit recovery ada. Membedakan outage dari invalid session boleh jadi perubahan desain, tetapi tidak dibuktikan perlu oleh komentar ini.|
|90071 / G3 weak assertions|TP deteksi status-only; mengandung rekomendasi sebagian salah|SUGGESTION → WARNING setidaknya untuk decode|Kelima lokasi benar-benar status-only: decode:214=200; qr:810=400, :906=<ExpectedStatus>; seal:1002=400, :1108=<ExpectedStatus>. AssertionSteps release:47-49 hanya meneruskan status; ApiClient:318-323 hanya statusCode(). Decode:205 menjanjikan successful decoding, padahal feature:122-143 menunjukkan kegagalan decode juga bisa HTTP 200. R17 menuntut pembuktian tujuan bisnis. Saran error.code/error.message untuk decode sukses adalah salah; gunakan success/publicData sesuai kontrak, bukan memaksa error.|
|90021 / original diff 66267|TP pelanggaran written tag-placement; kini fixed/stale, bukan FP historis|BLOCKER → BLOCKER menurut execution-tags.md|seal.feature lama:1 punya feature tag; :7 tidak punya combined scenario tag; :8 Scenario Outline. Seluruh 149 scenario lama tidak memiliki combined tag langsung, seluruh 149 terbaru memilikinya. Kalimat “Jenkins/QA Platform tidak akan mengeksekusi” tidak dibuktikan: Cucumber mewariskan feature tags; belum ada bukti selector QA Platform yang menolak inheritance. Pisahkan pelanggaran policy dari klaim runtime.|
|90023 / original diff 66267|TP assertion tidak membuktikan successful decode|SUGGESTION → WARNING|decode.feature:205-214 pada original dan latest hanya HTTP 200. Bukan fixed oleh commit baru.|
|90024 / original diff 66267|TP status-only di empat lokasi negatif|SUGGESTION → WARNING bila dimaknai membuktikan alasan penolakan tertentu|qr:810,906 dan seal:1002,1108 hanya status; tidak membuktikan alasan bisnis. Body/schema assertion boleh direkomendasikan tanpa mengarang error contract. Pada SHA terbaru tetap sama.|

Links: https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/506#note_90071 ; #note_90021 ; #note_90023 ; #note_90024.

**Skor lokal latest-summary**, untuk tiga group Hermes: TP **2**, FP **1**, sehingga precision **2/3=66.67%** dengan definisi temuan yang harus menunjuk kekurangan nyata. Severity benar **0/2** pada dua TP (URL terlalu tinggi, decode terlalu rendah). Jangan gabungkan skor ini dengan denominator seluruh cohort tanpa hasil role lain. Bila coordinator memperlakukan G2 sebagai enhancement valid, catat adjudication alternative TP dan hitung ulang; itu tetap tidak menyelamatkan severity atau missed-BLOCKER gate.

Historical note 90021 masih unresolved dan memiliki reply human **90076 “done”** pada 10:04 UTC. Summary terbaru menyebut no blocker tetapi tidak menjelaskan fixed status inline lama. Ini gap R12/lifecycle; jangan menambahkan 90021 sebagai FP summary baru. Note90023/90024 resolved otomatis saat pertama diposting (~08:57 UTC), namun assertion yang dikomentari masih lemah pada latest. Resolution metadata tidak membuktikan source fixed.

Summary juga menyatakan screenshot membuktikan live seluruh impacted scope dan evidence diperbarui setelah update; audit tidak menemukan commit-tested identifier atau timestamp screenshot dalam teks. Jangan gunakan klaim itu sebagai bukti eksekusi SHA latest. Teks command/scope/100% passed tersedia sehingga ini bukan otomatis missing-evidence BLOCKER. Quick Stats “18 files” berkontradiksi dengan header/diff19; angka kategori juga tidak konsisten. Ini kesalahan metadata, terpisah dari 3 finding groups.

## Missed issues pada SHA terbaru

**FN-B1: missed BLOCKER, fresh login tidak memasang token request.** ProjectClient.java:440-446 menerima token, menyimpan ke collectedData dan .env, tetapi tidak memanggil requestManager.setToken(token). Cabang cache valid justru memanggilnya pada :424. Ini menghambat protected flow saat cache kosong/expired dan request manager belum memiliki token yang valid.

Rantai source pada dependency release 2.28.0:
- RequestSteps.java:70-77, POST meneruskan ke ApiClient.postRequest(...,true).
- ApiClient.java:349-352 hanya membuat request dan menyimpan response; tidak mengekstrak/memasang token login.
- Utils.java:197-199 storeCollectedData hanya map.put, updateEnvFile hanya menulis file.
- RequestManager.java:177-179 menyusun Authorization dari field token, bukan collectedData/.env.
- session.feature:6-8 membutuhkan GET terautentikasi setelah helper login; request berikut cold login memakai token null atau token lama.

**Verifikasi offline:** `java /tmp/audit-281-506/ColdLoginAudit.java` PASS. Method loginToPeruriCodeCore disalin **utuh tanpa perubahan**, diverifikasi identik terhadap raw source latest; eksternal env/network/file/logger diganti stub dengan input sintetis. Cold branch keluar tanpa RequestManager token; warm branch memasangnya. Ini bukti control flow dan state, bukan eksekusi API live. Output: “COLD: fresh-login branch returned with RequestManager token unset; next authenticated request header = Bearer null”; “WARM: cached-login branch sets RequestManager token”.

**FN-W1: WARNING, schema logout tidak pernah digunakan.** File schema peruri-code/core/v2/logout.json ditambahkan, tetapi seluruh logout.feature tidak memiliki schema assertion (positive :13-15, negative :19-21 dan :31-33). R24 untuk schema existing berlaku. Jangan memaksa login/session success schema pada error body dengan bentuk berbeda.

**FN-W2: WARNING, skenario missing auth tetap meminta authenticated request.** session.feature:13-16 “Missing JWT” memakai GET, bukan GET_NO_AUTH; logout.feature:18-21 “Missing Authorization Header” memakai POST, bukan POST_NO_AUTH. RequestSteps release memilih isAuthenticated=true untuk GET/POST; RequestManager selalu menambahkan Authorization header bila true, termasuk saat nilai token null. Assertion dapat lolos karena token invalid atau request state lama, tanpa membuktikan header absen. Ini defect stimulus test, berbeda dari sekadar menambah body assertion.

**FN-W3: WARNING, successful login dapat hanya memvalidasi cache.** login.feature:5-9 memanggil helper yang bila cache valid melakukan GET /session dan return; assertion status/authenticated/schema tidak membuktikan POST /login baru terjadi (login dan session schema baru identik). Perlu dedicated uncached login untuk tujuan scenario tersebut.

Additional instances dari kategori assertion yang sudah terdeteksi (jangan otomatis buat group duplikat): decode.feature:396-416,419-439,442-462,513-534,537-557 menyebut key resolution/priority tetapi hanya success=true, tanpa privateData yang membuktikan dekripsi/kunci benar. QR:467-476 invalid rotation fallback dan SEAL:233-243 invalid shape fallback hanya status + image/png; tidak membuktikan default yang dijanjikan. Metadata/request helper tidak memvalidasi semantik itu.

Security follow-up: ProjectClient:417 dan CoreSteps:67 menulis token/header prefix pada info log. LoggerManager release meneruskan string langsung; level DEBUG memungkinkan info. Belum diklasifikasikan sebagai hardcoded credential; prefix bukan credential literal dan tidak ada nilai secret yang dibaca. Jangan hitung temuan tambahan ini sebagai missed BLOCKER final tanpa menetapkan applicability/security severity dan sensitivitas prefix.

**Missed denominator:** sekurangnya 4 distinct missed groups terkonfirmasi di atas (1 BLOCKER + 3 WARNING), di luar additional instances. Gold set semua defect belum exhaustive; jangan klaim final FN-rate atau zero missed. Dengan gold set subset 2 detected TP +4 missed, diagnostic subset missed=4/6, bukan angka cohort/final. Gate “tanpa missed BLOCKER” sudah **FAIL** oleh FN-B1, terlepas denominator lain.

## Coverage cohort sejak pin: denominator yang benar

Pin efektif adalah merge MR501!653 pada **2026-12-14T16:27:42.320Z**, commit07976a5573fbdb666c4bfcf9a36ae5d864602c44; dan MR281!504 pada **16:27:44.890Z**, commit93828964bb70add89625b7481b009254cb50453a. Waktu commit source 16:24:37/40 lebih awal dari merge. Sensitivity query mulai waktu commit hanya menambah dua MR pin itu sendiri, bukan developer MR tambahan.

Queries GET projects/{501,281}/merge_requests?scope=all&state=all&{created_after|updated_after}=<project pin>&per_page=100&page=1. Hasil tiap query <100, tidak ada halaman lanjutan. Final refresh updated_after sama dengan awal.

|Discovery window|501 raw|281 raw|Excluded|Developer eligible|
|---|---:|---:|---|---:|
|created_after|10|2|501!654,281!505 dummy|10|
|updated_after|19|3|501!648-652,!654 dan281!505 dummy|15|
|diff versions created after pin|12|2|501!585 hanya merge/approval, tidak ada diff baru|14|
|all relevant open-at-pin + new cohort|15 activity set +3 dormant API MR|—|same dummy exclusions|18|

Expanded developer activity set = existing10 + **501!647,!645,!585,!579;281!454**. Semua non-dummy. Empat dari lima punya diff baru setelah pin, sedangkan !585 tetap eligible bila re-review pin bump untuk MR masih open diterapkan. !454 ditutup setelah pin, sehingga tetap masuk retrospective opportunity denominator, tidak boleh dihilangkan hanya karena sekarang closed.

|MR tambahan|Latest summary note / rules|Head SHA|Status evidence|
|---|---|---|---|
|501!647|90081 /v1.5.1|8d1b15f2492b447217f6ce2c9e7bffa69e965808|Diff66301 15Dec10:04:58Z; valid latest review. Omitted from original10.|
|501!645|89702 /v1.5.0|9c7d513b0f3be53af1acbbeb8d9d57a65dba3fcf|Diff66064 15Dec03:26:34Z; stale rules, merged06:23:15Z.|
|501!579|88620 /v1.3.5|7b398dc091e90b284137fac04c0104f5dae3bf45|Diff66073 15Dec03:31:33Z; note reviews older4a43abec, stale rules+SHA, merged06:21:57Z.|
|501!585|89439 /v1.5.0 UNAVAILABLE|c00e3a59f4e8c1fed4d1b108bc97288392a8ddb4|Last diff14Dec09:14:20Z (pre-pin); merged15Dec06:23:24Z; no v1.5.1 catchup.|
|281!454|89678 /v1.5.0|4f1bb077db70a5bb3cfdc97d92d186f76a9e8578|Diff66044 15Dec02:46:51Z; stale rules; closed03:55:40Z.|

Additional query state=opened&created_before=<pin> finds 501!647 and **281!458,!453,!452**, the last three absent from updated_after because dormant. All non-draft, with stale reviews:
- 281!458 note87967 v1.3.5, head d1e0ed8c9d097dd20daa4d7a87fc60a29541ae15, last updated10Dec.
- 281!453 note85555 v0.2.0, head ae1dfb690156cc7657eba09b1e771fdefd835fd6, last updated03Dec.
- 281!452 note85492 “module unavailable”, head1de475eff7954e240b0c84fe7c66376c766585e4, last updated03Dec.

Coverage numerator **11** = original10 plus501!647, exact head and v1.5.1 available metadata. Therefore:
- Fixed sampling cohort:10/10=100%, valid only for that selected cohort.
- New/changed-diff opportunities since pin: **11/14=78.57%**, excludes merge-only585 and dormant452/453/458.
- Developer activity population since pin: **11/15=73.33%**.
- Broad policy re-review after pin population (open-at-pin plus new): **11/18=61.11%**; appropriate denominator for claiming all eligible MRs are compliant with pinned rules.

All expanded operational coverage definitions fail >=95%. Rules availability remains **11/11 on v1.5.1 review attempts verified**, not18/18; missing/stale attempts are coverage gaps, not fabricated UNAVAILABLE v1.5.1 runs. MR585/452 have actual historical unavailable markers, but those are older versions.

## Blockers untuk integrasi

1. FN-B1 missed BLOCKER terkonfirmasi; “no missed BLOCKER” gate FAIL.
2. Expanded coverage jauh di bawah95%; original “all developer MR since pin” wording perlu koreksi.
3. Severity mismatch pada latest API findings; optional catch classification harus dicatat konsisten di gold ledger.
4. Full lab, final cohort precision, exhaustive FN-rate, dan komposit tidak dinilai oleh scope ini. Tidak ada klaim GO.
5. Tidak ada Codex limit selama audit. Tidak ada perubahan repo; semua scratch evidence di /tmp/audit-281-506 untuk coordinator.

Source links tambahan: GitLab501 https://git.inadigital.co.id/qa/inadigital-web-test-automation-playwright/-/merge_requests/{iid}#note_{id}; GitLab281 https://git.inadigital.co.id/qa/api-test-automation/-/merge_requests/{iid}#note_{id}; dependency release https://github.com/peruri-qa/api-test-core/tree/7cbffea0f7d8cbf03943e68f5608f5d451e12e91 . Policy https://github.com/Samuelpangestu/qa-agent-skills/tree/471e2c2/rules .


## Integration source threads

- [Audit A](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:88f72c72-613f-42cf-ab1c-919f0cbae3fe)
- [Audit B](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:c839e7f8-b6d6-47fa-9283-44eda387df14)
- [Audit C](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:624220d8-aa1e-42d1-a61a-137a5c4fa88a)
- [Lab Gate](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:c372a152-dcc0-4345-a134-b7e64dfd4096)
- [Core Pipeline](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:75bca845-64b9-4f7c-8c71-8a28b292d66b)
- [Monitoring Loop Repair](t3-thread://v2/d82c517d-28cb-4881-b5a6-1573fa893fc2/mcp:395a8621-9701-4ff8-a5df-2095740dfde7)
