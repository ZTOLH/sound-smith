#!/usr/bin/env python3
"""Validate the consolidated docs/i18n/<code>/README.md structure.

Checks:
  1. Root README.md and docs/i18n/LANGUAGES.md exist; no flat README.<code>.md
  2. Every language listed in LANGUAGES.md has docs/i18n/<code>/README.md
  3. Every README has a compact pure-Markdown switcher line with common
     languages and a link to the complete language index (no <details>)
  4. All switcher links and body relative links resolve to existing files
  5. No unreplaced @CODE@ placeholders and balanced code fences
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "docs", "i18n", "LANGUAGES.md")
COMMON = ["zh-CN", "en", "ko", "ja", "ru", "es", "fr", "de", "pt", "it"]


def main():
    errors = []
    if not os.path.isfile(INDEX):
        print("MISSING docs/i18n/LANGUAGES.md")
        return 1
    index_text = open(INDEX, encoding="utf-8").read()
    index_entries = re.findall(
        r"^\s*-\s*\[[^\]]+\]\(([^)]*README\.md)\)\s*—\s*`([A-Za-z-]+)`", index_text, re.M)
    codes = [c for _, c in index_entries]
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

    # every language index link must exist
    for link, code in index_entries:
        target = os.path.normpath(os.path.join("docs/i18n", link))
        if target not in all_files:
            errors.append(f"LANGUAGES.md links to missing file: {link} ({code})")
    if len(set(codes)) != len(codes):
        errors.append("duplicate language codes in LANGUAGES.md entries")

    for p in sorted(expected & all_files):
        if not p.endswith("README.md"):
            continue
        code = "zh-CN" if p == "README.md" else p.split("/")[2]
        txt = open(os.path.join(ROOT, p), encoding="utf-8").read()
        lines = txt.split("\n")
        first = lines[0]
        head = txt.split("\n# ", 1)[0]
        if "<details>" in head:
            errors.append(f"{p}: unexpected <details> block in header (mobile rendering issue)")
        if f"全部 {n} 种语言 →" not in first:
            errors.append(f"{p}: missing quick switcher / index link in first line")
        if len(first) > 600:
            errors.append(f"{p}: switcher line too long ({len(first)} chars)")
        links = re.findall(r"\]\(([^)]+)\)", first)
        bolds = re.findall(r"\*\*([^*]+)\*\*", first)
        idx_links = [x for x in links if x.endswith("LANGUAGES.md")]
        lang_links = [x for x in links if not x.endswith("LANGUAGES.md")]
        if len(idx_links) != 1:
            errors.append(f"{p}: expected exactly 1 language index link, got {len(idx_links)}")
        elif not os.path.isfile(os.path.join(ROOT, os.path.normpath(
                os.path.join(os.path.dirname(p) or ".", idx_links[0])))):
            errors.append(f"{p}: index link broken: {idx_links[0]}")
        if len(lang_links) + len(bolds) != len(COMMON):
            errors.append(f"{p}: common switcher has {len(lang_links)} links + {len(bolds)} bold (expected {len(COMMON)})")
        targets = set()
        for link in lang_links:
            target = os.path.normpath(os.path.join(os.path.dirname(p) or ".", link))
            if target not in all_files:
                errors.append(f"{p}: broken switcher link {link}")
            if target == "README.md":
                targets.add("zh-CN")
            else:
                mm = re.fullmatch(r"docs/i18n/([A-Za-z-]+)/README\.md", target)
                if mm:
                    targets.add(mm.group(1))
        covered = targets | ({code} if code in COMMON else set())
        if covered != set(COMMON):
            errors.append(f"{p}: common switcher does not cover all 10 common languages")
        if len(bolds) != (1 if code in COMMON else 0):
            errors.append(f"{p}: expected {1 if code in COMMON else 0} bold current language, got {len(bolds)}")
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
    print(f"I18N CHECK OK ({n} languages, {len(expected)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
