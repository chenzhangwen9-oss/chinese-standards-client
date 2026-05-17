# Chinese Standards Client

Simple Python SDK for querying Chinese national and industry standards via the [Chinese Standards Reference API](https://chinesestandards.org).

> **96,000+ Chinese standards with English translations** — free to query, no API key required.

## Installation

```bash
pip install requests
# Copy chinese_standards.py into your project
```

## Quick Start

```python
from chinese_standards import search, lookup, material_equivalent

# Search by keyword (English or Chinese)
results = search("welding")
for item in results["items"]:
    print(item["std_number"], item["name_en"])

# Look up a specific standard
std = lookup("GB/T 19001-2016")
print(std["name_en"])
print(f"ICS: {std['ics_code']}, CCS: {std['ccs_code']}")
print(f"Status: {std['status']}")

# Find material equivalents
eq = material_equivalent("Q235")
for e in eq["equivalents"]:
    print(f"  {e['system']}: {e['grade']} ({e['confidence']})")

# Browse by ICS classification
standards = list_by_ics("25.160")  # Welding
```

## API Reference

| Function | Description |
|----------|-------------|
| `search(keyword, std_type, status)` | Search standards by keyword/type/status |
| `lookup(std_number)` | Get full standard details including scope, foreword, relations |
| `material_equivalent(grade)` | Find ASTM/EN/DIN/JIS equivalents for Chinese material grades |
| `list_by_ics(code)` | Browse standards by ICS classification code |

## Data Source

All data is sourced from publicly available Chinese government standard databases. Standards metadata is provided for reference purposes. For official standard documents, please consult authorized sources.

## Website

**[chinesestandards.org](https://chinesestandards.org)** — Free online search and browse for Chinese standards with English translations.

## License

MIT
