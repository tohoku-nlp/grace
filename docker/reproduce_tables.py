"""Recompute Tables I-III, the rank correlations and Figs. 1-3 of the GRACE paper.

All scores come from the installed ``grace_metric`` package; this script only
supplies the published inputs (paper_data.py) and compares the results.
Exit status 0 if every comparison agrees with the paper.
"""

import csv
import math
import os
import statistics
import sys
import tempfile
from itertools import combinations

import matplotlib
import numpy as np

import paper_data as paper
from grace_metric import compute_all_metrics, grace, t_star

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

TOLERANCE = 0.0051  # the paper prints two decimals
HARD_CUTOFF = 1e6   # stands for tau -> infinity; the library needs a finite tau
DOMAINS = (("Household", 0.5, 0.0), ("Warehouse", 1.0, 0.43),
           ("Disaster", 2.0, 5.67), ("Medical", 2.0, HARD_CUTOFF))


class Checks:
    """Counts comparisons and prints those that disagree."""

    def __init__(self):
        self.failed = 0

    def report(self, name, results):
        bad = [text for ok, text in results if not ok]
        self.failed += len(bad)
        print(f"[check] {name}: {len(results) - len(bad)}/{len(results)} agree")
        for text in bad:
            print(f"        MISMATCH {text}")


def close(label, ours, printed):
    return (abs(ours - printed) <= TOLERANCE,
            f"{label}: ours {ours:.4f}, paper {printed:.2f}")


def same(label, ours, printed):
    return ours == printed, f"{label}: ours {ours}, paper {printed}"


def published_inputs():
    """Return {block: {method: (A, r, SPL or None)}} from the source papers."""
    task_median = statistics.median(row[2] for row in paper.GRAVMAD)
    latency_median = statistics.median(row[2] for row in paper.MODE)
    print(f"Median task time {task_median:.3f} s (paper 73.25), "
          f"median latency {latency_median:.2f} ms (paper 14.4)")
    return {
        "Habitat": {m: (sr / 100, sr / spl - 1, spl / 100)
                    for m, sr, spl in paper.SEMNAV},
        "RLBench": {m: (sr / 100, t / task_median, None)
                    for m, sr, t in paper.GRAVMAD},
        "CALVIN": {m: (length / 5, t / latency_median, None)
                   for m, length, t in paper.MODE},
    }


def score(inputs):
    """Score every method; SPL is the published value, as in the paper."""
    scores = {}
    for block, methods in inputs.items():
        scores[block] = {}
        for method, (acc, r, spl) in methods.items():
            m = compute_all_metrics(acc, r)
            scores[block][method] = dict(zip(paper.COLUMNS, (
                acc, r, m["SR"], m["SR/Time"], m["WSum_0.3"], m["WSum_0.5"],
                m["WSum_0.7"], spl, m["GRACE_permissive"], m["GRACE_moderate"],
                m["GRACE_strict"])))
    return scores


def ranking(values):
    return tuple(sorted(values, key=values.get, reverse=True))


def kendall(x, y):
    """Kendall's tau-a (tau-b is identical without ties)."""
    pairs = list(combinations(range(len(x)), 2))
    signs = [np.sign((x[i] - x[j]) * (y[i] - y[j])) for i, j in pairs]
    return float(sum(signs)) / len(pairs)


def check_table1(checks):
    values, ranks = [], []
    table = {m: [grace(*ar, beta=b, tau=t) for _, b, t in DOMAINS]
             for m, (ar, _) in paper.TABLE1.items()}
    print("\nTable I        HH     WH     DS     MD")
    for model, row in table.items():
        print(f"  {model:9s}" + "".join(f"{v:7.3f}" for v in row))
        values += [close(f"{model} {d[0]}", v, p) for d, v, p
                   in zip(DOMAINS, row, paper.TABLE1[model][1])]
    for k, domain in enumerate(DOMAINS):
        ranks.append(same(domain[0], ranking({m: r[k] for m, r in table.items()}),
                          paper.TABLE1_RANKS[k]))
    checks.report("Table I scores", values)
    checks.report("Table I rankings", ranks)


def check_table2(checks, scores):
    values, ranks = [], []
    print("\nTable II  " + " " * 4 + "".join(f"{c:>9s}" for c in paper.COLUMNS))
    for block, methods in scores.items():
        print(f"  {block}")
        for method, row in methods.items():
            print(f"    {method:10s}" + "".join(
                f"{'-':>9s}" if v is None else f"{v:9.3f}" for v in row.values()))
            for column, printed in zip(paper.COLUMNS, paper.TABLE2[block][method]):
                if printed is not None:
                    values.append(close(f"{block} {method} {column}",
                                        row[column], printed))
        for column, top in paper.TABLE2_RANKS[block].items():
            order = ranking({m: row[column] for m, row in methods.items()})
            ranks += [same(f"{block} {column} rank {i + 1}", order[i], top[i])
                      for i in range(3)]
    checks.report("Table II numbers", values)
    checks.report("Table II 1st/2nd/3rd marks", ranks)


def check_table3(checks, inputs):
    winners = {}
    for block, methods in inputs.items():
        winners[block] = [[ranking({m: grace(v[0], v[1], beta=b, tau=t)
                                    for m, v in methods.items()})[0]
                           for t in paper.TAUS] for b in paper.BETAS]
    print("\nTable III (RLBench rank 1), columns tau = " +
          ", ".join(str(t) for t in paper.TAUS))
    for b, row in zip(paper.BETAS, winners["RLBench"]):
        print(f"  beta={b}: " + " ".join(f"{w:10s}" for w in row))
    expected = {"RLBench": paper.TABLE3,
                "Habitat": [["SemNav"] * 4] * 4, "CALVIN": [["MoDE"] * 4] * 4}
    for block, table in expected.items():
        checks.report(f"rank-1 sweep {block}", [
            same(f"beta={b} tau={t}", winners[block][i][j], table[i][j])
            for i, b in enumerate(paper.BETAS) for j, t in enumerate(paper.TAUS)])


def check_text(checks, scores):
    results = []
    print("\nKendall rank correlations")
    for block, a, b, printed in paper.KENDALL:
        rows = scores[block].values()
        value = kendall([r[a] for r in rows], [r[b] for r in rows])
        print(f"  {block:8s} {a:3s} vs {b}: {value:+.3f} (paper {printed:+.2f})")
        results.append(close(f"{block} {a} vs {b}", value, printed))
    checks.report("Kendall tau", results)

    tau_half = math.log(2) / 0.2
    base = t_star(1.2)
    checks.report("calibration examples (Sec. III-C)", [
        close("tau for half credit at 20% overtime", tau_half, 3.47),
        close("multiplier at that tau", t_star(1.2, tau_half) / base, 0.50),
        close("strict multiplier at 20% overtime", t_star(1.2, 5.67) / base, 0.32)])


def heatmap(ax, r_max, a_max, beta, tau):
    r_axis, a_axis = np.linspace(0, r_max, 161), np.linspace(0, a_max, 121)
    grid = [[grace(float(a), float(r), beta=beta, tau=tau) for r in r_axis]
            for a in a_axis]
    image = ax.pcolormesh(r_axis, a_axis, grid, cmap="inferno", vmin=0, vmax=1)
    ax.contour(r_axis, a_axis, grid, levels=np.arange(0.1, 1.0, 0.1),
               colors="white", linewidths=0.6)
    ax.axvline(1.0, color="white", linestyle="--")
    ax.set_xlabel("r")
    ax.set_ylabel("A")
    return image


def draw_figures(scores, folder):
    fig, ax = plt.subplots(figsize=(5, 3))
    r_axis = np.linspace(0, 3, 301)
    for tau in (0.0, 0.43, 2.0, 5.67):
        ax.plot(r_axis, [t_star(float(r), tau) for r in r_axis], label=f"tau={tau}")
    ax.axvline(1.0, color="gray", linestyle="--")
    ax.set_xlabel("r")
    ax.set_ylabel("T*(r)")
    ax.legend()
    fig.savefig(os.path.join(folder, "fig1.png"), dpi=130, bbox_inches="tight")

    fig, axes = plt.subplots(1, 4, figsize=(14, 3.2))
    for ax, (name, beta, tau) in zip(axes, DOMAINS):
        heatmap(ax, 2.0, 1.0, beta, tau)
        ax.set_title(name)
    fig.savefig(os.path.join(folder, "fig2.png"), dpi=130, bbox_inches="tight")

    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    limits = {"Habitat": (1.4, 0.72), "RLBench": (6.6, 0.72), "CALVIN": (5.0, 0.9)}
    for ax, (block, (r_max, a_max)) in zip(axes, limits.items()):
        image = heatmap(ax, r_max, a_max, 1.0, 0.43)
        for method, row in scores[block].items():
            if row["r"] <= r_max:  # the paper also omits SuSIE (r = 13.8)
                ax.scatter(row["r"], row["A"], color="white", edgecolor="black", zorder=3)
                ax.annotate(method, (row["r"], row["A"]), color="white", fontsize=7,
                            xytext=(4, 4), textcoords="offset points")
        ax.set_title(block)
    fig.colorbar(image, ax=axes, label="GRACE score")
    fig.savefig(os.path.join(folder, "fig3.png"), dpi=130, bbox_inches="tight")


def write_csv(scores, folder):
    with open(os.path.join(folder, "table2.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(("block", "method") + paper.COLUMNS)
        for block, methods in scores.items():
            for method, row in methods.items():
                writer.writerow([block, method, *row.values()])


def main():
    checks = Checks()
    inputs = published_inputs()
    scores = score(inputs)
    check_table1(checks)
    check_table2(checks, scores)
    check_table3(checks, inputs)
    check_text(checks, scores)
    folder = os.environ.get("OUTPUT_DIR") or tempfile.mkdtemp(prefix="grace_")
    draw_figures(scores, folder)
    write_csv(scores, folder)
    print(f"\nFigures 1-3 and table2.csv written to {folder}")
    print(f"[demo] mismatches with the paper: {checks.failed}")
    return 1 if checks.failed else 0


if __name__ == "__main__":
    sys.exit(main())
