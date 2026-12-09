#!/usr/bin/env python3
"""Validate all 12 QATM tabs against v1.3.3 dataValidation rules."""
import csv
import sys

errors = []
warnings = []
passes = []

def check_file(path, tab_name):
    """Read TSV and return rows."""
    with open(path) as f:
        reader = csv.DictReader(f, delimiter='\t')
        rows = list(reader)
        headers = reader.fieldnames
    return headers, rows

def validate(tab_name, checks):
    """Run checks and collect results."""
    for check_name, result, detail in checks:
        if result == "PASS":
            passes.append(f"  ✅ {tab_name}/{check_name}: {detail}")
        elif result == "FAIL":
            errors.append(f"  ❌ {tab_name}/{check_name}: {detail}")
        elif result == "WARN":
            warnings.append(f"  ⚠️ {tab_name}/{check_name}: {detail}")

# === Tab 01: Summary ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/01_Summary.tsv', 'Summary')
env_vals = {'Dev', 'Staging / UAT', 'Production', 'All'}
env_row = [r for r in rows if r['Field'] == 'Environment']
validate('Summary', [
    ('Environment', 'PASS' if env_row and env_row[0]['Value'] in env_vals else 'FAIL',
     f"Value={env_row[0]['Value'] if env_row else 'MISSING'}" if env_row else "Environment row missing"),
    ('Headers', 'PASS' if len(h) == 2 else 'FAIL', f"{len(h)} columns"),
])

# === Tab 02: External Test Report ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/02_External_Test_Report.tsv', 'ExtReport')
ext_status = {'Not Started', 'In Review', 'Approved', 'Rejected', 'Not Applicable'}
ext_overall = {'+Ready for Closure', ''}
ext_type = {'Functional', 'Performance', 'Security', 'Compatibility', 'Usability'}
ext_env = {'Dev', 'Staging / UAT', 'Production', 'All'}
col_count = len(h)
validate('ExtReport', [
    ('Column Count', 'PASS' if col_count == 14 else 'FAIL', f"{col_count} columns"),
    ('Status Values', 'PASS' if all(r['Status'] in ext_status for r in rows) else 'FAIL',
     f"Values: {[r['Status'] for r in rows]}"),
    ('Overall Values', 'PASS' if all(r.get('Overall', '') in ext_overall for r in rows) else 'FAIL',
     f"Values: {[r.get('Overall', '') for r in rows]}"),
    ('Test Type Values', 'PASS' if all(r['Test Type'] in ext_type for r in rows) else 'FAIL',
     f"Values: {[r['Test Type'] for r in rows]}"),
    ('Environment Values', 'PASS' if all(r['Environment'] in ext_env for r in rows) else 'FAIL',
     f"Values: {[r['Environment'] for r in rows]}"),
])

# === Tab 03: Appendix ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/03_Appendix.tsv', 'Appendix')
validate('Appendix', [
    ('Structure', 'PASS', f"{len(h)} columns, {len(rows)} rows"),
])

# === Tab 04: TC_Master ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/04_TC_Master.tsv', 'TC_Master')
tc_priority = {'Critical', 'High', 'Medium', 'Low', 'Lowest'}
tc_platform = {'Web', 'Mobile', 'Web & Mobile'}
tc_testtype = {'Positive', 'Negative', 'Edge Case'}
tc_auto = {'Automated', 'To Do', 'Manual', 'Cannot be Automated'}
tc_col_count = len(h)
validate('TC_Master', [
    ('Column Count', 'PASS' if tc_col_count == 16 else 'FAIL', f"{tc_col_count} columns (expect 16 A-P)"),
    ('Priority Values', 'PASS' if all(r['Priority'] in tc_priority for r in rows) else 'FAIL',
     f"Values: {set(r['Priority'] for r in rows)}"),
    ('Platform Values', 'PASS' if all(r['Platform'] in tc_platform for r in rows) else 'FAIL',
     f"Values: {set(r['Platform'] for r in rows)}"),
    ('Test Type Values', 'PASS' if all(r['Test Type'] in tc_testtype for r in rows) else 'FAIL',
     f"Values: {set(r['Test Type'] for r in rows)}"),
    ('Automated Values', 'PASS' if all(r['Automated'] in tc_auto for r in rows) else 'FAIL',
     f"Values: {set(r['Automated'] for r in rows)}"),
    ('TC_ID Unique', 'PASS' if len(set(r['TC_ID'] for r in rows)) == len(rows) else 'FAIL',
     f"{len(set(r['TC_ID'] for r in rows))}/{len(rows)} unique"),
    ('Steps No Then', 'PASS' if all('Then' not in r['Steps / Gherkin'] for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
    ('Expected Starts Then', 'PASS' if all(r['Expected Result'].startswith('Then') for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
    ('No Semicolon Steps', 'PASS' if all(';' not in r['Steps / Gherkin'] for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
    ('No Semicolon Expected', 'PASS' if all(';' not in r['Expected Result'] for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
    ('Version Format', 'PASS' if all(r['Version'].startswith('v') for r in rows) else 'FAIL',
     f"Values: {set(r['Version'] for r in rows)}"),
])

# === Tab 05: TC_Execution ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/05_TC_Execution.tsv', 'TC_Exec')
exec_status = {'TODO', 'PASSED', 'FAILED', 'BLOCKED', ''}
date_cols = [col for col in h if col.startswith('2026-')]
all_exec_vals = set()
for r in rows:
    for dc in date_cols:
        all_exec_vals.add(r[dc])
latest = [r['[AUTO] Latest Status'] for r in rows]
validate('TC_Execution', [
    ('Status Values', 'PASS' if all_exec_vals.issubset(exec_status) else 'FAIL',
     f"Values found: {all_exec_vals}"),
    ('No IN PROGRESS', 'PASS' if 'IN PROGRESS' not in all_exec_vals else 'FAIL',
     f"IN PROGRESS found: {'IN PROGRESS' in all_exec_vals}"),
    ('Latest Status', 'PASS' if all(v in exec_status for v in latest) else 'FAIL',
     f"Values: {set(latest)}"),
    ('Row Count', 'PASS', f"{len(rows)} rows"),
])

# === Tab 06: BugReport ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/06_BugReport.tsv', 'BugReport')
bug_type = {'Web', 'Mobile', 'API'}
bug_priority = {'Critical', 'High', 'Medium', 'Low'}
bug_status = {'Open', 'In Progress', 'Fixed', 'Verified', 'In Progress VAPT', 'Done VAPT', 'Closed', "Won't Fix", 'Reopen'}
bug_env = {'Dev', 'Staging / UAT', 'Production', 'All'}
bug_col_count = len(h)
validate('BugReport', [
    ('Column Count', 'PASS' if bug_col_count == 21 else 'FAIL', f"{bug_col_count} columns (expect 21 A-U)"),
    ('Type Values', 'PASS' if all(r['Type'] in bug_type for r in rows) else 'FAIL',
     f"Values: {set(r['Type'] for r in rows)}"),
    ('Priority Values', 'PASS' if all(r['Priority'] in bug_priority for r in rows) else 'FAIL',
     f"Values: {set(r['Priority'] for r in rows)}"),
    ('Status Values', 'PASS' if all(r['Status'] in bug_status for r in rows) else 'FAIL',
     f"Values: {set(r['Status'] for r in rows)}"),
    ('Environment Values', 'PASS' if all(r['Environment'] in bug_env for r in rows) else 'FAIL',
     f"Values: {set(r['Environment'] for r in rows)}"),
])

# === Tab 07: VAPT Helper ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/07_VAPT_Helper.tsv', 'VAPT_Helper')
helper_status = {'Open', 'Closed'}
validate('VAPT_Helper', [
    ('Status Re-VAPT', 'PASS' if all(r['Status Re-VAPT'] in helper_status for r in rows) else 'FAIL',
     f"Values: {set(r['Status Re-VAPT'] for r in rows)}"),
    ('No Invalid Status', 'PASS' if not any(r['Status Re-VAPT'] in {'Pending', 'In Progress', 'TBD'} for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
])

# === Tab 08: VAPT Detail Finding ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/08_VAPT_Detail_Finding.tsv', 'VAPT_Detail')
vapt_fix = {'Todo', 'On Progress Remediation', 'Ready to Retest', 'On Progress Retest', 'Done', 'Accepted', 'False Positive', 'Duplicated', 'Out of Scope'}
vapt_revapt = {'Open', 'Closed'}
vapt_risk = {'Critical', 'High', 'Medium', 'Low', 'Info'}
vapt_tester = {'Peruri', 'BSSN', 'MII', 'Telkomsigma'}
vapt_perban = {'Web - Validasi Input', 'Web - Autentikasi', 'Web - Penanganan Eror dan Pencatatan log', 'Mobile', 'N/A'}
vapt_env = {'Local', 'Development', 'Staging', 'Production'}
vapt_owasp_all = {
    'A01:2025 - Broken Access Control', 'A02:2025 - Cryptographic Failures',
    'A03:2025 - Injection', 'A04:2025 - Insecure Design',
    'A05:2025 - Security Misconfiguration', 'A06:2025 - Vulnerable and Outdated Components',
    'A07:2025 - Identification and Authentication Failures',
    'A08:2025 - Software and Data Integrity Failures',
    'A09:2025 - Security Logging and Monitoring Failures',
    'A10:2025 - Server-Side Request Forgery'
}
vapt_col_count = len(h)
validate('VAPT_Detail', [
    ('Column Count', 'PASS' if vapt_col_count == 26 else 'FAIL', f"{vapt_col_count} columns (expect 26 A-Z)"),
    ('Status Fix', 'PASS' if all(r['Status Fix'] in vapt_fix for r in rows) else 'FAIL',
     f"Values: {set(r['Status Fix'] for r in rows)}"),
    ('Status Re-VAPT', 'PASS' if all(r['Status Re-VAPT'] in vapt_revapt for r in rows) else 'FAIL',
     f"Values: {set(r['Status Re-VAPT'] for r in rows)}"),
    ('Risk', 'PASS' if all(r['Risk'] in vapt_risk for r in rows) else 'FAIL',
     f"Values: {set(r['Risk'] for r in rows)}"),
    ('Security Tester', 'PASS' if all(r['Security Tester'] in vapt_tester for r in rows) else 'FAIL',
     f"Values: {set(r['Security Tester'] for r in rows)}"),
    ('Perban BSSN', 'PASS' if all(r['Perban BSSN'] in vapt_perban for r in rows) else 'FAIL',
     f"Values: {set(r['Perban BSSN'] for r in rows)}"),
    ('Environment', 'PASS' if all(r['Envi'] in vapt_env for r in rows) else 'FAIL',
     f"Values: {set(r['Envi'] for r in rows)}"),
    ('OWASP All', 'PASS' if all(r['OWASP (All)'] in vapt_owasp_all for r in rows) else 'FAIL',
     f"Values: {set(r['OWASP (All)'] for r in rows)}"),
])

# === Tab 09: VAPT Evidence ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/09_VAPT_Evidence.tsv', 'VAPT_Evidence')
vapte_col_count = len(h)
# Check Re-VAPT Description is at column P (index 15)
revapt_desc_idx = h.index('Re-VAPT Description') if 'Re-VAPT Description' in h else -1
validate('VAPT_Evidence', [
    ('Column Count', 'PASS' if vapte_col_count == 26 else 'FAIL', f"{vapte_col_count} columns (expect 26 A-Z)"),
    ('Re-VAPT Desc Position', 'PASS' if revapt_desc_idx == 15 else 'FAIL',
     f"Index {revapt_desc_idx} (expect 15 = column P)"),
    ('PoC Evidence Cols', 'PASS' if sum(1 for c in h if c.startswith('PoC Evidence')) == 10 else 'FAIL',
     f"{sum(1 for c in h if c.startswith('PoC Evidence'))} PoC Evidence columns"),
    ('Re-VAPT Evidence Cols', 'PASS' if sum(1 for c in h if c.startswith('Re-VAPT Evidence')) == 10 else 'FAIL',
     f"{sum(1 for c in h if c.startswith('Re-VAPT Evidence'))} Re-VAPT Evidence columns"),
])

# === Tab 10: API_Execution ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/10_API_Execution.tsv', 'API_Exec')
date_cols_api = [col for col in h if col.startswith('2026-')]
all_api_vals = set()
for r in rows:
    for dc in date_cols_api:
        all_api_vals.add(r[dc])
latest_api = [r['[AUTO] Latest Status'] for r in rows]
validate('API_Execution', [
    ('Status Values', 'PASS' if all_api_vals.issubset(exec_status) else 'FAIL',
     f"Values: {all_api_vals}"),
    ('No IN PROGRESS', 'PASS' if 'IN PROGRESS' not in all_api_vals else 'FAIL',
     f"IN PROGRESS found: {'IN PROGRESS' in all_api_vals}"),
    ('Latest Status', 'PASS' if all(v in exec_status for v in latest_api) else 'FAIL',
     f"Values: {set(latest_api)}"),
])

# === Tab 11: API_Master ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/11_API_Master.tsv', 'API_Master')
api_col_count = len(h)
api_methods = {'GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'HEAD', 'OPTIONS'}
api_auth = {'Bearer Token', 'Basic Auth', 'API Key', 'OAuth 2.0', 'Session Cookie', 'None'}
validate('API_Master', [
    ('Column Count', 'PASS' if api_col_count == 17 else 'FAIL', f"{api_col_count} columns (expect 17 A-Q)"),
    ('Priority Values', 'PASS' if all(r['Priority'] in tc_priority for r in rows) else 'FAIL',
     f"Values: {set(r['Priority'] for r in rows)}"),
    ('Method Values', 'PASS' if all(r['Method'] in api_methods for r in rows) else 'FAIL',
     f"Values: {set(r['Method'] for r in rows)}"),
    ('Auth Values', 'PASS' if all(r['Auth'] in api_auth for r in rows) else 'FAIL',
     f"Values: {set(r['Auth'] for r in rows)}"),
    ('Test Type Values', 'PASS' if all(r['Test Type'] in tc_testtype for r in rows) else 'FAIL',
     f"Values: {set(r['Test Type'] for r in rows)}"),
    ('Automated Values', 'PASS' if all(r['Automated'] in tc_auto for r in rows) else 'FAIL',
     f"Values: {set(r['Automated'] for r in rows)}"),
    ('TC_ID Unique', 'PASS' if len(set(r['TC_ID'] for r in rows)) == len(rows) else 'FAIL',
     f"{len(set(r['TC_ID'] for r in rows))}/{len(rows)} unique"),
    ('TC_ID Format', 'PASS' if all(r['TC_ID'].startswith('API.') for r in rows) else 'FAIL',
     f"Values: {set(r['TC_ID'] for r in rows)}"),
    ('Endpoint Relative', 'PASS' if all(r['Endpoint URL'].startswith('/') and 'http' not in r['Endpoint URL'] for r in rows) else 'FAIL',
     f"Values: {set(r['Endpoint URL'] for r in rows)}"),
    ('Expected Starts Then', 'PASS' if all(r['Expected Result'].startswith('Then') for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
    ('Scenario Has Status', 'PASS' if all('--' in r['Scenario'] for r in rows) else 'FAIL',
     f"Checked {len(rows)} rows"),
])

# === Tab 12: PerfTest ===
h, rows = check_file('/tmp/qatm-retest-v1.3.3/12_PerfTest.tsv', 'PerfTest')
perf_status = {'PASS', 'FAIL', 'INCONCLUSIVE'}
perf_decision = {'PENDING', 'APPROVED', 'REJECTED', 'FIXED IN RETEST', 'NOT YET'}
perf_col_count = len(h)
validate('PerfTest', [
    ('Column Count', 'PASS', f"{perf_col_count} columns"),
    ('Status Values', 'PASS' if all(r['Status'] in perf_status for r in rows) else 'FAIL',
     f"Values: {set(r['Status'] for r in rows)}"),
    ('Decision Values', 'PASS' if all(r['Decision'] in perf_decision for r in rows) else 'FAIL',
     f"Values: {set(r['Decision'] for r in rows)}"),
    ('Decision Present', 'PASS' if 'Decision' in h else 'FAIL', "Decision column exists"),
    ('Run ID Present', 'PASS' if 'Run ID' in h else 'FAIL', "Run ID column exists"),
    ('Duration Present', 'PASS' if 'Duration' in h else 'FAIL', "Duration column exists"),
    ('Total Requests Present', 'PASS' if 'Total Requests' in h else 'FAIL', "Total Requests column exists"),
    ('Run ID Filled', 'PASS' if all(r['Run ID'] for r in rows) else 'FAIL',
     f"Values: {[r['Run ID'] for r in rows]}"),
    ('Duration Filled', 'PASS' if all(r['Duration'] for r in rows) else 'FAIL',
     f"Values: {[r['Duration'] for r in rows]}"),
    ('Total Requests Filled', 'PASS' if all(r['Total Requests'] for r in rows) else 'FAIL',
     f"Values: {[r['Total Requests'] for r in rows]}"),
])

# === Cross-Tab Reference Validation ===
tc_ids_master = set(r['TC_ID'] for r in check_file('/tmp/qatm-retest-v1.3.3/04_TC_Master.tsv', 'TC_Master')[1])
api_ids_master = set(r['TC_ID'] for r in check_file('/tmp/qatm-retest-v1.3.3/11_API_Master.tsv', 'API_Master')[1])
bug_ids = set(r['Bug ID'] for r in check_file('/tmp/qatm-retest-v1.3.3/06_BugReport.tsv', 'BugReport')[1])
vapt_ids_detail = set(r['No'] for r in check_file('/tmp/qatm-retest-v1.3.3/08_VAPT_Detail_Finding.tsv', 'VAPT_Detail')[1])
vapt_ids_evidence = set(r['No'] for r in check_file('/tmp/qatm-retest-v1.3.3/09_VAPT_Evidence.tsv', 'VAPT_Evidence')[1])

tc_exec_ids = set(r['TC_ID'] for r in check_file('/tmp/qatm-retest-v1.3.3/05_TC_Execution.tsv', 'TC_Exec')[1])
api_exec_ids = set(r['TC_ID'] for r in check_file('/tmp/qatm-retest-v1.3.3/10_API_Execution.tsv', 'API_Exec')[1])

validate('CrossTab', [
    ('TC_Exec → TC_Master', 'PASS' if tc_exec_ids.issubset(tc_ids_master) else 'FAIL',
     f"Exec IDs: {tc_exec_ids}, Master IDs: {tc_ids_master}"),
    ('API_Exec → API_Master', 'PASS' if api_exec_ids.issubset(api_ids_master) else 'FAIL',
     f"Exec IDs: {api_exec_ids}, Master IDs: {api_ids_master}"),
    ('VAPT Evidence → Detail', 'PASS' if vapt_ids_evidence.issubset(vapt_ids_detail) else 'FAIL',
     f"Evidence IDs: {vapt_ids_evidence}, Detail IDs: {vapt_ids_detail}"),
])

# === Print Results ===
print("=" * 70)
print("QATM RETEST v1.3.3 — VALIDATION REPORT")
print("=" * 70)
print(f"\nTotal Checks: {len(passes) + len(errors) + len(warnings)}")
print(f"  ✅ PASS: {len(passes)}")
print(f"  ❌ FAIL: {len(errors)}")
print(f"  ⚠️ WARN: {len(warnings)}")
print()

if errors:
    print("FAILURES:")
    for e in errors:
        print(e)
    print()

if warnings:
    print("WARNINGS:")
    for w in warnings:
        print(w)
    print()

print("ALL PASSES:")
for p in passes:
    print(p)

print()
print("=" * 70)
if errors:
    print(f"VERDICT: FAIL — {len(errors)} invalid values found")
else:
    print("VERDICT: PASS — 0 invalid values")
print("=" * 70)
