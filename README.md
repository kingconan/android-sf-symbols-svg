# SF Symbols SVG

All 7,695 Apple SF Symbols (v7.2) as individual SVG files, with a Python script to convert them into Jetpack Compose `ImageVector` Kotlin code.

> **Why?** SF Symbols is the most comprehensive, consistent icon set available — but it's locked inside Apple platforms. This repo unlocks them as SVGs and provides a one-command pipeline to Compose `ImageVector`, so Android/KMP projects can use them too.

## What's Included

```
symbols/          # 7,695 SVG files (filled, outlined, localized variants)
scripts/          # svg2compose.py converter
index.txt         # Searchable symbol name index
```

## Quick Start

### 1. Find a Symbol

```bash
# Search by keyword
grep -i "eye" index.txt
grep -i "arrow.*right" index.txt
grep -i "camera" index.txt
```

Browse all available symbols in the `symbols/` directory, or reference the [SF Symbols catalog](https://developer.apple.com/sf-symbols/).

### 2. Convert to Compose ImageVector

```bash
# Single symbol
python3 scripts/svg2compose.py eye.fill

# Multiple symbols at once
python3 scripts/svg2compose.py eye.fill scissors scalemass ruler paintpalette

# By file path
python3 scripts/svg2compose.py symbols/eye.fill.svg

# Save to file
python3 scripts/svg2compose.py eye.fill scissors > MyIcons.kt
```

### 3. Use in Your Project

The converter outputs ready-to-use Kotlin code:

```kotlin
val EyeFill: ImageVector by lazy {
    ImageVector.Builder(
        name = "EyeFill",
        defaultWidth = 24.dp, defaultHeight = 24.dp,
        viewportWidth = 32.0f, viewportHeight = 32.0f,
    ).apply {
        path(fill = SolidColor(Color.Black)) {
            moveTo(15.7959f, 24.8163f)
            // ...
        }
    }.build()
}
```

Add these imports to your Kotlin file:

```kotlin
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.path
import androidx.compose.ui.unit.dp
```

## Converter Features

`svg2compose.py` supports all SVG path commands:

- Move, Line, Horizontal/Vertical line (absolute & relative)
- Cubic & quadratic Bezier curves
- Smooth/reflective curves
- Elliptical arcs
- Close path

No external dependencies — uses only Python 3 standard library.

## For AI Coding Agents

This repo is designed to be agent-friendly. When you need an icon:

1. **Search** — `grep -i "keyword" /path/to/sf-symbols-svg/index.txt`
2. **Preview** — open `symbols/<name>.svg` in browser to verify
3. **Convert** — `python3 /path/to/sf-symbols-svg/scripts/svg2compose.py <name>`
4. **Paste** — drop the output into your project's icon file

## Re-exporting SVGs

When Apple updates SF Symbols, re-export with [sfsym](https://github.com/yapstudios/sfsym) (macOS 13+):

```bash
brew install yapstudios/tap/sfsym
rm -rf symbols && mkdir symbols
sfsym list | awk '{print $1 " -f svg -o symbols/"$1".svg"}' | sfsym batch
sfsym list | awk '{print $1}' > index.txt
```

## License

The SVG files are exported from Apple SF Symbols. Use them in accordance with the [SF Symbols license agreement](https://developer.apple.com/sf-symbols/).

The converter script (`scripts/svg2compose.py`) is MIT licensed.
