"""Consumer contract applied after model filters, before summary/inline publication."""

import html
import json
import os
import re
from urllib.request import Request, urlopen

MANAGED_RULES = {"R4", "R4-SUGGEST", "R4-CONTRACT", "R4-MISSING", "R15", "R19", "R17", "R17-VACUOUS", "R23", "R27", "R28"}
RULE = re.compile(r"(?<![A-Z0-9-])(R[0-9]+(?:-[A-Z]+)?|MR-FORMAT)(?![A-Z0-9-])", re.I)
CONTEXT_NOTE = re.compile(r"^\s*[*_]*\(?\s*(?:Catatan|Note)[*_]*\s*:[*_]*[^\n]*", re.M | re.I)


def explicit_static_branch_inventory(sources, detector, read_api=None, environ=None):
    """Bounded collector: new Java helpers whose author explicitly disclaims execution."""
    scope = []
    for path, source, added in sources:
        if not path.startswith('src/test/java/') or not path.endswith('.java') or path.endswith('Test.java'):
            continue
        code = detector.mask_js_literals(source)
        if not all(n in added for n, text in enumerate(code.splitlines(), 1) if text.strip()):
            continue
        if not re.search(r'\bpublic\s+(?:static\s+)?\w+\s+\w+\([^)]*\)\s*\{', code):
            continue
        for match in re.finditer(r'\bif\s*\(', code):
            line = code[:match.start()].count('\n') + 1
            scope.extend([f'{path}:{line} true branch', f'{path}:{line} false branch'])
    if not scope:
        return None
    env = os.environ if environ is None else environ
    project, iid, sha = (env.get(k, '') for k in ('CI_PROJECT_ID', 'CI_MERGE_REQUEST_IID', 'CI_COMMIT_SHA'))
    if not project.isdigit() or not iid.isdigit() or not re.fullmatch(r'[0-9a-f]{40}', sha):
        return None
    if read_api is None:
        token, host = env.get('GITLAB_TOKEN'), env.get('GITLAB_URL', '').rstrip('/')
        if not token or not host.startswith('https://'):
            return None
        def read_api(path):
            request = Request(host + '/api/v4/' + path, headers={'PRIVATE-TOKEN': token})
            with urlopen(request, timeout=15) as response:
                return json.load(response)
    try:
        base = f'projects/{project}/merge_requests/{iid}'
        mr = read_api(base)
        if mr['sha'] != sha:
            return None
        text = mr.get('description') or ''
        for page in range(1, 21):
            discussions = read_api(f'{base}/discussions?per_page=100&page={page}')
            for discussion in discussions:
                for note in discussion['notes']:
                    body = note.get('body') or ''
                    if not note.get('system') and '<!-- ai-mr-review:' not in body:
                        text += '\n' + body
            if len(discussions) < 100:
                break
        else:
            return None
    except (OSError, ValueError, KeyError, TypeError):
        return None
    # Any execution claim or external evidence needs semantic inspection, never a guessed empty inventory.
    if (not re.search(r'source/parser inspection only|compile.only|no application scenario execution is claimed', text, re.I)
            or re.search(r'https?://|!\[|<img\b|mvn\s+(?:clean\s+)?test|playwright\s+test|speed\s+run|scenario.execution\s*:\s*PASS', text, re.I)):
        return None
    return dict(inventory_complete=True, head_sha=sha, branch=mr['source_branch'],
                impacted_scope=scope, runs=[])


def rule_id(finding):
    explicit = finding.get("rule_id")
    match = RULE.search(finding.get("title", "") + " " + finding.get("body", ""))
    return str(explicit or (match.group(1) if match else "")).upper()


def has_location(block, path, line):
    return bool(re.search(re.escape(f"{path}:{line}") + r"(?!\d)", block))


def finding_blocks(review):
    result = {s: [] for s in ("BLOCKER", "WARNING", "SUGGESTION")}
    for match in re.finditer(r"^###\s+(?:(?:🔴|🟡|🟢)\s*)?(BLOCKER|WARNING|SUGGESTION)\b[^\n]*\n(.*?)(?=^###\s|\Z)", review, re.M | re.S):
        body = match.group(2)
        details = re.findall(r"<details\b[^>]*>.*?</details>", body, re.I | re.S)
        # Preserve supported non-details output too; do not silently discard model findings.
        rest = re.sub(r"<details\b[^>]*>.*?</details>", "", body, flags=re.I | re.S)
        lines = [line for line in rest.splitlines() if line.strip() and line.strip() != "---"
                 and "**Status:**" not in line
                 and not CONTEXT_NOTE.match(line)
                 and not re.match(r"^[>\s*-]*(?:Tidak ada|No (?:findings?|issues?|blockers?|warnings?|suggestions?))\b", line, re.I)]
        result[match.group(1)].extend(details + (["\n".join(lines)] if lines else []))
    return result


def render(review, blocks):
    sections = []
    for level, icon in (("BLOCKER", "🔴"), ("WARNING", "🟡"), ("SUGGESTION", "🟢")):
        sections.append(f"### {icon} {level}\n\n> **Status:** {len(blocks[level])} code findings\n\n"
                        + "\n\n".join(blocks[level]))
    review = re.sub(r"^###\s+(?:(?:🔴|🟡|🟢)\s*)?(?:BLOCKER|WARNING|SUGGESTION)\b[^\n]*\n.*?(?=^###\s|\Z)",
                    "", review, flags=re.M | re.S).rstrip()
    status = "NEEDS CHANGES" if blocks["BLOCKER"] else (
        "APPROVED WITH SUGGESTIONS" if any(blocks.values()) else "APPROVED")
    marker = re.search(r"^### Final Recommendation", review, re.M)
    recommendation = (f"### Final Recommendation\n\n**Status:** {status}\n\n"
                      "**Reasoning:** See the verified code findings above. MR title advice is metadata and excluded from code finding counts.")
    if marker:
        next_section = re.search(r"^### (?!Final Recommendation)", review[marker.end():], re.M)
        suffix = review[marker.end() + next_section.start():] if next_section else ""
        return review[:marker.start()] + "\n\n".join(sections) + "\n\n" + recommendation + "\n\n" + suffix
    return review + "\n\n" + "\n\n".join(sections) + "\n\n" + recommendation


def ignored_future_advice(text, rid=""):
    """R13 is exclusion guidance; icon-migration hypotheticals are not findings."""
    if re.search(r'SUGGEST-001|test\.step\s*\(', text, re.I) and not rid:
        return True
    if rid == "R13":
        return True
    if rid:
        return False
    return bool(re.search(r'(?:\[PLAYWRIGHT\]|locator)', text, re.I)
                and re.search(r'(?:ikon|icon|svg)', text, re.I)
                and re.search(r'(?:masa depan|migrasi library|future|migration|yang bisa berubah)', text, re.I)
                and not re.search(r'(?:strict.mode|toHaveCount|uniqueness|keunikan|multiple elements)', text, re.I))


def unsupported_hypothesis(text):
    """Conditional risks need reproduction evidence, not a generic category ID."""
    hypothetical = re.search(r'\bif\b|\bjika\b|\bapabila\b|\bmight\b|\bcould\b|\bcan\b|\bdapat\b|potensi|kemungkinan', text, re.I)
    consequence = re.search(r'leak|bocor|race|flak|exception|gagal|failure|crash|binding|socket', text, re.I)
    reproduction = re.search(r'(?:reproduction|reproduksi|stack trace|runtime trace|actual error)\s*[:=]\s*(?!none\b|no\b|not\b|absent\b|unavailable\b|tidak\b|belum\b)\S+', text, re.I)
    return bool(hypothetical and consequence and not reproduction)


def marker_removal_advice(text):
    if not re.search(r'DO\s+NOT\s+MERGE', text, re.I):
        return False
    if re.search(r'never remove|do not remove|jangan\s+(?:hapus|lepas|hilangkan)|(?:keep|retain|preserve|pertahankan).{0,30}DO NOT MERGE', text, re.I):
        return False
    return bool(re.search(r'remove|replace|omit|avoid|hapus|lepas|hilangkan|ganti|hindari|lebih baik gunakan|(?:use|gunakan).{0,30}(?:draft|label)', text, re.I))


def mr_overlap_advice(text):
    """Cross-MR overlap/merge coordination is metadata, never an assertion rule."""
    return bool(re.search(r'overlap|konflik merge|merge conflict|saling menimpa', text, re.I)
                and re.search(r'\bMR\b|merge request', text, re.I)
                and re.search(r'!\d+|\.gitlab-ci\.yml', text))


def preserve_dummy_marker(review):
    """Do not let existing model metadata bypass the metadata collection below."""
    sections = re.split(r'(?=^###\s)', review, flags=re.M)
    for i, section in enumerate(sections):
        heading = section.split('\n', 1)[0]
        if re.search(r'MR metadata|MR Format|MR Hygiene', heading, re.I) and marker_removal_advice(section):
            sections[i] = heading + '\n\nPreserve the required DO NOT MERGE marker on owned test MRs.\n\n'
    return ''.join(sections)


def canonical_local_rule(text, path, line, proven):
    """A generic category is not an alias unless source evidence proves one rule."""
    patterns = {'R15': r'first\s*\(|locator|posisi',
                'R4': r'Thread\.sleep|hardcoded.*sleep|fixed.*sleep',
                'R19': r'snapshot|web.first|rowCount|innerText|textContent|\.count\s*\(',
                'R10-CRED': r'credential|password|secret|token',
                'R23': r'catch|swallow|error.handling',
                'R28': r'assertion.*message|failure.message|pesan.*assert'}
    candidates = set()
    for candidate_path, finding in proven:
        rid = finding.rule_id
        location = finding.location.rpartition(':')
        if (rid in patterns and candidate_path == path and location[2].isdigit()
                and int(location[2]) == line and re.search(patterns[rid], text, re.I)):
            candidates.add(rid)
    return candidates.pop() if len(candidates) == 1 else ''


def rethrow_only_advice(text, rid, sources, detector):
    """A proven rethrow is executable handling, even when the model calls it R23."""
    if rid not in {"", "R23"} or not re.search(r"redundan|redundant", text, re.I):
        return False
    for path, source, _ in sources:
        locations = [int(n) for n in re.findall(re.escape(path) + r":(\d+)", text)]
        if not locations:
            continue
        code = detector.mask_js_literals(source)
        pattern = r"\bcatch\s*\(\s*(?:[\w.$<>|\[\]?]+\s+)*(\w+)\s*\)\s*\{\s*throw\s+\1\s*;\s*\}"
        for match in re.finditer(pattern, code):
            # A summary may anchor the try line; the inline may anchor the catch.
            tries = list(re.finditer(r"\btry\s*\{", code[:match.start()]))
            start = tries[-1].start() if tries else match.start()
            first = code[:start].count('\n') + 1
            last = code[:match.end()].count('\n') + 1
            if any(first <= line <= last for line in locations):
                return True
    return False


def normalize(review, inline, sources, detector, severity, guard, mr_context=None):
    """sources: (path, exact-head source, added line numbers), never patch fragments."""
    context_notes = CONTEXT_NOTE.findall(review)
    aliases = {}
    for path, _, _ in sources:
        basename = path.rsplit("/", 1)[-1]
        aliases.setdefault(basename, []).append(path)
    for basename, paths in aliases.items():
        if len(paths) == 1:
            review = re.sub(r"(?<![/\w])" + re.escape(basename) + r"(?=:\d)",
                            lambda _: paths[0], review)
            inline = [{**f, "path": paths[0]} if f.get("path") == basename else f
                      for f in inline]
    detected = [(path, finding) for path, content, added in sources
                for finding in detector.review_content(content, path)]
    proven = [(path, finding) for path, finding in detected
              if finding.location.rpartition(':')[2].isdigit()
              and int(finding.location.rpartition(':')[2]) in next(a for p, _, a in sources if p == path)]
    blocks = finding_blocks(review)
    # Normalize semantic duplicates before summary/inline policy severity and counts.
    for level in blocks:
        for index, block in enumerate(blocks[level]):
            if RULE.search(block):
                continue
            candidates = {canonical_local_rule(block, path, int(line), proven)
                          for path, _, _ in sources
                          for line in re.findall(re.escape(path) + r':(\d+)(?!\d)', block)} - {''}
            if len(candidates) == 1:
                rid = candidates.pop()
                blocks[level][index] = re.sub(r'\[[A-Z][A-Z_-]*\]', '[' + rid + ']', block, count=1)
    normalized_inline = []
    for finding in inline:
        if not re.fullmatch(r'R\d+(?:-[A-Z]+)?', rule_id(finding)):
            rid = canonical_local_rule(finding.get('title', '') + ' ' + finding.get('body', ''),
                                       finding.get('path'), finding.get('line'), proven)
            if rid:
                title = re.sub(r'\[[A-Z][A-Z_-]*\]', '[' + rid + ']', finding.get('title', ''), count=1)
                finding = {**finding, 'rule_id': rid, 'title': title}
        normalized_inline.append(finding)
    inline = normalized_inline
    # Carry explicit IDs from summary evidence into inline copies that omitted the field.
    linked_inline = []
    for finding in inline:
        candidates = {RULE.search(block).group(1).upper()
                      for group in blocks.values() for block in group
                      if RULE.search(block) and finding.get("path")
                      and has_location(block, finding["path"], finding.get("line"))}
        if not rule_id(finding) and len(candidates) == 1:
            finding = {**finding, "rule_id": candidates.pop()}
        linked_inline.append(finding)
    inline = linked_inline
    metadata = []
    excluded_locations = []
    blocks_to_move = []
    for level in blocks:
        kept = []
        for block in blocks[level]:
            match = RULE.search(block)
            rid = match.group(1).upper() if match else ""
            if mr_overlap_advice(block):
                metadata.append(re.sub(r'\[R\d+(?:-[A-Z]+)?\]', '[MR-CONTEXT]', block))
                excluded_locations.append(block)
                continue
            if marker_removal_advice(block):
                continue
            if not rid:
                candidates = {rule_id(f) for f in inline if rule_id(f) and f.get("path")
                              and has_location(block, f["path"], f.get("line"))}
                if len(candidates) == 1:
                    rid = candidates.pop()
            if ignored_future_advice(block, rid):
                continue
            cosmetic = rid != 'R19' and level == "SUGGESTION" and re.search(
                r"web-first|toHaveText.*auto-wait|snapshot.*assertion", block, re.I)
            hypothetical = re.search(
                r"jika tujuan|if (?:the )?(?:intended|goal)", block, re.I)
            unsupported_oracle = (not rid and "[TESTING]" in block
                                  and "tidak didukung diff/context" in block)
            inferred_tag_contract = ("[SPEED-PATTERN]" in block and re.search(
                r"bukan dari kebijakan tertulis|only inferred|hanya disimpulkan", block, re.I))
            ambient_scope_claim = (
                re.search(r"ReferenceError|scope.error", block, re.I)
                and any(all(missing == name for missing in re.findall(r"\b(\w+)`?\s+is not defined", block))
                        and any(path in block and re.search(
                            rf"\bdeclare\s+(?:const|let|var)\s+{re.escape(name)}\b", source)
                                for path, source, _ in sources)
                        for name in re.findall(r"\bdeclare\s+(?:const|let|var)\s+(\w+)", block))
                and not re.search(r"reproduc|stack\s*trace|hasil eksekusi|runtime trace", block, re.I))
            spec_file_advice = (not rid and re.search(r"\[CODE-QUALITY\]", block, re.I)
                                and ((re.search(r"\.spec\.ts", block)
                                      and re.search(r"tanpa (?:definisi |blok )?test|tidak.*(?:blok|definisi).*test|no test (?:definition|block)", block, re.I))
                                     or (re.search(r"fixture", block, re.I)
                                         and re.search(r"suffix|penamaan class|class naming", block, re.I)
                                         and re.search(r"@Test|anotasi test|test annotation", block, re.I))))
            redundant_rethrow_advice = (
                rethrow_only_advice(block, rid, sources, detector)
                or (not rid and re.search(r"redundan|redundant", block, re.I)
                    and re.search(r"try.catch|rethrow|throw\s+\w+", block, re.I)))
            disproved_newline_claim = (not rid and re.search(r"missing newline|tidak.*diakhiri.*newline", block, re.I)
                                       and any(path in block and source.endswith('\n') for path, source, _ in sources))
            used_public_fields = False
            if re.search(r"unused private fields|field.*tidak digunakan", block, re.I):
                for path, source, _ in sources:
                    if path not in block or not path.endswith(".java"):
                        continue
                    code = detector.mask_js_literals(source)
                    names = [name for name in re.findall(
                        r"\bprivate\s+(?:final\s+)?\w+\s+(\w+)\s*=", code)
                             if re.search(r"`" + re.escape(name) + r"`", block)]
                    used_public_fields = bool(names) and all(re.search(
                        r"\bpublic\s+\w+\s+\w+\([^)]*\)\s*\{\s*return\s+"
                        + re.escape(name) + r"\s*;", code) for name in names)
            registry_context = (rid == "R5"
                                and re.search(r"registry.*(?:tidak tersedia|unavailable|not available)", block, re.I)
                                and not re.search(r"missing.*tag|tag.*hilang|mismatch|tidak cocok", block, re.I))
            if registry_context:
                metadata.append(re.sub(r"(<summary[^>]*>)", r"\1[R5] SUGGESTION · ", block, count=1))
                excluded_locations.append(block)
            elif "[TEST-EVIDENCE]" in block and rid not in {"R3", "R14"}:
                metadata.append(block)
            elif cosmetic:
                # Cosmetic rule advice belongs inline, outside summary code metrics.
                continue
            elif (not rid and hypothetical) or (level == 'WARNING' and unsupported_hypothesis(block)) or unsupported_oracle or inferred_tag_contract or ambient_scope_claim or used_public_fields or spec_file_advice or redundant_rethrow_advice or disproved_newline_claim:
                excluded_locations.append(block)
            elif rid == "MR-FORMAT":
                metadata.append(block)
            elif rid in MANAGED_RULES:
                level_from_table = severity.get_severity(rid)
                block = re.sub(r"_\(Diturunkan otomatis ke SUGGESTION:.*?\)_", "", block, flags=re.S)
                if rid == "R23":
                    block = re.sub(r"\*\*(?:Cara Fix|Fix|Code Rekomendasi|Recommended):?\*\*.*?(?=</details>)",
                                   "**Fix:** Handle or rethrow the error; comments alone are not executable recovery.\n\n", block, flags=re.S | re.I)
                if f"[{rid}]" not in block:
                    block = re.sub(r"(<summary[^>]*>)", lambda m: m.group(1) + f"[{rid}] ", block, count=1)
                blocks_to_move.append((level_from_table, block))
            else:
                kept.append(block)
        blocks[level] = kept

    inline = [f for f in inline if not rethrow_only_advice(
        f.get("title", "") + " " + f.get("body", "")
        + " %s:%s" % (f.get("path", ""), f.get("line", "")),
        rule_id(f), sources, detector) and not any(
        f.get("path") and has_location(b, f["path"], f.get("line"))
        for b in excluded_locations)]

    for level, block in blocks_to_move:
        blocks[level].append(block)

    for index, finding in enumerate(inline):
        if mr_overlap_advice(finding.get('title', '') + ' ' + finding.get('body', '')):
            title = re.sub(r'\[R\d+(?:-[A-Z]+)?\]', '', finding.get('title', 'MR overlap'))
            metadata.append('<details><summary>[MR-CONTEXT] ' + html.escape(title)
                            + '</summary>\n\n' + html.escape(finding.get('body', '')) + '\n</details>')
            inline[index] = finding = {**finding, 'rule_id': 'MR-FORMAT'}
        if rule_id(finding) == "MR-FORMAT" and not metadata:
            metadata.append('<details><summary>' + html.escape(finding.get("title", "[MR-FORMAT] Title"))
                            + '</summary>\n\n' + html.escape(finding.get("body", "")) + '\n</details>')

    # Detector-owned rules cannot disappear, be relabelled, or gain a guessed repair.
    inline = [{**f, "rule_id": rule_id(f), "severity": severity.get_severity(rule_id(f)).lower()}
              if rule_id(f) in MANAGED_RULES else f
              for f in inline if rule_id(f) != "MR-FORMAT"
              and not marker_removal_advice(f.get('title', '') + ' ' + f.get('body', ''))
              and not (str(f.get('severity', '')).lower() == 'warning' and unsupported_hypothesis(f.get('title', '') + ' ' + f.get('body', '')))
              and not ignored_future_advice(f.get("title", "") + " " + f.get("body", ""), rule_id(f))]
    local = []
    for path, content, added in sources:
        for finding in (f for p, f in detected if p == path):
            rid = finding.rule_id
            if rid not in severity.get_all_rules():
                continue
            _, separator, line_text = finding.location.rpartition(":")
            if not separator or not line_text.isdigit():
                # File-scoped advice has no proven added line; contextual review owns it.
                continue
            line = int(line_text)
            if line not in added:
                continue
            if rid == "R4" and (any(
                    rule_id(f) in {"R4-CONTRACT", "R4-MISSING"}
                    and f.get("path") == path and f.get("line") == line for f in inline)
                    or any(RULE.search(b) and RULE.search(b).group(1).upper() in {"R4-CONTRACT", "R4-MISSING"}
                           and has_location(b, path, line) for group in blocks.values() for b in group)):
                continue
            local.append({"rule_id": rid, "path": path, "line": line,
                          "title": f"[{rid}] {finding.title}",
                          "body": finding.impact, "evidence": finding.evidence,
                          "original": content.splitlines()[line - 1], "suggestion": None,
                          "severity": severity.get_severity(rid).lower(),
                          "_policy_severity": severity.get_severity(rid).lower()})
    for finding in local:
        if finding["rule_id"] != "R27":
            continue
        path, line = finding["path"], finding["line"]
        content = next(text for name, text, _ in sources if name == path)
        declaration_end = line
        if path.endswith(".java"):
            for number, text in enumerate(content.splitlines()[line - 1:], line):
                declaration_end = number
                if re.search(r"\bvoid\s+\w+\s*\(", text) or "{" in text:
                    break
        def same_name_finding(text):
            return (not RULE.search(text) and re.search(
                r"method naming|nama method|non.descriptive|nama test", text, re.I)
                and any(has_location(text, path, n) for n in range(line, declaration_end + 1)))
        for level in blocks:
            blocks[level] = [b for b in blocks[level] if not same_name_finding(b)]
        inline = [f for f in inline if not (f.get("path") == path
                  and line <= f.get("line", 0) <= declaration_end
                  and same_name_finding(f.get("title", "") + " " + f.get("body", "")
                                        + " %s:%s" % (path, f.get("line"))))]

    for finding in local:
        inline = [f for f in inline if not (rule_id(f) == finding["rule_id"]
                  and f.get("path") == finding["path"] and f.get("line") == finding["line"])]
        inline.append(finding)
    for finding in local:
        level = severity.get_severity(finding["rule_id"])
        for previous_level in blocks:
            blocks[previous_level] = [b for b in blocks[previous_level] if not (
                (RULE.search(b) and RULE.search(b).group(1).upper() == finding["rule_id"])
                and has_location(b, finding["path"], finding["line"]))]
        blocks[level].append(
            '<details>\n<summary>' + html.escape(finding["title"]) + '</summary>\n\n'
            + f'`{html.escape(finding["path"])}:{finding["line"]}`\n\n'
            + '**Evidence:** <code>' + html.escape(finding["evidence"]) + '</code>\n\n'
            + html.escape(finding["body"]) + '\n\n</details>'
        )
    # MR evidence is summary-only: it has no honest source-code line for an inline anchor.
    if mr_context is not None:
        evidence_findings = detector.check_execution_evidence(mr_context)
        if evidence_findings:
            for level in blocks:
                blocks[level] = [b for b in blocks[level]
                                 if not (RULE.search(b) and RULE.search(b).group(1).upper() in {"R3", "R14"})]
            inline = [f for f in inline if rule_id(f) not in {"R3", "R14"}]
            for label in ("Test Evidence", "Impacted Scenario Test"):
                review = re.sub(r"(?m)^- " + label + r":.*$",
                                "- " + label + ": Unverified current-head execution binding", review)
            review = re.sub(r"(?m)^- Hasil test tampak diperbarui setelah update code:.*$",
                            "- Hasil test tampak diperbarui setelah update code: Belum terbukti (binding belum lengkap)", review)
            finding = evidence_findings[0]
            blocks["BLOCKER"].append(
                '<details><summary>[R3/R14] Execution evidence completeness</summary>\n\n'
                + html.escape(finding.evidence) + '\n\n' + html.escape(finding.impact) + '\n</details>')
    inventory = explicit_static_branch_inventory(sources, detector)
    if inventory:
        for finding in detector.check_execution_evidence(inventory):
            # This inspected MR-level obligation has no honest source-line inline anchor.
            for level in blocks:
                blocks[level] = [b for b in blocks[level] if not re.search(r'\bR(?:3|14)\b', b)]
            blocks['BLOCKER'].append('<details><summary>[R3] ' + html.escape(finding.title)
                                     + '</summary>\n\n`MR evidence`\n\n**Evidence:** '
                                     + html.escape(finding.evidence) + '\n\n'
                                     + html.escape(finding.impact) + '\n</details>')
    review = render(review, blocks)
    if context_notes:
        review += '\n\n### Review context (not code findings)\n\n' + '\n\n'.join(context_notes)
    metadata = [block for block in metadata if not marker_removal_advice(block)]
    if metadata:
        review += '\n\n### MR metadata (excluded from code findings)\n\n' + '\n\n'.join(metadata)
    review = re.sub(r'(?m)^([*-]?\s*(?:\*\*)?(?:Code )?Findings(?:\*\*)?:\s*)\d+',
                    lambda m: m.group(1) + str(sum(map(len, blocks.values()))), review)
    review = re.sub(r"(?m)^- Security Issues:.*$",
                    f"- Security Issues: {len(blocks['BLOCKER'])} | Quality Issues: {len(blocks['WARNING'])} | Suggestions: {len(blocks['SUGGESTION'])} (code only)", review)
    visible = '\n'.join(s[1] for s in sources)
    sanitized = []
    for finding in inline:
        finding = dict(finding)
        rid = rule_id(finding)
        if rid and f"[{rid}]" not in finding.get("title", ""):
            finding["title"] = f"[{rid}] " + finding.get("title", "")
        if not finding.get("evidence"):
            for path, content, _ in sources:
                line = finding.get("line", 0)
                if path == finding.get("path") and 0 < line <= len(content.splitlines()):
                    finding["evidence"] = content.splitlines()[line - 1]
        if rid in MANAGED_RULES:
            finding["_policy_severity"] = severity.get_severity(rule_id(finding)).lower()
        suggestion = finding.get("suggestion")
        if suggestion and guard.ungrounded_suggestion_reason(suggestion, finding.get("original") or "", visible):
            finding["suggestion"] = None
        if rule_id(finding) == "R23":
            finding["suggestion"] = None
            finding["body"] = "Catch swallows errors without executable handling. Handle or rethrow the error; comments alone are not recovery."
        finding["body"], _ = guard.strip_ungrounded_recommendations(finding.get("body", ""), visible)
        sanitized.append(finding)
    inline = sanitized
    review, _ = guard.strip_ungrounded_recommendations(review, '\n'.join(s[1] for s in sources))
    review = preserve_dummy_marker(review)
    return review, inline
