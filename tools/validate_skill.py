"""Validate a skill folder: frontmatter, headings, reference links, size, placeholders.

Usage: python tools/validate_skill.py _skill-v2.1
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
target = ROOT / sys.argv[1]
errors, warnings = [], []

skill_md = target / "SKILL.md"
if not skill_md.exists():
    sys.exit("missing SKILL.md")
text = skill_md.read_text(encoding="utf-8")
lines = text.splitlines()

# Frontmatter
if not text.startswith("---\n"):
    errors.append("SKILL.md must start with frontmatter")
else:
    end = text.find("\n---\n", 4)
    fm = text[4:end]
    for key in ("name", "description"):
        if not re.search(rf"^{key}: .+", fm, re.M):
            errors.append(f"frontmatter missing {key}")
    m = re.search(r"^description: (.+)$", fm, re.M)
    if m and len(m.group(1)) > 1024:
        warnings.append(f"description is {len(m.group(1))} chars (>1024)")

# Headings and numbering
h1 = [l for l in lines if re.match(r"^# \d+\.", l)]
nums = [int(re.match(r"^# (\d+)\.", l).group(1)) for l in h1]
if nums != list(range(1, len(nums) + 1)):
    errors.append(f"top-level chapter numbers not sequential: {nums}")
if len(set(l for l in lines if l.startswith("#"))) != len([l for l in lines if l.startswith("#")]):
    pass
# duplicate chapter titles
titles = [l for l in h1]
dups = {t for t in titles if titles.count(t) > 1}
if dups:
    errors.append(f"duplicate chapter titles: {sorted(dups)}")

# Reference links
ref_dir = target / "references"
linked = set(re.findall(r"`(references/[a-z0-9\-]+\.md)`", text))
for rel in sorted(linked):
    if not (target / rel).exists():
        errors.append(f"linked reference missing: {rel}")
if ref_dir.exists():
    for f in sorted(ref_dir.glob("*.md")):
        rel = f"references/{f.name}"
        if rel not in linked:
            warnings.append(f"reference not linked from SKILL.md: {rel}")
        if len(f.read_text(encoding="utf-8")) < 1500:
            warnings.append(f"reference file is very short: {rel}")

# Placeholders / TODO
for bad in ("TODO", "TBD", "FIXME", "lorem ipsum"):
    if re.search(bad, text, re.I):
        errors.append(f"placeholder text found: {bad}")

# Size
words = len(text.split())
print(f"{target.name}: SKILL.md {len(text.encode('utf-8'))} bytes, {len(lines)} lines, {words} words")
if ref_dir.exists():
    for f in sorted(ref_dir.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        print(f"  {f.name}: {len(t.encode('utf-8'))} bytes, {t.count(chr(10)) + 1} lines, {len(t.split())} words")
for w in warnings:
    print("WARN:", w)
for e in errors:
    print("ERROR:", e)
print("RESULT:", "PASS" if not errors else f"FAIL ({len(errors)} errors)")
sys.exit(0 if not errors else 1)
