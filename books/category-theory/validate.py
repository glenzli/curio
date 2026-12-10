#!/usr/bin/env python3
"""Repository-local consistency checks for the category theory textbook."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from validate_bilingual import main as check_bilingual


ROOT = Path(__file__).resolve().parent
CHAPTER_FILE = re.compile(r"^(?:[0-9][0-9]|[ABCE])_.*\.md$")
CHAPTER_TITLE = re.compile(r"^# (序章|第[^：:\n]+章|附录 [ABCE])(?=[：:\n])", re.M)
CONTENTS_FILE = re.compile(r"^(?:[0-9]{2}|[A-Z])_.*\.md$")
MARKDOWN_LINK = re.compile(r"\[[^\]\n]+\]\(([^)]+)\)")
EXTERNAL_INPUT = re.compile(
    r"^\*\*外部输入(?:定理|推论|引理|命题|构造)\s+((?:[0-9]+|[A-Z])\.[0-9A-Z]+)(?=[.（( ])",
    re.M,
)
INDEX_ROW = re.compile(r"^- (?:第 ([0-9]+) 章|附录 ([A-Z]))：([^。\n]+)。$", re.M)
EXERCISE = re.compile(r"^\*\*练习\s+([0-9]+|[A-Z])\.([0-9]+)\.\*\*", re.M)
ANSWER = re.compile(r"^\*\*答案\s+([0-9]+|[A-Z])\.([0-9]+)\.\*\*", re.M)
ANSWER_SECTION = re.compile(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", re.M | re.S)
NUMBERED_PART = re.compile(r"^([0-9]+)\. ", re.M)
BOOK_EXERCISE = re.compile(r'^<div data-mb-exercise="([^"\n]+)">$', re.M)
BOOK_SOLUTION_TARGET = re.compile(
    r'^<div data-mb-solution="[^"\n]+" data-mb-for="([^"\n]+)">$',
    re.M,
)
FORBIDDEN = (
    "证明草图",
    "完整证明需要",
    "审查标记",
    "[TODO",
    "TODO",
    "placeholder",
)


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def check_links(md_files: list[Path], reader_pages: set[Path], failures: list[str]) -> None:
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        for match in MARKDOWN_LINK.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            destination = (path.parent / target_path).resolve()
            if not destination.exists():
                fail(f"missing link in {path.name}: {target}", failures)
            elif (
                path in reader_pages
                and destination.suffix == ".md"
                and destination not in reader_pages
            ):
                fail(f"reader page {path.name} links to unlisted Markdown: {target}", failures)


def read_section(path: Path, heading: str, failures: list[str]) -> str:
    text = path.read_text(encoding="utf-8")
    section = re.search(rf"^## {re.escape(heading)}[ \t]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if section is None:
        fail(f"missing section in {path.name}: {heading}", failures)
        return ""
    return section.group(1)


def check_contents(md_files: list[Path], failures: list[str]) -> set[Path]:
    readme = ROOT / "README.md"
    contents = read_section(readme, "总目录", failures)
    available = {path.name for path in md_files if CHAPTER_FILE.fullmatch(path.name)}
    ordered = [
        target for target in MARKDOWN_LINK.findall(contents) if CONTENTS_FILE.fullmatch(target)
    ]
    listed = Counter(ordered)
    for filename in sorted(available - listed.keys()):
        fail(f"missing chapter or appendix in contents: {filename}", failures)
    for filename, count in sorted(listed.items()):
        if count > 1:
            fail(f"repeated chapter or appendix in contents: {filename}", failures)

    try:
        manifest = json.loads((ROOT / "book.json").read_text(encoding="utf-8"))
        book_files = [entry["file"] for entry in manifest["chapters"]]
        registered = Counter(book_files)
    except (OSError, ValueError, KeyError, TypeError) as error:
        fail(f"cannot read the Markdown Book chapter list: {error}", failures)
        return set()

    readme_targets = {
        target.partition("#")[0]
        for target in MARKDOWN_LINK.findall(readme.read_text(encoding="utf-8"))
    }
    expected = {path.name for path in md_files if path.name in readme_targets}
    expected.add(readme.name)
    if registered != Counter(expected):
        fail("Markdown Book pages do not match the reader pages linked from README.md", failures)
    if book_files[: len(ordered) + 1] != [readme.name, *ordered]:
        fail("Markdown Book chapter order does not match the contents", failures)
    return {path for path in md_files if path.name in registered}


def check_external_index(md_files: list[Path], failures: list[str]) -> None:
    section = read_section(ROOT / "THEOREM_DEPENDENCIES.md", "正文编号索引", failures)
    defined: Counter[str] = Counter()
    for path in md_files:
        defined.update(EXTERNAL_INPUT.findall(path.read_text(encoding="utf-8")))

    indexed: Counter[str] = Counter()
    for chapter, appendix, entries in INDEX_ROW.findall(section):
        group = chapter or appendix
        for label in entries.split("，"):
            label = label.strip()
            if label.partition(".")[0] != group:
                fail(f"external input under the wrong heading: {label}", failures)
            indexed[label] += 1

    for label in sorted(defined.keys() - indexed.keys()):
        fail(f"external input missing from index: {label}", failures)
    for label in sorted(indexed.keys() - defined.keys()):
        fail(f"external input index points to no external statement: {label}", failures)
    for label in sorted(defined.keys() | indexed.keys()):
        if defined[label] > 1 or indexed[label] > 1:
            fail(f"external input number repeated in manuscript or index: {label}", failures)


def check_structure(chapter_files: list[Path], failures: list[str]) -> None:
    for path in chapter_files:
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^##\s+(?:\d+(?:\.\d+)*\s+)?(?:练习|习题)\s*$", text, re.M):
            fail(f"missing exercise section in {path.name}", failures)


def check_forbidden_markers(md_files: list[Path], failures: list[str]) -> None:
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        for marker in FORBIDDEN:
            if marker in text:
                fail(f"forbidden marker in {path.name}: {marker}", failures)


def read_comprehensive_sections(
    filename: str, heading: str, failures: list[str]
) -> dict[str, str]:
    text = (ROOT / filename).read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^{heading} 综合题 ([0-9]+)[ \t]*\n(.*?)(?=^#{{1,3}} |\Z)",
        re.M | re.S,
    )
    sections: dict[str, str] = {}
    for key, body in pattern.findall(text):
        if key in sections:
            fail(f"duplicate comprehensive heading in {filename}: problem {key}", failures)
        sections[key] = body
    if not sections:
        fail(f"missing comprehensive headings in {filename}", failures)
    return sections


def check_chapter_answers(chapter_files: list[Path], failures: list[str]) -> int:
    solution_file = ROOT / "SOLUTIONS.md"
    solutions = solution_file.read_text(encoding="utf-8")
    sections = ANSWER_SECTION.findall(solutions)
    answer_sections = dict(sections)
    for title, count in Counter(title for title, _ in sections).items():
        if count != 1:
            fail(f"repeated chapter answer heading: {title}", failures)

    seen_titles = set()
    count = 0
    for path in chapter_files:
        text = path.read_text(encoding="utf-8")
        title_match = CHAPTER_TITLE.search(text)
        if not title_match:
            fail(f"cannot identify chapter title for answers: {path.name}", failures)
            continue
        title = title_match[1]
        seen_titles.add(title)
        exercises = read_section(path, "练习", failures)
        questions = EXERCISE.findall(exercises)
        count += len(questions)
        if title not in answer_sections:
            fail(f"missing chapter answer heading: {title}", failures)
            continue
        answers = answer_sections[title]
        if questions != ANSWER.findall(answers) or len(questions) != len(set(questions)):
            fail(f"exercise and answer numbers do not match in {title}", failures)
        book_questions = BOOK_EXERCISE.findall(exercises)
        book_answers = BOOK_SOLUTION_TARGET.findall(answers)
        if len(book_questions) != len(questions) or book_questions != book_answers:
            fail(f"Markdown Book exercise and solution links do not match in {title}", failures)
        slug = title.lower().replace(" ", "-")
        if f"{solution_file.name}#{slug}" not in MARKDOWN_LINK.findall(exercises):
            fail(f"missing chapter solutions link in {path.name}", failures)
        if f"{path.name}#练习" not in MARKDOWN_LINK.findall(answers):
            fail(f"missing return link in solutions for {title}", failures)
    for title in sorted(answer_sections.keys() - seen_titles):
        fail(f"chapter answer heading without source: {title}", failures)
    return count


def check_comprehensive_answers(failures: list[str]) -> int:
    exercise_file = "COMPREHENSIVE_EXERCISES.md"
    solution_file = "COMPREHENSIVE_SOLUTIONS.md"
    problems = read_comprehensive_sections(exercise_file, "###", failures)
    answers = read_comprehensive_sections(solution_file, "##", failures)
    for key in sorted(problems.keys() | answers.keys(), key=int):
        if key not in answers:
            fail(f"missing comprehensive solution: problem {key}", failures)
            continue
        if key not in problems:
            fail(f"comprehensive solution without a problem: {key}", failures)
            continue
        book_questions = BOOK_EXERCISE.findall(problems[key])
        book_answers = BOOK_SOLUTION_TARGET.findall(answers[key])
        if len(book_questions) != 1 or book_questions != book_answers:
            fail(
                f"Markdown Book exercise and solution links do not match for comprehensive problem {key}",
                failures,
            )
        parts = NUMBERED_PART.findall(problems[key])
        answer_parts = NUMBERED_PART.findall(answers[key])
        if parts != answer_parts:
            fail(
                f"comprehensive problem {key} has parts {parts}, solution has {answer_parts}",
                failures,
            )
        anchor = f"#综合题-{key}"
        for body, target in ((problems[key], solution_file), (answers[key], exercise_file)):
            if target + anchor not in MARKDOWN_LINK.findall(body):
                fail(f"comprehensive problem {key} lacks a link to {target + anchor}", failures)

    return len(problems)


def main() -> int:
    md_files = sorted(ROOT.glob("*.md"))
    chapter_files = [path for path in md_files if CHAPTER_FILE.match(path.name)]
    failures: list[str] = []

    reader_pages = check_contents(md_files, failures)
    check_links(md_files, reader_pages, failures)
    check_external_index(md_files, failures)
    check_structure(chapter_files, failures)
    check_forbidden_markers(md_files, failures)
    exercise_count = check_chapter_answers(chapter_files, failures)
    comprehensive_count = check_comprehensive_answers(failures)

    print(f"markdown_files={len(md_files)}")
    print(f"reader_pages={len(reader_pages)}")
    print(f"structured_chapters={len(chapter_files)}")
    print(f"chapter_and_appendix_exercises={exercise_count}")
    print(f"comprehensive_exercises={comprehensive_count}")

    if failures:
        print("failures:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    check_bilingual()
    print("validation=ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
