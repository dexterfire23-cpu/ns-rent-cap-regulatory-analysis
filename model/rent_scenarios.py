"""
Rent path scenarios for a sitting tenant in a Halifax 2-bedroom unit, 2025-2032,
under four policy options for after the Interim Residential Rental Increase Cap Act expires (Dec 31, 2027).

    python model/rent_scenarios.py

Outputs: outputs/scenario_paths.csv, outputs/scenario_summary.csv, outputs/sensitivity.csv, figures/*.png
"""
import itertools
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P = json.loads((ROOT / "model" / "params.json").read_text())
OUT, FIG = ROOT / "outputs", ROOT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

OPTIONS = {
    "A": "A. Let the cap expire",
    "B": "B. Extend the 5% cap",
    "C": "C. CPI-linked guideline (2–5%) (same path as D here)",
    "D": "D. Option C + fixed-term reform",
}
COLORS = {"A": "#f47230", "B": "#f2a600", "C": "#257de0", "D": "#00b894", "Market": "#666666"}
INK, INK_2, GRID = "#191919", "#666666", "#e5e5e5"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK_2,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "xtick.color": INK_2, "ytick.color": INK_2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True, "figure.dpi": 150,
})


def guideline(cpi_prev):
    return min(max(cpi_prev, P["guideline_floor_pct"]), P["guideline_ceiling_pct"])


def simulate(option, tenant_type, cpi, g_market, convergence):
    """Return {year: monthly rent} for one option and tenant type.

    tenant_type: 'periodic' (stays and renews) or 'fixed_term' (landlord declines to renew a fixed-term
    lease each year, so the tenant pays market rent at each new tenancy - an upper bound on exposure).
    """
    years = range(P["start_year"], P["end_year"] + 1)
    market = {y: P["market_rent_2025"]["value"] * (1 + g_market / 100) ** (y - P["start_year"]) for y in years}
    rent = {P["start_year"]: float(P["sitting_rent_2025"]["value"])}
    for y in years:
        if y == P["start_year"]:
            continue
        prev = rent[y - 1]
        fixed_term_exposed = tenant_type == "fixed_term" and (option != "D" or y < P["policy_start_year"])
        if fixed_term_exposed:
            rent[y] = max(prev, market[y])            # new tenancy at market rent; cap does not apply
        elif y < P["policy_start_year"]:
            rent[y] = min(prev * (1 + P["statutory_cap_2026_2027_pct"] / 100), max(prev, market[y]))
        elif option == "A":
            gap = max(market[y] - prev, 0)
            rent[y] = prev + gap * (convergence if y == P["policy_start_year"] else 1.0)
        elif option == "B":
            rent[y] = min(prev * 1.05, max(prev, market[y]))
        else:  # C and D: CPI-linked guideline with floor and ceiling, never above market
            rent[y] = min(prev * (1 + guideline(cpi) / 100), max(prev, market[y]))
    return rent, market


def run(cpi, g_market, convergence):
    rows = []
    for opt, ttype in itertools.product(OPTIONS, ["periodic", "fixed_term"]):
        rent, market = simulate(opt, ttype, cpi, g_market, convergence)
        for y, r in rent.items():
            rows.append(dict(option=opt, tenant_type=ttype, year=y, rent=r, market_rent=market[y]))
    return pd.DataFrame(rows)


def summarise(df, cpi):
    pol = df[df.year >= P["policy_start_year"]]
    s = pol.groupby(["option", "tenant_type"]).agg(rent_2032=("rent", "last"), paid_2028_2032=("rent", lambda r: (r * 12).sum())).reset_index()
    base = s[s.option == "A"].set_index("tenant_type").paid_2028_2032
    s["saving_vs_expiry"] = s.apply(lambda r: base[r.tenant_type] - r.paid_2028_2032, axis=1)
    # Landlord view: real (CPI-adjusted) change in rent from 2027 to 2032 for a sitting periodic tenant
    deflator = (1 + cpi / 100) ** (P["end_year"] - 2027)
    r2027 = df[(df.year == 2027)].set_index(["option", "tenant_type"]).rent
    s["real_rent_change_2027_2032_pct"] = s.apply(
        lambda r: (r.rent_2032 / deflator / r2027[(r.option, r.tenant_type)] - 1) * 100, axis=1)
    return s.round(1)


def charts(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    for ax, ttype, title in [(axes[0], "periodic", "Tenant who stays and renews"),
                             (axes[1], "fixed_term", "Tenant on a fixed-term lease that isn't renewed")]:
        d = df[df.tenant_type == ttype]
        m = d[d.option == "A"]
        ax.plot(m.year, m.market_rent, color=COLORS["Market"], linestyle="--", linewidth=1.5, label="Market (turnover) rent")
        if ttype == "periodic":
            for opt in OPTIONS:
                s = d[d.option == opt]
                ax.plot(s.year, s.rent, color=COLORS[opt], linewidth=2.2, marker="o", markersize=3.5, label=OPTIONS[opt])
        else:
            s = d[d.option == "A"]
            ax.plot(s.year, s.rent, color=COLORS["A"], linewidth=2.2, marker="o", markersize=3.5,
                    label="A, B or C: no fixed-term reform (resets to market)")
            s = d[d.option == "D"]
            ax.plot(s.year, s.rent, color=COLORS["D"], linewidth=2.2, marker="o", markersize=3.5, label=OPTIONS["D"])
            ax.legend(loc="upper left", frameon=False, fontsize=8.5)
        ax.axvspan(2027.5, 2032.5, color="#f7f7f5", zorder=0)
        ax.text(2027.6, ax.get_ylim()[0] if False else 1820, "Policy period", fontsize=8, color=INK_2)
        ax.set_title(title)
        ax.set_xticks(range(2025, 2033))
    axes[0].set_ylabel("Monthly rent, 2-bedroom, Halifax ($)")
    axes[0].legend(loc="upper left", frameon=False, fontsize=8.5)
    fig.suptitle("Illustrative rent paths under each option (base assumptions)", x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    fig.text(0.01, 0.01, "Model: model/rent_scenarios.py · Base: CPI 2.5%, market rent growth 3%, full convergence on expiry. "
             "Starting rents from CMHC (Halifax). Illustrative, not a forecast.", fontsize=7.5, color=INK_2)
    fig.savefig(FIG / "02_rent_paths.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def jurisdiction_chart():
    j = pd.read_csv(ROOT / "data" / "jurisdictions_2026.csv").sort_values("increase_2026_pct")
    fig, ax = plt.subplots(figsize=(8, 4))
    colors = [COLORS["C"] if x == "Nova Scotia" else "#b8b8b8" for x in j.jurisdiction]
    ax.barh(j.jurisdiction, j.increase_2026_pct, color=colors, height=0.6)
    for y, v, b in zip(j.jurisdiction, j.increase_2026_pct, j.binding):
        ax.annotate(f"{v:.1f}%" + ("" if b == "Yes" else " (non-binding)"), (v, y), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=9, color=INK)
    ax.set_xlim(0, 6.5)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Maximum / guideline rent increase for 2026 (%)")
    ax.set_title("Nova Scotia's 2026 cap is the highest of the regulating provinces")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.text(0.01, 0.01, "Source: provincial government and tribunal websites; see data/jurisdictions_2026.csv.", fontsize=7.5, color=INK_2)
    fig.savefig(FIG / "01_jurisdictions_2026.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    base = run(P["cpi_pct"]["base"], P["market_rent_growth_pct"]["base"], P["expiry_convergence_share"]["base"])
    base.round(0).to_csv(OUT / "scenario_paths.csv", index=False)
    summary = summarise(base, P["cpi_pct"]["base"])
    summary.to_csv(OUT / "scenario_summary.csv", index=False)

    sens = []
    for cpi_k, gm_k, cv_k in itertools.product(["low", "base", "high"], ["low", "base", "high"], ["base", "low"]):
        cpi, gm, cv = P["cpi_pct"][cpi_k], P["market_rent_growth_pct"][gm_k], P["expiry_convergence_share"][cv_k]
        s = summarise(run(cpi, gm, cv), cpi)
        s = s[s.tenant_type == "periodic"]
        for _, r in s.iterrows():
            sens.append(dict(cpi=cpi, market_growth=gm, convergence=cv, option=r.option,
                             paid_2028_2032=r.paid_2028_2032, saving_vs_expiry=r.saving_vs_expiry,
                             real_rent_change_pct=r.real_rent_change_2027_2032_pct))
    pd.DataFrame(sens).to_csv(OUT / "sensitivity.csv", index=False)

    charts(base)
    jurisdiction_chart()
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
