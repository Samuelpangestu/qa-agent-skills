#!/bin/bash

# Script untuk mengecek semua link di repo qa-agent-skills
# Kompatibel dengan macOS dan Linux
# Link yang dicek:
# - docs/LINKS.md (registry link dinamis)
# - Semua SKILL.md di skills/*/
# - README.md

echo "=========================================="
echo "Link Checker - QA Agent Skills"
echo "=========================================="
echo ""

# Warna untuk output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Counter
TOTAL_LINKS=0
SUCCESS_LINKS=0
FAILED_LINKS=0
SKIPPED_LINKS=0

# Temp file untuk hasil
TMPFILE=$(mktemp)
trap "rm -f $TMPFILE" EXIT

# Function untuk cek link
check_link() {
    local url=$1
    local source=$2
    
    TOTAL_LINKS=$((TOTAL_LINKS + 1))
    
    # Skip link lokal (relative path)
    if [[ ! "$url" =~ ^https?:// ]]; then
        SKIPPED_LINKS=$((SKIPPED_LINKS + 1))
        return
    fi
    
    # Cek link dengan curl (timeout 10 detik)
    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -L --max-time 10 "$url" 2>/dev/null || echo "000")
    
    if [ "$HTTP_CODE" = "200" ] || [ "$HTTP_CODE" = "301" ] || [ "$HTTP_CODE" = "302" ]; then
        echo "✓ $url (HTTP $HTTP_CODE)"
        echo "  Source: $source"
        SUCCESS_LINKS=$((SUCCESS_LINKS + 1))
    else
        echo "✗ $url (HTTP $HTTP_CODE)"
        echo "  Source: $source"
        FAILED_LINKS=$((FAILED_LINKS + 1))
    fi
}

# Function untuk extract link dari markdown
extract_links() {
    local file=$1
    
    # Extract URL dari markdown link [text](url) - kompatibel macOS dan Linux
    # Gunakan sed + grep untuk kompatibilitas
    grep -o '\[[^]]*\]([^)]*)' "$file" 2>/dev/null | sed 's/.*(\(.*\)).*/\1/' | while read -r url; do
        check_link "$url" "$file"
    done
    
    # Extract URL dari plain text (https://...) yang tidak dalam markdown link
    grep -o 'https\?://[^ )]*' "$file" 2>/dev/null | while read -r url; do
        # Cek apakah URL ini sudah dalam markdown link
        if ! grep -q "($url)" "$file" 2>/dev/null; then
            check_link "$url" "$file"
        fi
    done
}

echo "Checking links in docs/LINKS.md..."
echo "-----------------------------------"
if [ -f "docs/LINKS.md" ]; then
    extract_links "docs/LINKS.md"
else
    echo -e "${YELLOW}⚠${NC} docs/LINKS.md not found"
fi
echo ""

echo "Checking links in README.md..."
echo "-----------------------------------"
if [ -f "README.md" ]; then
    extract_links "README.md"
else
    echo -e "${YELLOW}⚠${NC} README.md not found"
fi
echo ""

echo "Checking links in skills/*/SKILL.md..."
echo "-----------------------------------"
for skill_dir in skills/*/; do
    if [ -d "$skill_dir" ]; then
        skill_file="${skill_dir}SKILL.md"
        if [ -f "$skill_file" ]; then
            echo "Checking $skill_file..."
            extract_links "$skill_file"
            echo ""
        fi
    fi
done

echo "=========================================="
echo "SUMMARY"
echo "=========================================="
echo -e "Total links found:    $TOTAL_LINKS"
echo -e "Successful (200/301): ${GREEN}$SUCCESS_LINKS${NC}"
echo -e "Failed:               ${RED}$FAILED_LINKS${NC}"
echo -e "Skipped (local):      ${YELLOW}$SKIPPED_LINKS${NC}"
echo ""

if [ $FAILED_LINKS -eq 0 ]; then
    echo -e "${GREEN}✓ All links are valid!${NC}"
    exit 0
else
    echo -e "${RED}✗ Found $FAILED_LINKS broken link(s)${NC}"
    exit 1
fi
