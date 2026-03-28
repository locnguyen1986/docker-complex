# AI Market Portfolio

This directory contains a portfolio report on the global AI market (2020-2026), including generated visualizations.

## Prerequisites

- Python 3
- matplotlib
- pillow

## Regenerating Charts

Install dependencies:

```bash
pip3 install matplotlib pillow
```

Generate the market size bar chart:

```bash
python3 portfolio/generate_chart.py
```

Generate the industries visualization:

```bash
python3 portfolio/generate_image.py
```

## Files

- **report.md** — The full portfolio report, which references the generated images
- **generate_chart.py** — Generates `ai_market_growth.png` (bar chart of market size)
- **generate_image.py** — Generates `ai_industries_2026.png` (industry sectors visualization)
