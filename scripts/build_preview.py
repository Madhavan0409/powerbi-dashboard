"""Build a static dashboard preview from the bundled mobile-shop dataset.

Power BI Desktop is required to open the .pbix reports. This script provides a
reproducible, browser-friendly preview of the included star-schema dataset.
"""

from __future__ import annotations

import base64
import io
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "datasets" / "Mobile_Shop_Sales_Dataset (1).xlsx"
OUT = ROOT / "reports" / "dashboard.html"

BG = "#070b14"
PANEL = "#0d1424"
GRID = "#1e293b"
TEXT = "#e2e8f0"
MUTED = "#94a3b8"
CYAN = "#22d3ee"
AMBER = "#fbbf24"
VIOLET = "#a78bfa"
GREEN = "#34d399"


def fig_to_uri(fig: plt.Figure) -> str:
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight", transparent=True)
    plt.close(fig)
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def style(ax: plt.Axes) -> None:
    ax.set_facecolor(PANEL)
    ax.tick_params(colors=MUTED, labelsize=8)
    for spine in ax.spines.values():
        spine.set_color(GRID)
    ax.grid(axis="y", color=GRID, linewidth=0.7, alpha=0.7)
    ax.set_axisbelow(True)
    ax.title.set_color(TEXT)


def main() -> None:
    fact = pd.read_excel(DATA, sheet_name="FactSales")
    products = pd.read_excel(DATA, sheet_name="DimProduct")
    brands = pd.read_excel(DATA, sheet_name="DimBrand")
    customers = pd.read_excel(DATA, sheet_name="DimCustomer")

    fact["SalesDate"] = pd.to_datetime(fact["SalesDate"])
    df = (
        fact.merge(products, on="ProductID", how="left")
        .merge(brands, on="BrandID", how="left")
        .merge(customers, on="CustomerID", how="left")
    )

    revenue = float(df["NetAmount"].sum())
    units = int(df["Quantity"].sum())
    orders = int(df["InvoiceNo"].nunique())
    aov = revenue / orders
    month = df["SalesDate"].dt.to_period("M").dt.to_timestamp()
    monthly = df.groupby(month)["NetAmount"].sum().sort_index()
    brand_rev = df.groupby("BrandName")["NetAmount"].sum().sort_values(ascending=False)
    city_rev = df.groupby("City")["NetAmount"].sum().sort_values(ascending=False).head(8)
    top_products = (
        df.groupby("ProductName")
        .agg(revenue=("NetAmount", "sum"), units=("Quantity", "sum"))
        .sort_values("revenue", ascending=False)
        .head(6)
    )

    # ---- charts -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.plot(monthly.index, monthly.values / 1000, color=CYAN, linewidth=2.2, marker="o", markersize=3)
    ax.fill_between(monthly.index, monthly.values / 1000, color=CYAN, alpha=0.12)
    ax.set_title("Monthly net revenue (thousands)", loc="left", fontsize=11, pad=12, fontweight="bold", color=TEXT)
    ax.set_ylabel("Revenue (k)", color=MUTED, fontsize=8)
    style(ax)
    fig.autofmt_xdate(rotation=0, ha="center")
    monthly_uri = fig_to_uri(fig)

    fig, ax = plt.subplots(figsize=(4.6, 3.2))
    colors = [CYAN, VIOLET, AMBER, GREEN, "#f472b6", "#60a5fa"]
    ax.barh(brand_rev.index[::-1], brand_rev.values[::-1] / 1000, color=colors[: len(brand_rev)][::-1], height=0.62)
    ax.set_title("Revenue by brand (thousands)", loc="left", fontsize=11, pad=12, fontweight="bold", color=TEXT)
    ax.grid(axis="x", color=GRID, linewidth=0.7, alpha=0.7)
    ax.grid(axis="y", visible=False)
    style(ax)
    brand_uri = fig_to_uri(fig)

    fig, ax = plt.subplots(figsize=(4.6, 3.2))
    ax.bar(city_rev.index, city_rev.values / 1000, color=VIOLET, width=0.6)
    ax.set_title("Revenue by city (thousands)", loc="left", fontsize=11, pad=12, fontweight="bold", color=TEXT)
    ax.tick_params(axis="x", rotation=28)
    style(ax)
    city_uri = fig_to_uri(fig)

    rows = "".join(
        f"<tr><td>{name}</td><td>{row.revenue:,.0f}</td><td>{int(row.units)}</td></tr>"
        for name, row in top_products.iterrows()
    )

    cards = [
        ("Net revenue", f"â‚¹{revenue/1_000_000:.2f}M", "Across all invoices"),
        ("Units sold", f"{units:,}", f"{orders:,} invoices"),
        ("Average order", f"â‚¹{aov:,.0f}", "Net of discount + GST"),
        ("Customers", f"{df['CustomerID'].nunique()}", f"{df['City'].nunique()} cities"),
    ]
    card_html = "".join(
        f'<div class="card"><span>{label}</span><strong>{value}</strong><small>{note}</small></div>'
        for label, value, note in cards
    )

    document = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Mobile Shop Sales Â· Dashboard Preview</title>
<style>
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:{BG}; color:{TEXT}; font-family:'Segoe UI',system-ui,-apple-system,sans-serif; }}
  .page {{ max-width:1240px; margin:0 auto; padding:34px 30px 40px; }}
  header {{ display:flex; justify-content:space-between; align-items:flex-end; gap:20px; margin-bottom:24px; }}
  .eyebrow {{ color:{CYAN}; font-size:11px; font-weight:800; letter-spacing:.18em; text-transform:uppercase; }}
  h1 {{ margin:7px 0 6px; font-size:38px; letter-spacing:-1.2px; }}
  .sub {{ color:{MUTED}; font-size:13px; margin:0; }}
  .badge {{ border:1px solid {GRID}; background:{PANEL}; color:{MUTED}; padding:8px 13px; border-radius:999px; font-size:11px; white-space:nowrap; }}
  .cards {{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:16px; }}
  .card {{ background:{PANEL}; border:1px solid {GRID}; border-radius:14px; padding:17px 18px; }}
  .card span {{ color:{MUTED}; font-size:10px; font-weight:800; letter-spacing:.1em; text-transform:uppercase; }}
  .card strong {{ display:block; font-size:30px; letter-spacing:-1px; margin:8px 0 3px; }}
  .card small {{ color:#64748b; font-size:10px; }}
  .grid {{ display:grid; grid-template-columns:1.6fr 1fr; gap:14px; }}
  .row2 {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin-top:14px; }}
  .panel {{ background:{PANEL}; border:1px solid {GRID}; border-radius:14px; padding:8px 10px 4px; }}
  .panel img {{ display:block; width:100%; }}
  .tablepanel {{ background:{PANEL}; border:1px solid {GRID}; border-radius:14px; padding:18px; }}
  .tablepanel h2 {{ font-size:13px; margin:0 0 12px; letter-spacing:.02em; }}
  table {{ width:100%; border-collapse:collapse; font-size:12px; }}
  th {{ text-align:left; color:{MUTED}; font-size:10px; text-transform:uppercase; letter-spacing:.08em; padding:0 0 9px; border-bottom:1px solid {GRID}; }}
  td {{ padding:9px 0; border-bottom:1px solid #131c2e; color:#cbd5e1; }}
  td:nth-child(2), td:nth-child(3), th:nth-child(2), th:nth-child(3) {{ text-align:right; }}
  footer {{ margin-top:20px; color:#64748b; font-size:10px; display:flex; justify-content:space-between; gap:20px; }}
  .accent {{ color:{AMBER}; }}
</style>
</head>
<body>
<div class="page">
  <header>
    <div>
      <div class="eyebrow">Power BI Portfolio Â· Dashboard Preview</div>
      <h1>Mobile Shop Sales</h1>
      <p class="sub">Star-schema sales model: {orders} invoices, {units} units, {df['ProductID'].nunique()} products, {df['BrandName'].nunique()} brands.</p>
    </div>
    <div class="badge">2024 â€“ 2026 Â· generated from bundled dataset</div>
  </header>

  <section class="cards">{card_html}</section>

  <section class="grid">
    <div class="panel"><img src="{monthly_uri}" alt="Monthly revenue trend"/></div>
    <div class="panel"><img src="{brand_uri}" alt="Revenue by brand"/></div>
  </section>

  <section class="row2">
    <div class="panel"><img src="{city_uri}" alt="Revenue by city"/></div>
    <div class="tablepanel">
      <h2>Top products by revenue</h2>
      <table><thead><tr><th>Product</th><th>Revenue</th><th>Units</th></tr></thead><tbody>{rows}</tbody></table>
    </div>
  </section>

  <footer>
    <span>Preview generated by <span class="accent">scripts/build_preview.py</span> from datasets/Mobile_Shop_Sales_Dataset (1).xlsx</span>
    <span>Open the .pbix files in Power BI Desktop for the full reports</span>
  </footer>
</div>
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(document, encoding="utf-8")
    print(f"Wrote {OUT}")
    print(f"Revenue {revenue:,.0f} | {units} units | {orders} invoices")


if __name__ == "__main__":
    main()
