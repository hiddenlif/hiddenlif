"""Draw the profile banner, chart and project cards as SVG, from the result files in each project.

  python scripts/make_assets.py PROJECTS_DIR

PROJECTS_DIR holds clones of the public project repositories. Needs numpy for the tissue map.
No result is typed in here: each value is read from a project's published files.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "assets"
SRC = Path(sys.argv[1]).resolve()
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
THEMES = {
    "light": dict(bg="#f6f7f9", edge="#d9dde3", ink="#191919", sub="#5b6472", track="#dfe3e9", blue="#257de0", orange="#e0601f", gray="#98a1ae"),
    "dark": dict(bg="#0b1524", edge="#2b3a50", ink="#ffffff", sub="#a9b8cc", track="#22314a", blue="#338ced", orange="#e76624", gray="#6b7c94"),
}


def load(p):
    return json.loads((SRC / p).read_text(encoding="utf-8"))


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


class Svg:
    def __init__(self, t, w, h, title, desc, gap=0):
        self.t, self.w, self.h = t, w, h
        self.b = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + gap}" width="{w}" height="{h + gap}" role="img" aria-labelledby="t d" font-family="{FONT}">',
                  f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>',
                  f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{t["bg"]}" stroke="{t["edge"]}"/>']

    def text(self, x, y, s, size=13, color="ink", anchor="start", weight=400):
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{self.t[color]}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>')

    def bar(self, x, y, w, h, color):
        r = min(4, w / 2)
        self.b.append(f'<path d="M{x:.1f} {y:.1f}h{w - r:.1f}a{r:.1f} {r:.1f} 0 0 1 {r:.1f} {r:.1f}v{h - 2 * r:.1f}a{r:.1f} {r:.1f} 0 0 1 -{r:.1f} {r:.1f}h-{w - r:.1f}z" fill="{self.t[color]}"/>')

    def line(self, x1, y1, x2, y2, color="track", width=1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{self.t[color]}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, r, color, hollow=False):
        c = self.t[color]
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" ' + (f'fill="none" stroke="{c}" stroke-width="2"/>' if hollow else f'fill="{c}"/>'))

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{name}.svg").write_text("\n".join(self.b + ["</svg>"]) + "\n", encoding="utf-8", newline="\n")


CW, CH = 410, 250


def card(t, name, lines, foot, desc):
    s = Svg(t, CW, CH, name, desc, gap=8)  # clear space under each card, so rows do not touch
    s.text(22, 34, name, 13, "sub", weight=600)
    for i, l in enumerate(lines):
        s.text(22, 62 + i * 22, l, 17, weight=650)
    s.text(22, CH - 18, foot, 12, "sub")
    return s


def rows(s, data, mx, y=112, step=36, x=22, w=300):
    """Label above each bar, value at its end."""
    for i, (label, v, txt, col) in enumerate(data):
        yy = y + i * step
        s.text(x, yy, label, 12, "sub")
        s.bar(x, yy + 6, max(2, w * v / mx), 12, col)
        s.text(x + max(2, w * v / mx) + 8, yy + 16.5, txt, 13, weight=600)


def gene(t, th):
    d = load("GeneExpressionModels/reports/reference/results.json")
    m, n = d["metrics"]["external"], d["audit"]["target"]["n"]
    a, b = m["deposited_logistic"], m["rank_logistic"]
    e = lambda r, k: r[k]["estimate"]
    assert e(a, "sensitivity") == 0  # the headline: no tumor was called positive
    s = card(t, "Gene Expression Models", ["Similar AUROC, but one model", "called no tumor ER-positive"], f"{n} tumors from a separate public study",
             f"AUROC {e(a, 'auroc'):.2f} and {e(b, 'auroc'):.2f}. Balanced accuracy {e(a, 'balanced_accuracy'):.2f} and {e(b, 'balanced_accuracy'):.2f}.")
    for j, (label, k) in enumerate((("AUROC", "auroc"), ("Balanced accuracy", "balanced_accuracy"))):
        x = 22 + j * 190
        s.text(x, 116, label, 12, "sub")
        for i, (r, col) in enumerate(((a, "orange"), (b, "blue"))):
            v = e(r, k)
            s.bar(x, 125 + i * 21, 130 * v, 14, col)
            s.text(x + 130 * v + 7, 136.5 + i * 21, f"{v:.2f}", 13, weight=600)
    for x, col, label in ((22, "orange", "Original scale"), (142, "blue", "Ranked within each sample")):
        s.dot(x + 5, 194, 5, col)
        s.text(x + 16, 198, label, 12, "sub")
    s.save(f"gene-expression-{th}")


def rna(t, th):
    d = load("RNASeqAnalysis/reports/reference/summary.json")
    p = d["permutation_control"]
    leak, ok, chance = p["selection_outside_folds_mean_accuracy"], p["in_fold_mean_accuracy"], p["chance_accuracy"]
    s = card(t, "RNA-seq Analysis", ["Choosing genes too early gave", f"{100 * leak:.0f}% accuracy on random labels"],
             f"{d['included_samples']} samples, {d['included_donors']} donors, {p['shuffles']} label shuffles, public data",
             f"With shuffled labels, choosing genes on all samples scores {100 * leak:.1f}%. Choosing them inside each fold scores {100 * ok:.1f}%. Chance is {100 * chance:.1f}%.")
    rows(s, [("Genes chosen on all samples first", leak, f"{100 * leak:.1f}%", "orange"), ("Genes chosen inside each fold", ok, f"{100 * ok:.1f}%", "blue"),
             ("Chance", chance, f"{100 * chance:.1f}%", "gray")], 0.65)
    s.save(f"rna-seq-{th}")


def quality(t, th):
    line = next(l for l in (SRC / "QualityRecordBench/REPORT.md").read_text(encoding="utf-8").splitlines() if l.startswith("| HOLD on every case"))
    dec, n, ex, _ = map(int, re.search(r"(\d+)/(\d+) decisions, (\d+)/(\d+) exact", line).groups())
    s = card(t, "Quality Record Bench", ["One fixed answer looked right", "until it had to show evidence"], f"{n} synthetic cases, always answering HOLD",
             f"Always answering HOLD gets {dec} of {n} decisions right and {ex} of {n} cases fully right.")
    for j, (label, k, col) in enumerate((("Right decision", dec, "orange"), ("Right decision with the right evidence", ex, "blue"))):
        y = 118 + j * 52
        s.text(22, y, label, 12, "sub")
        for i in range(n):
            s.dot(30 + i * 23, y + 18, 7 if i < k else 6, col if i < k else "gray", hollow=i >= k)
        s.text(312, y + 23, f"{k} of {n}", 15, weight=650)
    s.save(f"quality-records-{th}")


def labdata(t, th):
    d = load("LabDataReconciliation/reports/reference/summary.json")
    k = d["dispositions"]
    s = card(t, "Lab Data Reconciliation", [f"{d['input_rows']} conflicting rows held", f"{k['selected']} defensible results"], "Synthetic lab export, every row accounted for",
             f"{k['selected']} rows selected, {k['duplicate']} duplicate, {k['superseded']} superseded, {k['quarantined']} quarantined.")
    parts = [("selected", "blue", "used"), ("superseded", "gray", "replaced"), ("duplicate", "gray", "duplicate"), ("quarantined", "orange", "set aside")]
    i = 0
    for key, col, _ in parts:
        for _n in range(k[key]):
            s.b.append(f'<rect x="{22 + (i % 9) * 30:.1f}" y="{108 + (i // 9) * 30:.1f}" width="25" height="25" rx="4" fill="{t[col]}"/>')
            i += 1
    assert i == d["input_rows"]
    x = 22
    for col, label in (("blue", f"{k['selected']} used"), ("gray", f"{k['superseded'] + k['duplicate']} replaced or duplicate"), ("orange", f"{k['quarantined']} set aside")):
        s.dot(x + 5, 190, 5, col)
        s.text(x + 16, 194, label, 12, "sub")
        x += 36 + 6.4 * len(label)
    s.save(f"lab-data-{th}")


def ipsc(t, th):
    r = {x["policy"]: x for x in load("VirtualLabIPSCBioreactor/reports/comparison-v1/summary.json")["summary"]}
    a, f, g = (r[p]["mean_adverse_h"] for p in ("diagnostic", "fixed", "feedback"))
    s = card(t, "Virtual Lab: iPSC bioreactor", ["Evidence-checking rules cut adverse", f"exposure from {f:.0f} hours to {a:.1f}"],
             f"Mean of {r['fixed']['n']} simulated campaigns per policy", f"Mean adverse exposure: fixed schedule {f:.1f} h, glucose feedback {g:.1f} h, diagnostic rules {a:.1f} h.")
    rows(s, [("Fixed schedule", f, f"{f:.1f} h", "gray"), ("Glucose feedback", g, f"{g:.1f} h", "gray"), ("Diagnostic rules", a, f"{a:.1f} h", "blue")], 24)
    s.save(f"ipsc-bioreactor-{th}")


def spatial(t, th):
    r = next(x for x in load("VirtualLabSpatialTumor/reports/secondary-analysis-v1.json")["worst_proximity_reconstructions"] if x["method"] == "ridge")
    a, b = r["true_marker_high_access"], r["reconstructed_marker_high_access"]
    s = card(t, "Virtual Lab: spatial tumor atlas", ["Rebuilding a hidden protein signal", "moved the biological answer"],
             f"Patient {r['patient']}, a failure case kept on purpose. Public data", f"CD8-high cells near tumor: {100 * a:.0f}% measured, {100 * b:.0f}% after reconstruction.")
    s.text(22, 116, "CD8-high cells that sit near tumor", 12, "sub")
    x0, w = 22, 330
    X = lambda v: x0 + w * v
    s.line(X(0), 164, X(1), 164, "track", 4)
    s.line(X(a), 164, X(b), 164, "orange", 4)
    s.dot(X(a), 164, 8, "blue")
    s.dot(X(b), 164, 8, "orange")
    s.text(X(a), 146, f"{100 * a:.0f}%", 15, anchor="middle", weight=650)
    s.text(X(b), 146, f"{100 * b:.0f}%", 15, anchor="middle", weight=650)
    s.text(X(a), 190, "Measured", 12, "sub", "middle")
    s.text(X(b), 190, "Rebuilt", 12, "sub", "middle")
    s.text(X(0), 190, "0%", 12, "sub")
    s.save(f"spatial-tumor-{th}")


def debugging(t, th):
    """The three rows of the results table in README.md."""
    body = (HERE / "README.md").read_text(encoding="utf-8")
    episodes = re.search(r"same ([\d,]+) held-out episodes", body).group(1)
    g = lambda label: [float(v) for v in re.findall(r"([\d.]+)%", re.search(rf"^\| {label}.*$", body, re.M).group(0))]
    data = [("Best fixed set of three tests", g("Best fixed set"), "gray"), ("Learned policies, three seeds", g("Learned policies"), "blue"), ("Adaptive decision tree", g("Adaptive decision tree"), "gray")]
    s = Svg(t, 840, 210, "RL environment study", "Correct diagnoses: " + "; ".join(f"{l} {' to '.join(map(str, v))} percent" for l, v, _ in data))
    s.text(26, 36, "Learned policies beat every fixed test set and came close to the decision tree", 17, weight=650)
    s.text(26, 58, f"Correct diagnoses on the same {episodes} held-out episodes", 13, "sub")
    for i, (label, v, col) in enumerate(data):
        y = 84 + i * 38
        s.text(236, y + 15, label, 13, anchor="end")
        s.bar(250, y, 440 * v[0] / 100, 20, col)
        if len(v) > 1:  # the range across seeds
            s.line(250 + 440 * v[0] / 100, y + 10, 250 + 440 * v[1] / 100, y + 10, "ink", 2)
        s.text(250 + 440 * v[-1] / 100 + 10, y + 15, " to ".join(f"{q:.1f}%" for q in v), 13, weight=600)
    s.save(f"debugging-study-{th}")


def banner():
    t = THEMES["dark"]
    w, h, region = 1280, 420, "reg049_A"
    base = SRC / "VirtualLabSpatialTumor/data/derived"
    d, m = np.load(base / "cells.npz", allow_pickle=False), json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    T = m["type_names"]
    k = (d["region"] == m["region_names"].index(region)) & (d["type"] != T.index("dirt"))
    xy, ty = d["xy"][k], d["type"][k]
    s = Svg(t, w, h, "Kalif Shear", "Cell therapy, scientific Python and AI evaluation. Beside the name is a map of real cells from a colorectal tumor: tumor cells in orange, CD8 T cells in blue, other cells in gray.")
    f = h / 1440
    ox = w - 1920 * f - 24
    groups = {"#2b3a50": ~np.isin(ty, [T.index("tumor cells"), T.index("CD8+ T cells")]), t["orange"]: ty == T.index("tumor cells"), t["blue"]: ty == T.index("CD8+ T cells")}
    for col, sel in groups.items():
        s.b.append(f'<g fill="{col}">' + "".join(f'<circle cx="{ox + x * f:.1f}" cy="{8 + y * f * 0.96:.1f}" r="2.9"/>' for x, y in xy[sel]) + "</g>")
    s.text(64, 168, "Kalif Shear", 62, weight=650)
    s.text(64, 216, "Cell therapy, scientific Python", 24, "sub")
    s.text(64, 248, "and AI evaluation", 24, "sub")
    for x, col, label in ((64, "orange", "Tumor cells"), (186, "blue", "CD8 T cells"), (306, "gray", "Other cells")):
        s.dot(x + 6, 341, 6, col)
        s.text(x + 20, 346, label, 15, "sub")
    s.text(64, 372, "Real cells from one colorectal tumor sample", 15, "sub")
    s.save("banner")


if __name__ == "__main__":
    banner()
    for name, theme in THEMES.items():
        for f in (gene, rna, quality, labdata, ipsc, spatial, debugging):
            f(theme, name)
    print("wrote", len(list(OUT.glob("*.svg"))), "files")
