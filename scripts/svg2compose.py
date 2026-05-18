#!/usr/bin/env python3
"""
Convert SF Symbol SVG to Compose ImageVector Kotlin code.

Usage:
  python3 svg2compose.py eye.fill                     # by symbol name (looks up in ../symbols/)
  python3 svg2compose.py /path/to/eye.fill.svg        # by file path
  python3 svg2compose.py eye.fill scissors scalemass   # multiple at once

Output: Kotlin code for each symbol, ready to paste into a Compose project.
"""

import sys
import os
import re
import xml.etree.ElementTree as ET

SYMBOLS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "symbols")


def svg_to_compose(svg_path: str, var_name: str) -> str:
    """Parse an SVG file and generate Compose ImageVector Kotlin code."""
    tree = ET.parse(svg_path)
    root = tree.getroot()
    ns = {"svg": "http://www.w3.org/2000/svg"}

    # Parse viewBox
    viewbox = root.get("viewBox", "0 0 24 24")
    parts = viewbox.split()
    vw = float(parts[2]) - float(parts[0])
    vh = float(parts[3]) - float(parts[1])

    # Collect all <path> elements
    paths = root.findall(".//svg:path", ns)
    if not paths:
        paths = root.findall(".//path")

    # Build Kotlin code
    lines = []
    lines.append(f"    val {var_name}: ImageVector by lazy {{")
    lines.append(f"        ImageVector.Builder(")
    lines.append(f'            name = "{var_name}",')
    lines.append(f"            defaultWidth = 24.dp,")
    lines.append(f"            defaultHeight = 24.dp,")
    lines.append(f"            viewportWidth = {vw}f,")
    lines.append(f"            viewportHeight = {vh}f,")
    lines.append(f"        ).apply {{")

    for path_el in paths:
        d = path_el.get("d", "")
        if not d.strip():
            continue
        lines.append(f"            path(fill = SolidColor(Color.Black)) {{")
        lines.extend(convert_path_data(d, indent=16))
        lines.append(f"            }}")

    lines.append(f"        }}.build()")
    lines.append(f"    }}")
    return "\n".join(lines)


def convert_path_data(d: str, indent: int = 16) -> list:
    """Convert SVG path data string to Compose path builder calls."""
    pad = " " * indent
    result = []

    # Tokenize: split into commands + numbers
    tokens = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?[0-9]*\.?[0-9]+", d)

    i = 0
    cmd = ""
    while i < len(tokens):
        t = tokens[i]
        if t.isalpha():
            cmd = t
            i += 1
            continue

        if cmd == "M":
            x, y = float(tokens[i]), float(tokens[i + 1])
            result.append(f"{pad}moveTo({fmt(x)}f, {fmt(y)}f)")
            i += 2
            cmd = "L"  # subsequent coords are implicit lineTo
        elif cmd == "m":
            x, y = float(tokens[i]), float(tokens[i + 1])
            result.append(f"{pad}moveToRelative({fmt(x)}f, {fmt(y)}f)")
            i += 2
            cmd = "l"
        elif cmd == "L":
            x, y = float(tokens[i]), float(tokens[i + 1])
            result.append(f"{pad}lineTo({fmt(x)}f, {fmt(y)}f)")
            i += 2
        elif cmd == "l":
            x, y = float(tokens[i]), float(tokens[i + 1])
            result.append(f"{pad}lineToRelative({fmt(x)}f, {fmt(y)}f)")
            i += 2
        elif cmd == "H":
            x = float(tokens[i])
            result.append(f"{pad}horizontalLineTo({fmt(x)}f)")
            i += 1
        elif cmd == "h":
            x = float(tokens[i])
            result.append(f"{pad}horizontalLineToRelative({fmt(x)}f)")
            i += 1
        elif cmd == "V":
            y = float(tokens[i])
            result.append(f"{pad}verticalLineTo({fmt(y)}f)")
            i += 1
        elif cmd == "v":
            y = float(tokens[i])
            result.append(f"{pad}verticalLineToRelative({fmt(y)}f)")
            i += 1
        elif cmd == "C":
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x2, y2 = float(tokens[i + 2]), float(tokens[i + 3])
            x, y = float(tokens[i + 4]), float(tokens[i + 5])
            result.append(f"{pad}curveTo({fmt(x1)}f, {fmt(y1)}f, {fmt(x2)}f, {fmt(y2)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 6
        elif cmd == "c":
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x2, y2 = float(tokens[i + 2]), float(tokens[i + 3])
            x, y = float(tokens[i + 4]), float(tokens[i + 5])
            result.append(f"{pad}curveToRelative({fmt(x1)}f, {fmt(y1)}f, {fmt(x2)}f, {fmt(y2)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 6
        elif cmd == "S":
            x2, y2 = float(tokens[i]), float(tokens[i + 1])
            x, y = float(tokens[i + 2]), float(tokens[i + 3])
            result.append(f"{pad}reflectiveCurveTo({fmt(x2)}f, {fmt(y2)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 4
        elif cmd == "s":
            x2, y2 = float(tokens[i]), float(tokens[i + 1])
            x, y = float(tokens[i + 2]), float(tokens[i + 3])
            result.append(f"{pad}reflectiveCurveToRelative({fmt(x2)}f, {fmt(y2)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 4
        elif cmd == "Q":
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x, y = float(tokens[i + 2]), float(tokens[i + 3])
            result.append(f"{pad}quadTo({fmt(x1)}f, {fmt(y1)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 4
        elif cmd == "q":
            x1, y1 = float(tokens[i]), float(tokens[i + 1])
            x, y = float(tokens[i + 2]), float(tokens[i + 3])
            result.append(f"{pad}quadToRelative({fmt(x1)}f, {fmt(y1)}f, {fmt(x)}f, {fmt(y)}f)")
            i += 4
        elif cmd == "A":
            rx, ry = float(tokens[i]), float(tokens[i + 1])
            rot = float(tokens[i + 2])
            large = int(float(tokens[i + 3]))
            sweep = int(float(tokens[i + 4]))
            x, y = float(tokens[i + 5]), float(tokens[i + 6])
            result.append(
                f"{pad}arcTo({fmt(rx)}f, {fmt(ry)}f, {fmt(rot)}f, "
                f"isMoreThanHalf = {'true' if large else 'false'}, "
                f"isPositiveArc = {'true' if sweep else 'false'}, "
                f"{fmt(x)}f, {fmt(y)}f)"
            )
            i += 7
        elif cmd == "a":
            rx, ry = float(tokens[i]), float(tokens[i + 1])
            rot = float(tokens[i + 2])
            large = int(float(tokens[i + 3]))
            sweep = int(float(tokens[i + 4]))
            x, y = float(tokens[i + 5]), float(tokens[i + 6])
            result.append(
                f"{pad}arcToRelative({fmt(rx)}f, {fmt(ry)}f, {fmt(rot)}f, "
                f"isMoreThanHalf = {'true' if large else 'false'}, "
                f"isPositiveArc = {'true' if sweep else 'false'}, "
                f"{fmt(x)}f, {fmt(y)}f)"
            )
            i += 7
        elif cmd in ("Z", "z"):
            result.append(f"{pad}close()")
            i += 0  # Z has no params, cmd letter already consumed
        else:
            i += 1  # skip unknown

    return result


def fmt(v: float) -> str:
    """Format a float, stripping trailing zeros."""
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s


def symbol_to_var_name(name: str) -> str:
    """Convert SF Symbol name to Kotlin variable name: 'eye.fill' → 'EyeFill'."""
    parts = name.replace("-", ".").split(".")
    return "".join(p.capitalize() for p in parts)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    print("// Generated by svg2compose.py — SF Symbols → Compose ImageVector")
    print("// Requires: import androidx.compose.ui.graphics.{Color, SolidColor}")
    print("//           import androidx.compose.ui.graphics.vector.{ImageVector, path}")
    print("//           import androidx.compose.ui.unit.dp")
    print()

    for arg in sys.argv[1:]:
        # Resolve file path
        if os.path.isfile(arg):
            svg_path = arg
            name = os.path.splitext(os.path.basename(arg))[0]
        else:
            # Treat as symbol name
            name = arg.removesuffix(".svg")
            svg_path = os.path.join(SYMBOLS_DIR, f"{name}.svg")
            if not os.path.isfile(svg_path):
                print(f"    // ERROR: symbol '{name}' not found at {svg_path}")
                continue

        var_name = symbol_to_var_name(name)
        print(f"    /** SF Symbol: {name} */")
        print(svg_to_compose(svg_path, var_name))
        print()


if __name__ == "__main__":
    main()
