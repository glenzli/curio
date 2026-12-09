#!/usr/bin/env python3
"""Check that the English manuscript preserves the Chinese edition's contracts."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
HAN = re.compile(r"[\u3400-\u9fff]")
HEADINGS = re.compile(r"^(#{1,6})\s+", re.M)
MATH = re.compile(r"(?<!\\)(\$\$|\$)(.+?)(?<!\\)\1", re.S)
MARKERS = re.compile(r'<div data-mb-(?:component|exercise|solution)="[^"]+"[^>]*>')
EXTERNAL = re.compile(r"\]\(((?:https?://|mailto:)[^\n )]+)\)")
FIGURE_NUMBERS = re.compile(r"!\[(?:图|Figure)\s+(\d+\.\d+)")
SVG_PATHS = re.compile(r"!\[[^\]]*\]\(([^)]+\.svg)\)")
SVG_TEXT = {"text", "title", "desc", "tspan"}
TEXT_TRANSLATIONS = {
    "档": "stops",
    "绿色为": "green:",
    "对几乎处处的 ": "for almost every ",
    "Log 解码": "Log decoding",
    "工作色域变换": "working gamut conversion",
    "色调/外观映射": "tone and look mapping",
    "显示编码": "display encoding",
    "打包码值": "packed codes",
    "解压与线性化": "decompression and linearization",
    "黑电平/坏点校正": "black-level and bad-pixel correction",
    "去马赛克": "demosaicing",
    "白平衡与颜色矩阵": "white balance and color matrix",
    "降噪、色调与输出编码": "denoising, tone mapping, and output encoding",
    "像面": "image plane",
    "光量补偿因子": "exposure factor",
    "正程": "forward stroke",
    "反程": "return stroke",
    "瞳面积": "pupil area",
    "编码值": "encoded value",
    "物距/视角/光圈": "Distance, field, aperture",
    "瞳与波前": "Pupil and wavefront",
    "像素积分": "Pixel integration",
    "采样与处理": "Sampling and processing",
}


def math(source: str) -> Counter:
    def canonical(value: str) -> str:
        value = re.sub(
            r"\\text\{([^{}]+)\}",
            lambda match: r"\text{" + TEXT_TRANSLATIONS.get(match[1], match[1]) + "}",
            value,
        )
        return re.sub(r"\s+", "", value)

    return Counter((kind, canonical(value)) for kind, value in MATH.findall(source))


def geometry(file: Path) -> list[tuple[str, dict]]:
    labels = {"aria-label", "aria-description", "{http://www.w3.org/XML/1998/namespace}lang"}
    return [
        (node.tag, {k: v for k, v in node.attrib.items() if k not in labels})
        for node in ET.parse(file).getroot().iter()
        if node.tag.rsplit("}", 1)[-1] not in SVG_TEXT
    ]


def main() -> None:
    data = json.loads((ROOT / "book.json").read_text())
    edition = data["locales"]["en"]["chapters"]
    english = ROOT / "locales/en"
    errors = []
    exercise_count = component_count = 0
    asset_pairs = set()
    for chapter in data["chapters"]:
        key = chapter["id"]
        source = ROOT / chapter["file"]
        target = ROOT / edition[key]["file"]
        zh, en = source.read_text(), target.read_text()
        for name, predicate in {
            "English text still contains Chinese": not HAN.search(en),
            "heading levels or order": HEADINGS.findall(zh) == HEADINGS.findall(en),
            "exercise, solution or interactive IDs": MARKERS.findall(zh) == MARKERS.findall(en),
            "external references": EXTERNAL.findall(zh) == EXTERNAL.findall(en),
            "figure numbering": FIGURE_NUMBERS.findall(zh) == FIGURE_NUMBERS.findall(en),
        }.items():
            if not predicate:
                errors.append(f"{source.name}: {name}")
        expected, translated = math(zh), math(en)
        if expected != translated:
            errors.append(f"{source.name}: math changed. Missing {list((expected - translated).elements())[:5]}, added {list((translated - expected).elements())[:5]}")
        source_assets, target_assets = SVG_PATHS.findall(zh), SVG_PATHS.findall(en)
        if len(source_assets) != len(target_assets):
            errors.append(f"{source.name}: number of SVG references")
        for a, b in zip(source_assets, target_assets):
            asset_pairs.add((source.parent / a, target.parent / b))
        exercise_count += en.count('data-mb-exercise="')
        component_count += en.count('data-mb-component="')

    for original, translated in sorted(asset_pairs):
        if not translated.is_file():
            errors.append(f"Missing SVG: {translated.relative_to(english)}")
        elif geometry(original) != geometry(translated):
            errors.append(f"Diagram geometry changed: {translated.relative_to(english)}")
        else:
            tree = ET.parse(translated).getroot()
            if any(
                HAN.search(node.get("aria-label", ""))
                or node.tag.rsplit("}", 1)[-1] in SVG_TEXT and HAN.search("".join(node.itertext()))
                for node in tree.iter()
            ):
                errors.append(f"Untranslated diagram label: {translated.relative_to(english)}")
    labels = json.loads((english / "interactive-labels.json").read_text())
    for source, target in labels.items():
        if source.count("{}") != target.count("{}") or HAN.search(target):
            errors.append(f"Malformed interactive label: {source[:120]}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Matched {len(edition)} reading pages, {exercise_count} exercises, "
          f"{component_count} interactive placements, {len(asset_pairs)} SVGs, "
          f"and {len(labels)} English interactive labels.")


if __name__ == "__main__":
    main()
