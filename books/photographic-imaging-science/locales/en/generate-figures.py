#!/usr/bin/env python3
"""Project English labels onto the book's computed SVG diagrams."""

from __future__ import annotations

import html
import json
import re
from collections.abc import Iterable
from pathlib import Path
from xml.etree import ElementTree as ET


HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1]
SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])
HAN = re.compile(r"[\u3400-\u9fff]")
SPACES = re.compile(r"\s+")


def label_map(name: str) -> dict[str, str]:
    return json.loads((HERE / name).read_text())


def translated(text: str, labels: dict[str, str]) -> str:
    if not HAN.search(text):
        return text
    normalized = SPACES.sub(" ", html.unescape(text)).strip()
    if text in labels:
        return labels[text]
    if normalized in labels:
        return labels[normalized]
    raise ValueError(f"Missing English figure label: {text!r}")


def coordinates(text: str) -> tuple[float, float, float, float]:
    x, y, w, h = map(float, re.split(r"[,\s]+", text.strip()))
    return x, y, x + w, y + h


def line_width(text: str, size: float) -> float:
    # A conservative estimate for the figures' Arial/sans-serif Latin text.
    widths = (
        0.30 if char in " ilI.,':!|"
        else 0.90 if char in "MW%@"
        else 0.67 if char.isupper()
        else 0.58
        for char in text
    )
    return size * sum(widths)


def fit_text(region: ET.Element, text: Iterable[ET.Element]) -> None:
    view = region.get("viewBox")
    if view is None:
        return
    left, _, right, _ = coordinates(view)
    rows: dict[float, list[ET.Element]] = {}
    for node in text:
        if node.get("x") is None or node.get("y") is None:
            continue
        try:
            y = float(node.get("y"))
            float(node.get("x"))
        except ValueError:
            continue
        rows.setdefault(y, []).append(node)
    for peers in rows.values():
        peers.sort(key=lambda node: float(node.get("x")))
        for i, node in enumerate(peers):
            # Subfigures and transformed labels retain their own coordinate frame.
            if node.get("transform") or node.get("data-en-label") is None:
                continue
            x = float(node.get("x"))
            x0 = (x + float(peers[i - 1].get("x"))) / 2 if i else left + 5
            x1 = (x + float(peers[i + 1].get("x"))) / 2 if i + 1 < len(peers) else right - 5
            anchor = node.get("text-anchor", "start")
            width = {"start": x1 - x, "end": x - x0, "middle": 2 * min(x - x0, x1 - x)}.get(anchor, x1 - x)
            # A start label and a following end-aligned label need slightly more room.
            if width <= 14:
                continue
            style_size = re.search(r"font-size:\s*([0-9.]+)px", node.get("style", ""))
            size = float(style_size[1] if style_size else node.get("font-size", "16").removesuffix("px"))
            if line_width(node.text or "", size) > width:
                adjusted = max(8, min(size, (width - 3) / line_width(node.text or "", 1)))
                if style_size:
                    node.set("style", node.get("style").replace(style_size[0], f"font-size:{adjusted:.1f}px"))
                else:
                    node.set("font-size", f"{adjusted:.1f}")
                if line_width(node.text or "", adjusted) > width:
                    node.set("textLength", f"{width - 3:.1f}")
                    node.set("lengthAdjust", "spacingAndGlyphs")


def localize(source: Path, destination: Path, labels: dict[str, str]) -> None:
    try:
        svg = ET.parse(source).getroot()
        svg.set("{http://www.w3.org/XML/1998/namespace}lang", "en")
        for node in svg.iter():
            for name in ("aria-label", "aria-description"):
                if name in node.attrib:
                    node.set(name, translated(node.get(name), labels))
            if node.tag in {SVG + name for name in ("text", "tspan", "title", "desc")}:
                if node.text and HAN.search(node.text):
                    node.text = translated(node.text, labels)
                    node.set("data-en-label", "")
                for child in node:
                    if child.tail and HAN.search(child.tail):
                        child.tail = translated(child.tail, labels)
        # Use each SVG's own viewBox. Do not mix coordinates of nested diagrams.
        for region in svg.iter(SVG + "svg"):
            top_level_text = []
            def visit(node: ET.Element) -> None:
                for child in node:
                    if child.tag == SVG + "text":
                        top_level_text.append(child)
                    elif child.tag != SVG + "svg" and not child.get("transform"):
                        visit(child)
            visit(region)
            fit_text(region, top_level_text)
        for node in svg.iter():
            node.attrib.pop("data-en-label", None)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ET.tostring(svg, encoding="unicode") + "\n")
    except (ValueError, ET.ParseError) as error:
        raise ValueError(f"{source.relative_to(BOOK)}: {error}") from error


def main() -> None:
    numbered = label_map("figure-labels.json")
    panels = {**numbered, **label_map("interactive-labels.json")}
    inputs = [
        *((file, HERE / "figures/numbered" / file.name, numbered)
          for file in sorted((BOOK / "figures").glob("*.svg"))),
        *((file, HERE / "figures/experiments" / file.relative_to(BOOK / "interactives"), panels)
          for file in sorted((BOOK / "interactives").glob("*/*.svg"))),
    ]
    errors = []
    for source, destination, labels in inputs:
        try:
            localize(source, destination, labels)
        except ValueError as error:
            errors.append(str(error))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Generated {len(inputs)} English SVG figures.")


if __name__ == "__main__":
    main()
