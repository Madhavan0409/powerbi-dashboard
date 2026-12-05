<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=190&color=0:0B1220,55:1E293B,100:F2C811&text=POWER%20BI%20DASHBOARDS&fontSize=46&fontColor=FFFFFF&fontAlignY=38&desc=Reports%20%C2%B7%20Star%20schema%20data%20%C2%B7%20DAX%20practice&descSize=15&descAlignY=60&descColor=FEF3C7" width="100%" alt="Power BI dashboards banner"/>

**Interactive Power BI reports built while learning data modelling and DAX.**

[![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/desktop/)
[![Excel](https://img.shields.io/badge/Excel-Datasets-217346?style=flat-square&logo=microsoftexcel&logoColor=white)](https://www.microsoft.com/microsoft-365/excel)
[![Python](https://img.shields.io/badge/Preview%20script-Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org)

[Overview](#overview) · [Preview](#preview) · [Reports](#reports) · [Dataset](#dataset) · [Open the reports](#open-the-reports)

</div>

---

## Overview

This repository stores my Power BI practice: three `.pbix` reports plus the source spreadsheets used to build them.

| Report | Focus |
|---|---|
| `Mobile shop sales.pbix` | Mobile retail sales, products, brands and customers |
| `Hospital Management.pbix` | Hospital operations dashboard |
| `newStore.pbix` | Retail store analysis |

> **About the screenshot:** GitHub cannot render `.pbix` files, so the preview below is generated from the included `Mobile_Shop_Sales_Dataset` with `scripts/build_preview.py`. It uses the same data model and KPIs as the Power BI report. Open the `.pbix` in Power BI Desktop for the full interactive version.

### Preview

![Mobile shop sales dashboard preview](docs/screenshots/dashboard-preview.png)

---

## Dataset

`datasets/Mobile_Shop_Sales_Dataset (1).xlsx` is a small **star schema**:

| Table | Rows | Columns |
|---|---|---|
| `FactSales` | 200 | `SalesID`, `InvoiceNo`, `SalesDate`, `CustomerID`, `ProductID`, `Quantity`, `UnitPrice`, `Discount`, `GST`, `NetAmount` |
| `DimProduct` | 20 | `ProductID`, `ProductName`, `BrandID`, `Category`, `RAM`, `StorageGB`, `Color`, `CostPrice`, `MRP` |
| `DimCustomer` | 50 | `CustomerID`, `CustomerName`, `Gender`, `City` |
| `DimBrand` | 5 | `BrandID`, `BrandName`, `Country` |

The relationship is `FactSales[ProductID] → DimProduct[ProductID] → DimBrand[BrandID]` and `FactSales[CustomerID] → DimCustomer[CustomerID]`.

**Snapshot from the included data:** ₹11.83M net revenue · 200 units · 200 invoices · 49 customers · 4 cities · 5 brands. The top city is Bengaluru and the top brand by revenue is Xiaomi in this sample.

---

## Repository structure

```text
powerbi-dashboard/
├── Hospital Management.pbix
├── Mobile shop sales.pbix
├── newStore.pbix
├── datasets/
│   ├── Mobile_Shop_Sales_Dataset (1).xlsx   # star schema (fact + dimensions)
│   ├── TEXT FUNCTION.xlsx                   # Excel text-function practice
│   └── text functions file excel.xlsx
├── scripts/
│   └── build_preview.py                     # builds reports/dashboard.html
├── reports/
│   └── dashboard.html                       # self-contained preview
├── docs/screenshots/
└── README.md
```

---

## Open the reports

1. Install **Power BI Desktop** (Windows).
2. Clone the repository.
3. Open a `.pbix` file.
4. If Power Query reports a missing source, update the file path to your local `datasets/` folder and click **Refresh**.

```powershell
git clone https://github.com/Madhavan0409/powerbi-dashboard.git
cd powerbi-dashboard
start "Mobile shop sales.pbix"
```

### Rebuild the preview

Requires Python 3.10+ with `pandas`, `openpyxl` and `matplotlib`.

```powershell
python -m pip install pandas openpyxl matplotlib
python scripts/build_preview.py
start reports/dashboard.html
```

---

## Skills demonstrated

- Designing a star schema with fact and dimension tables.
- Creating relationships and a date table for time intelligence.
- Writing DAX measures for revenue, units, average order value and customer counts.
- Building KPI cards, trend lines, bar charts and matrix visuals.
- Cleaning and transforming data in Power Query.
- Documenting a report so it can be refreshed by someone else.

---

## Roadmap

- [ ] Add screenshots of each `.pbix` report page.
- [ ] Document the DAX measures used in each report.
- [ ] Publish a sanitized report to Power BI Service.
- [ ] Add a data dictionary for the hospital dataset.
- [ ] Replace the static preview with a hosted, interactive version.

---

## Notes

- The included datasets are practice/synthetic data. Confirm you have the right to redistribute any dataset before publishing it.
- The `.pbix` files may reference local source paths; re-point them after cloning.
- This repository is for learning and portfolio purposes, not production reporting.

---

<div align="center">

**Built by [Madhavan C.](https://github.com/Madhavan0409)**

Part of the [Madhavan0409 AI & Data portfolio](https://github.com/Madhavan0409)

</div>
