"""Exploratory Data Analysis and statistical diagnostics for the 2015-2024 cybersecurity dataset.

Uses only the Python standard library so anyone can reproduce the metrics without external installs.
"""

from collections import Counter, defaultdict
import csv
import math
from pathlib import Path
import statistics

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Global_Cybersecurity_Threats_2015-2024.csv"

LOSS_COL = "Financial Loss (in Million $)"
USERS_COL = "Number of Affected Users"
RES_COL = "Incident Resolution Time (in Hours)"

CATEGORICAL_COLS = [
    "Country",
    "Year",
    "Attack Type",
    "Target Industry",
    "Attack Source",
    "Security Vulnerability Type",
    "Defense Mechanism Used",
]


def load_rows(path: Path) -> list[dict[str, str]]:
    """Load all incident rows from the CSV dataset."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def summarize_numeric(values: list[float]) -> dict[str, float]:
    """Compute sample size, sum, mean, std dev, min, quartiles, and max."""
    ordered = sorted(values)
    q1, median, q3 = statistics.quantiles(ordered, n=4)
    return {
        "count": len(ordered),
        "sum": sum(ordered),
        "mean": statistics.mean(ordered),
        "std": statistics.stdev(ordered),
        "min": ordered[0],
        "q1": q1,
        "median": median,
        "q3": q3,
        "max": ordered[-1],
    }


def pearson_correlation(xs: list[float], ys: list[float]) -> float:
    """Compute Pearson correlation coefficient r between two equal-length series."""
    mean_x = statistics.mean(xs)
    mean_y = statistics.mean(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    denom_x = sum((x - mean_x) ** 2 for x in xs)
    denom_y = sum((y - mean_y) ** 2 for y in ys)
    return numerator / math.sqrt(denom_x * denom_y)


def chi_square_uniformity(rows: list[dict[str, str]], column: str) -> dict[str, float]:
    """Compute chi-square statistic against a uniform category distribution."""
    counts = Counter(row[column] for row in rows)
    k = len(counts)
    expected = len(rows) / k
    chi2 = sum((obs - expected) ** 2 / expected for obs in counts.values())
    return {
        "categories": k,
        "df": k - 1,
        "expected": expected,
        "min_count": min(counts.values()),
        "max_count": max(counts.values()),
        "chi2": chi2,
    }


def one_way_anova_f(rows: list[dict[str, str]], group_col: str, values: list[float]) -> tuple[float, int, int]:
    """Compute one-way ANOVA F-statistic across groups for a numeric measure."""
    groups: dict[str, list[float]] = defaultdict(list)
    for row, val in zip(rows, values):
        groups[row[group_col]].append(val)

    grand_mean = statistics.mean(values)
    ss_between = sum(len(grp) * (statistics.mean(grp) - grand_mean) ** 2 for grp in groups.values())
    ss_within = sum(sum((v - statistics.mean(grp)) ** 2 for v in grp) for grp in groups.values())
    df_between = len(groups) - 1
    df_within = len(values) - len(groups)
    f_stat = (ss_between / df_between) / (ss_within / df_within)
    return f_stat, df_between, df_within


def print_group_breakdown(rows: list[dict[str, str]], group_col: str, losses: list[float], res_hours: list[float]) -> None:
    """Print incident count, share, total loss, average resolution time, and Risk Score by group."""
    grouped: dict[str, list[int]] = defaultdict(list)
    for idx, row in enumerate(rows):
        grouped[row[group_col]].append(idx)

    total_rows = len(rows)
    print(f"\n--- Breakdown by {group_col} ---")
    print(f"{'Category':<24} {'Count':>6} {'Share':>8} {'Total Loss ($M)':>16} {'Avg Res (h)':>12} {'Risk Score':>14}")
    for key in sorted(grouped):
        idxs = grouped[key]
        cnt = len(idxs)
        tot_loss = sum(losses[i] for i in idxs)
        avg_res = statistics.mean(res_hours[i] for i in idxs)
        risk_score = tot_loss * cnt
        print(f"{key:<24} {cnt:>6} {cnt / total_rows:>7.2%} {tot_loss:>16,.2f} {avg_res:>12.3f} {risk_score:>14,.2f}")


def main() -> None:
    """Run data quality checks, descriptive statistics, correlation, uniformity, and ANOVA."""
    rows = load_rows(DATA_PATH)
    null_cells = sum(val == "" for row in rows for val in row.values())
    duplicate_rows = len(rows) - len({tuple(row.items()) for row in rows})

    losses = [float(r[LOSS_COL]) for r in rows]
    users = [float(r[USERS_COL]) for r in rows]
    res_hours = [float(r[RES_COL]) for r in rows]

    print("=== DATASET OVERVIEW & QUALITY ===")
    print(f"Records: {len(rows):,} | Columns: {len(rows[0])} | Null cells: {null_cells} | Exact duplicates: {duplicate_rows}")

    print("\n=== NUMERIC DESCRIPTIVE STATISTICS ===")
    for label, series in [("Financial Loss ($M)", losses), ("Affected Users", users), ("Resolution Time (hrs)", res_hours)]:
        s = summarize_numeric(series)
        print(
            f"{label:<22} | sum={s['sum']:,.2f} | mean={s['mean']:,.4f} | std={s['std']:,.4f} | "
            f"min={s['min']:,.2f} | Q1={s['q1']:,.2f} | median={s['median']:,.2f} | Q3={s['q3']:,.2f} | max={s['max']:,.2f}"
        )

    print("\n=== PAIRWISE PEARSON CORRELATIONS ===")
    print(f"Affected Users vs Financial Loss : r = {pearson_correlation(users, losses):.6f}")
    print(f"Resolution Time vs Financial Loss: r = {pearson_correlation(res_hours, losses):.6f}")
    print(f"Affected Users vs Resolution Time: r = {pearson_correlation(users, res_hours):.6f}")

    print("\n=== CATEGORICAL UNIFORMITY (CHI-SQUARE) ===")
    for col in CATEGORICAL_COLS:
        u = chi_square_uniformity(rows, col)
        print(
            f"{col:<28} | k={u['categories']:>2} (df={u['df']:>2}) | "
            f"range=[{u['min_count']}, {u['max_count']}] (exp={u['expected']:.1f}) | chi2={u['chi2']:.3f}"
        )

    print("\n=== ONE-WAY ANOVA F-STATISTICS ===")
    for col in ["Attack Type", "Target Industry", "Country", "Defense Mechanism Used", "Security Vulnerability Type"]:
        f_loss, df_b, df_w = one_way_anova_f(rows, col, losses)
        f_res, _, _ = one_way_anova_f(rows, col, res_hours)
        print(f"{col:<28} | df=({df_b}, {df_w}) | Loss F={f_loss:.3f} | Resolution Time F={f_res:.3f}")

    for col in ["Attack Type", "Target Industry", "Country", "Year"]:
        print_group_breakdown(rows, col, losses, res_hours)


if __name__ == "__main__":
    main()
