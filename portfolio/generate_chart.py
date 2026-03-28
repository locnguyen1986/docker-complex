"""Generate a bar chart of global AI market size from 2020 to 2026."""

import os

import matplotlib.pyplot as plt
import numpy as np

YEARS = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
MARKET_SIZE_BILLIONS = [62.4, 86.5, 119.8, 164.0, 214.6, 298.2, 407.0]

FIGURE_WIDTH = 10
FIGURE_HEIGHT = 6
OUTPUT_DPI = 150
OUTPUT_FILENAME = "ai_market_growth.png"
GRID_ALPHA = 0.3
BAR_LABEL_FONTSIZE = 10
BAR_LABEL_OFFSET = 3


def generate_chart():
    """Create and save the AI market size bar chart."""
    fig, ax = plt.subplots(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))

    colormap = plt.cm.Blues
    num_bars = len(YEARS)
    colors = [colormap(0.4 + 0.5 * i / (num_bars - 1)) for i in range(num_bars)]

    x_positions = np.arange(num_bars)
    bars = ax.bar(x_positions, MARKET_SIZE_BILLIONS, color=colors, edgecolor="white")

    for bar, value in zip(bars, MARKET_SIZE_BILLIONS):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + BAR_LABEL_OFFSET,
            f"${value}B",
            ha="center",
            va="bottom",
            fontsize=BAR_LABEL_FONTSIZE,
            fontweight="bold",
        )

    ax.set_title("Global AI Market Size 2020-2026", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Market Size (Billions USD)", fontsize=12)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(YEARS)

    ax.yaxis.grid(True, alpha=GRID_ALPHA)
    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()

    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    fig.savefig(output_path, dpi=OUTPUT_DPI)
    plt.close(fig)


if __name__ == "__main__":
    generate_chart()
