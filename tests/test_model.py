"""Model and data checks. Run: pytest -q"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "model"))
import rent_scenarios as rs  # noqa: E402


def test_rents_never_fall():
    df = rs.run(2.5, 3.0, 1.0)
    for _, g in df.groupby(["option", "tenant_type"]):
        assert g.sort_values("year").rent.diff().dropna().ge(-0.01).all()


def test_capped_periodic_rent_never_exceeds_market_after_2027():
    df = rs.run(2.5, 3.0, 1.0)
    d = df[(df.tenant_type == "periodic") & (df.year >= 2028) & (df.option.isin(["B", "C", "D"]))]
    assert (d.rent <= d.market_rent + 0.01).all()


def test_statutory_5pct_applies_in_2026_and_2027():
    df = rs.run(2.5, 3.0, 1.0)
    p = df[(df.option == "C") & (df.tenant_type == "periodic")].set_index("year").rent
    assert round(p[2026] / p[2025], 4) == 1.05 and round(p[2027] / p[2026], 4) == 1.05


def test_guideline_is_clipped():
    assert rs.guideline(0.5) == 2.0 and rs.guideline(9.0) == 5.0 and rs.guideline(3.3) == 3.3


def test_every_data_row_has_a_source():
    for f in (ROOT / "data").glob("*.csv"):
        df = pd.read_csv(f)
        assert "source_url" in df.columns, f.name
        assert df.source_url.notna().all() and df.source_url.str.startswith("http").all(), f.name
