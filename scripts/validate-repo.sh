#!/bin/bash

# Tool validasi internal untuk repo qa-agent-skills
# Mengecek semua acceptance criteria dari PM Brief
# Kompatibel dengan macOS dan Linux

echo "=========================================="
echo "Repo Validator - QA Agent Skills"
echo "=========================================="
echo ""

# Warna untuk output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Counter
TOTAL_CHECKS=0
PASSED_CHECKS=0
FAILED_CHECKS=0
WARNINGS=0

# Function untuk check
check() {
    local description=$1
    local result=$2  # 0 = pass, 1 = fail, 2 = warning
    
    TOTAL_CHECKS=$((TOTAL_CHECKS + 1))
    
    if [ $result -eq 0 ]; then
        echo -e "${GREEN}✓${NC} $description"
        PASSED_CHECKS=$((PASSED_CHECKS + 1))
    elif [ $result -eq 2 ]; then
        echo -e "${YELLOW}⚠${NC} $description"
        WARNINGS=$((WARNINGS + 1))
    else
        echo -e "${RED}✗${NC} $description"
        FAILED_CHECKS=$((FAILED_CHECKS + 1))
    fi
}

echo -e "${BLUE}[1/10]${NC} Checking repo structure..."
echo "-----------------------------------"

# Check file-file wajib
[ -f "README.md" ] && check "README.md exists" 0 || check "README.md exists" 1
[ -f "LICENSE" ] && check "LICENSE exists" 0 || check "LICENSE exists" 1
[ -f "CONTRIBUTING.md" ] && check "CONTRIBUTING.md exists" 0 || check "CONTRIBUTING.md exists" 1
[ -f ".gitignore" ] && check ".gitignore exists" 0 || check ".gitignore exists" 1
[ -d "docs" ] && check "docs/ directory exists" 0 || check "docs/ directory exists" 1
[ -d "skills" ] && check "skills/ directory exists" 0 || check "skills/ directory exists" 1
[ -d "examples" ] && check "examples/ directory exists" 0 || check "examples/ directory exists" 1
[ -d "plugins" ] && check "plugins/ directory exists" 0 || check "plugins/ directory exists" 1
[ -d "scripts" ] && check "scripts/ directory exists" 0 || check "scripts/ directory exists" 1

echo ""
echo -e "${BLUE}[2/10]${NC} Checking documentation files..."
echo "-----------------------------------"

[ -f "docs/LINKS.md" ] && check "docs/LINKS.md exists" 0 || check "docs/LINKS.md exists" 1
[ -f "docs/ISTQB_NOTES.md" ] && check "docs/ISTQB_NOTES.md exists" 0 || check "docs/ISTQB_NOTES.md exists" 1

echo ""
echo -e "${BLUE}[3/10]${NC} Checking 7 skills..."
echo "-----------------------------------"

# Check 7 skill wajib
SKILLS=(
    "qa-web-automation"
    "qa-web-automation-peruri"
    "test-manager"
    "test-plan-doc"
    "uat-doc"
    "test-reporting"
    "ai-review-compliance"
)

for skill in "${SKILLS[@]}"; do
    if [ -f "skills/$skill/SKILL.md" ]; then
        check "Skill '$skill' exists" 0
    else
        check "Skill '$skill' exists" 1
    fi
done

echo ""
echo -e "${BLUE}[4/10]${NC} Checking skill format (frontmatter)..."
echo "-----------------------------------"

for skill in "${SKILLS[@]}"; do
    skill_file="skills/$skill/SKILL.md"
    if [ -f "$skill_file" ]; then
        # Check frontmatter
        if head -n 1 "$skill_file" | grep -q "^---$"; then
            check "Skill '$skill' has frontmatter" 0
        else
            check "Skill '$skill' has frontmatter" 1
        fi
        
        # Check name field
        if grep -q "^name:" "$skill_file"; then
            check "Skill '$skill' has 'name' field" 0
        else
            check "Skill '$skill' has 'name' field" 1
        fi
        
        # Check description field
        if grep -q "^description:" "$skill_file"; then
            check "Skill '$skill' has 'description' field" 0
        else
            check "Skill '$skill' has 'description' field" 1
        fi
    fi
done

echo ""
echo -e "${BLUE}[5/10]${NC} Checking standards enforcement section..."
echo "-----------------------------------"

for skill in "${SKILLS[@]}"; do
    skill_file="skills/$skill/SKILL.md"
    if [ -f "$skill_file" ]; then
        if grep -Eq "^## (Standar yang Ditegakkan|Standards Enforced by This Skill)$" "$skill_file"; then
            check "Skill '$skill' has standards enforcement section" 0
        else
            check "Skill '$skill' has standards enforcement section" 1
        fi
    fi
done

echo ""
echo -e "${BLUE}[6/10]${NC} Checking examples..."
echo "-----------------------------------"

# Check examples untuk skill dokumen
[ -f "examples/test-plan-contoh.md" ] && check "Test Plan example exists" 0 || check "Test Plan example exists" 1
[ -f "examples/uat-contoh.md" ] && check "UAT example exists" 0 || check "UAT example exists" 1
[ -f "examples/sit-report-contoh.md" ] && check "SIT Report example exists" 0 || check "SIT Report example exists" 1
[ -f "examples/execution-summary-contoh.md" ] && check "Execution Summary example exists" 0 || check "Execution Summary example exists" 1

# Check examples untuk automation
[ -f "examples/qa-web-automation/login-example.spec.ts" ] && check "Playwright general example exists" 0 || check "Playwright general example exists" 1
[ -f "examples/qa-web-automation-peruri/login-success.spec.ts" ] && check "Playwright Peruri example exists" 0 || check "Playwright Peruri example exists" 1

echo ""
echo -e "${BLUE}[7/10]${NC} Checking plugin format..."
echo "-----------------------------------"

[ -f "plugins/plugin.json" ] && check "plugins/plugin.json exists" 0 || check "plugins/plugin.json exists" 1

if [ -f "plugins/plugin.json" ]; then
    # Check JSON valid
    if command -v jq &> /dev/null; then
        if jq empty plugins/plugin.json 2>/dev/null; then
            check "plugins/plugin.json is valid JSON" 0
        else
            check "plugins/plugin.json is valid JSON" 1
        fi
    else
        check "plugins/plugin.json is valid JSON (jq not installed, skipped)" 2
    fi
fi

echo ""
echo -e "${BLUE}[8/10]${NC} Checking scripts..."
echo "-----------------------------------"

[ -f "scripts/check-links.sh" ] && check "scripts/check-links.sh exists" 0 || check "scripts/check-links.sh exists" 1
[ -x "scripts/check-links.sh" ] && check "scripts/check-links.sh is executable" 0 || check "scripts/check-links.sh is executable" 1

echo ""
echo -e "${BLUE}[9/10]${NC} Checking for Phase 2 items (should NOT have separate docs/templates/examples)..."
echo "-----------------------------------"

# Check tidak ada dokumen/template/contoh Phase 2 items
# Istilah di bagian "Batasan" skill adalah BENAR (untuk menyatakan "ditunda")
# Yang dilarang: dokumen/template/contoh terpisah untuk Phase 2 items

# Check tidak ada file dokumen Phase 2
if [ ! -f "docs/RISK_MATRIX.md" ] && [ ! -f "docs/QATM_DINAMIS.md" ] && [ ! -f "docs/CLOSURE_REPORT.md" ]; then
    check "No separate Phase 2 documents in docs/" 0
else
    check "No separate Phase 2 documents in docs/" 1
fi

# Check tidak ada contoh Phase 2
if [ ! -f "examples/risk-matrix-contoh.md" ] && [ ! -f "examples/closure-report-contoh.md" ]; then
    check "No Phase 2 examples in examples/" 0
else
    check "No Phase 2 examples in examples/" 1
fi

# Check tidak ada template Phase 2
if [ ! -d "templates/risk-matrix" ] && [ ! -d "templates/closure" ]; then
    check "No Phase 2 templates in templates/" 0
else
    check "No Phase 2 templates in templates/" 1
fi

# Check istilah Phase 2 hanya muncul di bagian "Batasan" (untuk menyatakan "ditunda")
PHASE2_IN_BATANAN=0
for skill in "${SKILLS[@]}"; do
    skill_file="skills/$skill/SKILL.md"
    if [ -f "$skill_file" ]; then
        # Check apakah istilah Phase 2 muncul di luar bagian Batasan
        # Extract bagian Batasan
        BATASAN_START=$(grep -n "^## Batasan" "$skill_file" | head -1 | cut -d: -f1)
        if [ -n "$BATASAN_START" ]; then
            # Check apakah ada istilah Phase 2 sebelum bagian Batasan
            HEAD_CONTENT=$(head -n $BATASAN_START "$skill_file")
            if echo "$HEAD_CONTENT" | grep -q "Risk Matrix detail\|QATM dinamis\|Lesson Learned detail"; then
                check "Phase 2 terms only in 'Batasan' section for '$skill'" 1
                PHASE2_IN_BATANAN=1
            fi
        fi
    fi
done

if [ $PHASE2_IN_BATANAN -eq 0 ]; then
    check "Phase 2 terms only mentioned in 'Batasan' (to state 'deferred')" 0
fi

echo ""
echo -e "${BLUE}[10/10]${NC} Checking language (Bahasa Indonesia)..."
echo "-----------------------------------"

# Check bahasa Indonesia di README
if grep -q "Koleksi skill" README.md || grep -q "skill AI agent" README.md; then
    check "README.md in Bahasa Indonesia" 0
else
    check "README.md in Bahasa Indonesia" 2
fi

# Check bahasa Indonesia di skills
for skill in "${SKILLS[@]}"; do
    skill_file="skills/$skill/SKILL.md"
    if [ -f "$skill_file" ]; then
        if grep -q "Buat\|Merencanakan\|Bikin" "$skill_file"; then
            check "Skill '$skill' in Bahasa Indonesia" 0
        else
            check "Skill '$skill' in Bahasa Indonesia" 2
        fi
    fi
done

echo ""
echo "=========================================="
echo "VALIDATION SUMMARY"
echo "=========================================="
echo -e "Total checks:    $TOTAL_CHECKS"
echo -e "Passed:          ${GREEN}$PASSED_CHECKS${NC}"
echo -e "Failed:          ${RED}$FAILED_CHECKS${NC}"
echo -e "Warnings:        ${YELLOW}$WARNINGS${NC}"
echo ""

if [ $FAILED_CHECKS -eq 0 ]; then
    echo -e "${GREEN}✓ Repo is ready for GitHub!${NC}"
    echo ""
    echo "Next steps:"
    echo "1. Review all files manually"
    echo "2. Run: ./scripts/check-links.sh"
    echo "3. Commit: git add . && git commit -m 'Initial commit: QA Agent Skills v1'"
    echo "4. Push: git push -u origin main"
    echo "5. Create GitHub repo: gh repo create Samuelpangestu/qa-agent-skills --public"
    exit 0
else
    echo -e "${RED}✗ Repo has $FAILED_CHECKS failed check(s). Please fix before pushing.${NC}"
    exit 1
fi
