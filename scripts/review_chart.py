"""Run python3 scripts/review_chart.py path/to/extension/by_answer.csv.

Source: https://github.com/hiddenlif/ReviewBurden/blob/56c011c5f3f64c72a02aaf6b4167c570a01202cb/extension/by_answer.csv
Only model rows appear here. The source also reports three rule-based controls.
"""
import csv
import sys
from pathlib import Path

MODELS = {
    "smol17": "SmolLM2 1.7B",
    "qwen15": "Qwen2.5 1.5B",
    "qwen3": "Qwen2.5 3B",
    "phi35": "Phi-3.5 Mini",
    "mistral7": "Mistral 7B v0.3",
    "qwen7": "Qwen2.5 7B",
}


def read_counts(path):
    with path.open(encoding="utf-8", newline="") as stream:
        records = {r["reader"]: r for r in csv.DictReader(stream)}
    data = []
    for key, name in MODELS.items():
        row = records[key]
        yes, no = int(row["yes_both"]), int(row["no_both"])
        if (int(row["yes_total"]), int(row["no_total"])) != (144, 368):
            raise ValueError("Check the denominators before changing the chart.")
        if not (0 <= yes <= 144 and 0 <= no <= 368 and yes + no == int(row["joint"])):
            raise ValueError(name)
        data.append((name, yes, no))
    return data


def chart(data, phone):
    w, h, left, first, step, bar = (390, 276, 15, 100, 30, 77) if phone else (860, 306, 28, 106, 34, 241)
    x1, x2 = (134, 259) if phone else (204, 534)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        'font-family="Arial, Helvetica, sans-serif" role="img" aria-labelledby="title desc">',
        '<title id="title">ReviewBurden • Correct decisions in both orders</title>',
        '<desc id="desc">Required out of 144, and no work required out of 368. ' +
        '. '.join(f'{name} scored {a} and {b}' for name, a, b in data) + '.</desc>',
        f'<rect width="{w}" height="{h}" rx="10" fill="#0b1524"/>',
    ]

    def label(x, y, string, size, color="#f1f6fc", weight=400, align="start"):
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{align}" '
                     f'font-size="{size}" font-weight="{weight}">{string}</text>')

    label(left, 31 if phone else 36, "Correct decisions in both orders", 18 if phone else 22, weight=700)
    label(left, 74, "Model", 13 if phone else 16, "#acbdd3")
    for x, title, color in [(x1, "Work required", "#ff985f"), (x2, "No work required", "#69b8ff")]:
        if phone:
            label(x, 57, title, 12, color, 700)
            label(x, 74, "144 cases" if x == x1 else "368 cases", 12, "#acbdd3")
        else:
            label(x, 74, title, 16, color, 700)
            label(x+bar+42, 74, "144 cases" if x == x1 else "368 cases", 15, "#acbdd3", align="end")
    for i, (name, yes, no) in enumerate(data):
        y = first + i * step
        label(left, y+5, name, 13 if phone else 17)
        for x, value, total, color in [(x1, yes, 144, "#ff985f"), (x2, no, 368, "#69b8ff")]:
            for width, fill in [(bar, "#26374e"), (bar * value / total, color)]:
                if width:
                    parts.append(f'<rect x="{x}" y="{y-5}" width="{width:.2f}" height="10" rx="2" fill="{fill}"/>')
            label(x+bar+(32 if phone else 42), y+5, value, 13 if phone else 17, weight=700, align="end")
    return "\n".join(parts + ["</svg>", ""])


if __name__ == "__main__":
    counts = read_counts(Path(sys.argv[1]))
    for mobile in (True, False):
        asset = "review-burden-phone.svg" if mobile else "review-burden.svg"
        target = Path(__file__).resolve().parents[1] / "assets" / asset
        target.write_text(chart(counts, mobile), encoding="utf-8")
