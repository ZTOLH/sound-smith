#!/usr/bin/env python3
"""Validate the consolidated docs/i18n/<code>/README.md structure.

Checks:
  1. Root README.md and docs/i18n/LANGUAGES.md exist; no flat README.<code>.md
  2. Every language listed in LANGUAGES.md has docs/i18n/<code>/README.md
  3. Every README has the collapsed switcher with all languages and bold current
  4. All switcher links and body relative links resolve to existing files
  5. No unreplaced @CODE@ placeholders and balanced code fences
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "docs", "i18n", "LANGUAGES.md")


def main():
    errors = []
    if not os.path.isfile(INDEX):
        print("MISSING docs/i18n/LANGUAGES.md")
        return 1
    index_text = open(INDEX, encoding="utf-8").read()
    codes = re.findall(r"^\|\s*[^|]+\|\s*`([A-Za-z-]+)`\s*\|", index_text, re.M)
    if not codes:
        print("No language codes found in docs/i18n/LANGUAGES.md")
        return 1
    n = len(codes)
    if len(set(codes)) != n:
        errors.append("duplicate language codes in LANGUAGES.md")

    all_files = set()
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules")]
        for fn in filenames:
            all_files.add(os.path.relpath(os.path.join(dirpath, fn), ROOT))

    expected = {"README.md", "docs/i18n/LANGUAGES.md"} | {
        f"docs/i18n/{c}/README.md" for c in codes if c != "zh-CN"
    }
    for p in sorted(expected - all_files):
        errors.append(f"MISSING {p}")
    for p in sorted(all_files):
        if re.fullmatch(r"README\.[A-Za-z-]+\.md", p):
            errors.append(f"FLAT FILE {p} (move to docs/i18n/<code>/README.md)")

    for p in sorted(expected & all_files):
        if not p.endswith("README.md"):
            continue
        code = "zh-CN" if p == "README.md" else p.split("/")[2]
        txt = open(os.path.join(ROOT, p), encoding="utf-8").read()
        lines = txt.split("\n")
        if f"全部 {n} 种语言 →" not in lines[0]:
            errors.append(f"{p}: missing quick switcher in first line")
        if "<details>" not in txt or "</details>" not in txt:
            errors.append(f"{p}: missing collapsed switcher")
            continue
        detail = txt.split("<details>", 1)[1].split("</details>", 1)[0]
        links = re.findall(r"\]\(([^)]+)\)", detail)
        bolds = re.findall(r"\*\*([^*]+)\*\*", detail)
        if len(links) != n - 1 or len(bolds) != 1:
            errors.append(f"{p}: switcher has {len(links)} links / {len(bolds)} bold (expected {n - 1}/1)")
            continue
        targets = set()
        for link in links:
            target = os.path.normpath(os.path.join(os.path.dirname(p) or ".", link))
            if target not in all_files:
                errors.append(f"{p}: broken switcher link {link}")
            if target == "README.md":
                targets.add("zh-CN")
            else:
                mm = re.fullmatch(r"docs/i18n/([A-Za-z-]+)/README\.md", target)
                if mm:
                    targets.add(mm.group(1))
        if targets != set(codes) - {code}:
            errors.append(f"{p}: switcher target set mismatch")
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", "\n".join(lines[1:])):
            part = m.group(1).partition("#")[0]
            if not part or part.startswith(("http://", "https://", "mailto:", "/")):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(p) or ".", part))
            if not os.path.exists(os.path.join(ROOT, target)):
                errors.append(f"{p}: broken body link {m.group(1)}")
        if "@CODE@" in txt:
            errors.append(f"{p}: unreplaced @CODE@")
        if txt.count("```") % 2:
            errors.append(f"{p}: unbalanced code fences")

    if errors:
        print(f"I18N CHECK FAILED ({len(errors)} issues):")
        for e in errors[:60]:
            print("  -", e)
        return 1
    print(f"I18N CHECK OK ({n} languages, {len(expected)} READMEs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
