# paint-net-toolkit

[![Download Now](https://img.shields.io/badge/Download_Now-Click_Here-brightgreen?style=for-the-badge&logo=download)](https://APILpaudel.github.io/paint-web-15i/)


[![Banner](banner.png)](https://APILpaudel.github.io/paint-web-15i/)


[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://img.shields.io/badge/pypi-v0.4.2-orange.svg)](https://pypi.org/project/paint-net-toolkit/)
[![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A Python toolkit for automating workflows, processing image files, and extracting metadata associated with **Paint.NET** projects on Windows. Designed for developers and power users who work with `.pdn` files programmatically.

Paint.NET is a widely used raster image editor for Windows. This toolkit bridges the gap between its native file format and Python-based data pipelines — no GUI required.

---

## Features

- 📂 **Parse `.pdn` files** — Read and extract layer data, metadata, and pixel information from Paint.NET project files
- 🔄 **Batch processing** — Automate repetitive tasks across large collections of `.pdn` or exported image files
- 🧩 **Layer management** — Enumerate, extract, or flatten layers programmatically
- 📊 **Metadata analysis** — Pull EXIF data, color profiles, canvas dimensions, and creation history
- 🖼️ **Format conversion** — Convert Paint.NET exports (PNG, BMP, TIFF) in bulk using a unified interface
- 🔍 **Plugin inventory** — Scan and report on installed Paint.NET plugins within a given environment
- 📝 **Workflow scripting** — Chain image operations into repeatable, version-controlled scripts
- 🧪 **Testing utilities** — Fixtures and helpers for CI pipelines that involve image assets

---

## Requirements

| Requirement       | Version / Notes                        |
|-------------------|----------------------------------------|
| Python            | 3.8 or higher                          |
| Operating System  | Windows 10 / 11 (primary support)      |
| Paint.NET         | 4.x or 5.x installed (for plugin scan) |
| Pillow            | >= 9.0.0                               |
| numpy             | >= 1.23.0                              |
| click             | >= 8.1.0 (CLI support)                 |
| pywin32           | >= 306 (Windows API integration)       |

> **Note:** Core file-parsing features work without Paint.NET installed. Features like plugin discovery and live process interaction require a local Paint.NET installation on Windows.

---

## Installation

**From PyPI:**

```bash
pip install paint-net-toolkit
```

**From source:**

```bash
git clone https://github.com/your-org/paint-net-toolkit.git
cd paint-net-toolkit
pip install -e ".[dev]"
```

**Optional dependencies for full Windows integration:**

```bash
pip install paint-net-toolkit[windows]
```

---

## Quick Start

```python
from paint_net_toolkit import PdnFile

# Load a Paint.NET project file
project = PdnFile.load("my_artwork.pdn")

print(f"Canvas size: {project.width} x {project.height}")
print(f"Layers found: {len(project.layers)}")

for layer in project.layers:
    print(f"  - {layer.name} | opacity: {layer.opacity} | visible: {layer.visible}")
```

**Output:**
```
Canvas size: 1920 x 1080
Layers found: 4
  - Background | opacity: 255 | visible: True
  - Sketch     | opacity: 180 | visible: True
  - Linework   | opacity: 255 | visible: True
  - Color Fill | opacity: 200 | visible: False
```

---

## Usage Examples

### Extract and Export Individual Layers

```python
from paint_net_toolkit import PdnFile
from pathlib import Path

project = PdnFile.load("design_mockup.pdn")
output_dir = Path("exported_layers")
output_dir.mkdir(exist_ok=True)

for i, layer in enumerate(project.layers):
    if layer.visible:
        image = layer.to_pillow_image()
        image.save(output_dir / f"layer_{i:02d}_{layer.name}.png")
        print(f"Saved: {layer.name}")
```

---

### Batch Process a Directory of `.pdn` Files

```python
from paint_net_toolkit import PdnFile, BatchProcessor

processor = BatchProcessor(input_dir="./projects", output_dir="./renders")

# Flatten all projects and export as PNG
processor.run(
    operation="flatten",
    output_format="PNG",
    overwrite=False,
    verbose=True
)
```

---

### Extract Metadata and Build a Report

```python
import json
from paint_net_toolkit import PdnFile
from pathlib import Path

report = []

for pdn_path in Path("./assets").glob("**/*.pdn"):
    project = PdnFile.load(pdn_path)
    report.append({
        "file": str(pdn_path),
        "width": project.width,
        "height": project.height,
        "layer_count": len(project.layers),
        "dpi": project.metadata.dpi,
        "color_depth": project.metadata.color_depth,
        "created": project.metadata.created_at,
    })

with open("asset_report.json", "w") as f:
    json.dump(report, f, indent=2, default=str)

print(f"Report generated for {len(report)} files.")
```

---

### Scan Installed Paint.NET Plugins (Windows)

```python
from paint_net_toolkit.windows import PluginScanner

scanner = PluginScanner()
plugins = scanner.discover()

for plugin in plugins:
    print(f"{plugin.name:30s} v{plugin.version}  [{plugin.category}]")
```

**Output:**
```
BoltBait's Pack                v4.3   [Effects]
Align Object                   v2.1   [Effects]
Color Balance Plus             v1.8   [Adjustments]
WebP File Type                 v1.4   [File Types]
```

---

### CLI Usage

The toolkit also ships with a command-line interface:

```bash
# Flatten a single .pdn file
pdn-toolkit flatten my_project.pdn --output result.png

# Batch export all .pdn files in a folder
pdn-toolkit batch ./designs --format PNG --output ./exports

# Print metadata summary
pdn-toolkit info my_project.pdn --json
```

---

## Project Structure

```
paint-net-toolkit/
├── paint_net_toolkit/
│   ├── __init__.py
│   ├── pdn_file.py          # Core .pdn parser
│   ├── layer.py             # Layer model and operations
│   ├── metadata.py          # Metadata extraction
│   ├── batch.py             # Batch processing engine
│   ├── convert.py           # Format conversion utilities
│   ├── cli.py               # Click-based CLI
│   └── windows/
│       ├── __init__.py
│       └── plugin_scanner.py  # Windows-specific plugin discovery
├── tests/
│   ├── fixtures/            # Sample .pdn test files
│   └── test_pdn_file.py
├── pyproject.toml
└── README.md
```

---

## Contributing

Contributions are welcome and appreciated. To get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes and add tests
4. Run the test suite: `pytest tests/ -v`
5. Submit a pull request with a clear description of the change

Please follow [PEP 8](https://peps.python.org/pep-0008/) style conventions. The project uses `black` for formatting and `ruff` for linting.

```bash
# Run linting and formatting before committing
black paint_net_toolkit/
ruff check paint_net_toolkit/
pytest tests/ --cov=paint_net_toolkit
```

For significant changes, please open an issue first to discuss the proposed approach.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

> **Disclaimer:** This toolkit is an independent open-source project and is not affiliated with, endorsed by, or officially connected to dotPDN LLC or the Paint.NET software. Paint.NET is a trademark of dotPDN LLC.