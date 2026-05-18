# SF Symbols SVG

7695 Apple SF Symbols (v7.2) exported as SVG, plus a converter to generate Compose `ImageVector` Kotlin code.

## Quick Start

### Find a symbol

```bash
# Search by keyword
grep -i "eye" index.txt
grep -i "arrow.*right" index.txt
```

### Convert to Compose ImageVector

```bash
# By symbol name
python3 scripts/svg2compose.py eye.fill

# Multiple at once
python3 scripts/svg2compose.py eye.fill scissors scalemass ruler paintpalette

# By file path
python3 scripts/svg2compose.py symbols/eye.fill.svg

# Pipe to file
python3 scripts/svg2compose.py eye.fill scissors > MyIcons.kt
```

Output is ready-to-paste Kotlin code:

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

### Required imports in your Kotlin file

```kotlin
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.path
import androidx.compose.ui.unit.dp
```

## For AI Agents

When you need an icon that's not in the design system (`ic_nbui_*`):

1. **Search**: `grep -i "keyword" /path/to/sf-symbols-svg/index.txt`
2. **Preview**: open `symbols/<name>.svg` in browser to verify it's the right icon
3. **Convert**: `python3 /path/to/sf-symbols-svg/scripts/svg2compose.py <name>`
4. **Paste** the output into your project's icon object

## Re-exporting (when macOS updates SF Symbols)

Requires [sfsym](https://github.com/yapstudios/sfsym) and macOS 13+:

```bash
brew install yapstudios/tap/sfsym
rm -rf symbols && mkdir symbols
sfsym list | awk '{print $1 " -f svg -o symbols/"$1".svg"}' | sfsym batch
sfsym list | awk '{print $1}' > index.txt
```

## License

SF Symbols are Apple's intellectual property. Use in accordance with the [SF Symbols license agreement](https://developer.apple.com/sf-symbols/).
