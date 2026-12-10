#!/usr/bin/env python3
"""Check that each English reading page matches the source edition's mathematics and navigation."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HAN = re.compile(r"[\u3400-\u9fff]")
HEADING = re.compile(r"^(#{1,6})[ \t]+\S", re.M)
MATH = re.compile(r"(?<!\\)(\$\$|\$)(.+?)(?<!\\)\1", re.S)
MATH_LABEL = re.compile(r"\\text\{([^{}]*)\}")
NATIVE_MARKER = re.compile(r'^<div data-mb-(?:exercise|solution)="[^"\n]+"[^>\n]*>', re.M)
LINK = re.compile(r"\]\(([^)\n]+)\)")
PLACEHOLDER = re.compile(r"XQ\d+QX")
FIRST_TABLE_CELL = re.compile(r"^\|([^|\n]*)\|", re.M)


def compact(value: str) -> str:
    return re.sub(r"\s+", "", value)


def matching_formula(zh: str, en: str) -> bool:
    source_labels = list(MATH_LABEL.finditer(zh))
    target_labels = list(MATH_LABEL.finditer(en))
    if len(source_labels) != len(target_labels):
        return False

    source_parts = []
    target_parts = []
    left = right = 0
    for original, translated in zip(source_labels, target_labels):
        source_parts.append(zh[left:original.start()])
        target_parts.append(en[right:translated.start()])
        left = original.end()
        right = translated.end()
        if HAN.search(original[1]):
            if not translated[1].strip() or HAN.search(translated[1]):
                return False
            if re.findall(r"(?<!\\)\$([^$]+)\$", original[1]) != re.findall(
                r"(?<!\\)\$([^$]+)\$", translated[1]
            ):
                return False
        elif compact(original[1]) != compact(translated[1]):
            return False
    source_parts.append(zh[left:])
    target_parts.append(en[right:])
    return [compact(part) for part in source_parts] == [compact(part) for part in target_parts]


def link_targets(text: str) -> tuple[list[str], list[str]]:
    external = []
    pages = []
    for link in LINK.findall(text):
        if link.startswith(("http://", "https://", "mailto:", "tel:")):
            external.append(link)
        elif link.startswith("#"):
            pages.append("#")
        else:
            pages.append(link.split("#", 1)[0])
    return external, pages


def compare_page(source: str, translated: str, keep_chinese_terms: bool = False) -> list[str]:
    errors = []
    prose = translated
    if keep_chinese_terms:
        source_terms = [
            term.strip() for term in FIRST_TABLE_CELL.findall(source)
            if HAN.search(term) and term.strip() != "中文术语"
        ]
        english_terms = [
            term.strip() for term in FIRST_TABLE_CELL.findall(translated) if HAN.search(term)
        ]
        if source_terms != english_terms:
            errors.append("original Chinese glossary terms changed")
        original_terms = set(source_terms)
        prose = FIRST_TABLE_CELL.sub(
            lambda match: "| |" if match[1].strip() in original_terms else match[0], translated
        )
    if not translated.strip() or HAN.search(prose) or PLACEHOLDER.search(translated):
        errors.append("unfinished English text")
    if HEADING.findall(source) != HEADING.findall(translated):
        errors.append("heading levels or order changed")
    if NATIVE_MARKER.findall(source) != NATIVE_MARKER.findall(translated):
        errors.append("exercise and solution identifiers changed")
    if link_targets(source) != link_targets(translated):
        errors.append("link targets changed")

    original_math = MATH.findall(source)
    english_math = MATH.findall(translated)
    if len(original_math) != len(english_math):
        errors.append(f"formula count changed from {len(original_math)} to {len(english_math)}")
    source_display = [value for kind, value in original_math if kind == "$$"]
    target_display = [value for kind, value in english_math if kind == "$$"]
    if len(source_display) != len(target_display) or any(
        not matching_formula(zh, en) for zh, en in zip(source_display, target_display)
    ):
        errors.append("displayed formulas changed")

    # Inline formulas sometimes move within a sentence to fit English word order.
    source_inline = Counter(compact(value) for kind, value in original_math if kind == "$")
    target_inline = Counter(compact(value) for kind, value in english_math if kind == "$")
    missing = list((source_inline - target_inline).elements())
    extra = list((target_inline - source_inline).elements())
    equal_inline_count = len(missing) == len(extra)
    for zh in missing:
        match = next((i for i, en in enumerate(extra) if matching_formula(zh, en)), None)
        if match is None:
            errors.append(f"inline formula changed: {zh[:85]}")
            break
        extra.pop(match)
    if not equal_inline_count:
        errors.append("English inline formula count differs")
    return errors


def main() -> None:
    book = json.loads((ROOT / "book.json").read_text(encoding="utf-8"))
    english = book["locales"]["en"]["chapters"]
    chapters = book["chapters"]
    if set(english) != {chapter["id"] for chapter in chapters}:
        raise SystemExit("The English edition must cover every reader page.")

    errors = []
    expected_paths = set()
    exercise_count = 0
    for chapter in chapters:
        filename = chapter["file"]
        source_file = ROOT / filename
        target_file = ROOT / english[chapter["id"]]["file"]
        if target_file != ROOT / "locales" / "en" / filename or target_file in expected_paths:
            errors.append(f"{filename}: unexpected or repeated English file")
            continue
        expected_paths.add(target_file)
        if not target_file.is_file():
            errors.append(f"{filename}: missing English file")
            continue
        original = source_file.read_text(encoding="utf-8")
        translated = target_file.read_text(encoding="utf-8")
        page_errors = compare_page(original, translated, keep_chinese_terms=filename == "TERM_INDEX.md")
        errors.extend(f"{filename}: {error}" for error in page_errors)
        exercise_count += translated.count('data-mb-exercise="')

    if set((ROOT / "locales" / "en").rglob("*.md")) != expected_paths:
        errors.append("English manuscript files differ from the chapter list.")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Matched {len(chapters)} reading pages and {exercise_count} exercises in both editions.")


if __name__ == "__main__":
    main()
