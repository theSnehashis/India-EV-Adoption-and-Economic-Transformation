# Latest revision — eleven publication graph outputs

## Current workspace: Python 3.15 and final 11 paper figures

1. Open this extracted project root in VS Code.
2. Run `.\SETUP_WINDOWS.bat` in PowerShell, or run `py -3.15 -m venv .venv315` followed by `.\.venv315\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt`.
3. Select the `.venv315\Scripts\python.exe` Jupyter kernel, then run the existing notebooks in objective and notebook-number order.
4. For the paper, run the existing cells marked PAPER FIGURE. They contain the actual Python plot code (no calls to the external publication helper). See CELL_REPLACEMENT_GUIDE.md for exact existing cell numbers.

The final 11 figures use the original research inputs; figure 7 has separate original-unit panels, and the post-2022 petrol/diesel and GDP plots are separate figures 9 and 10. The previous combined chart is retained only in the legacy objective output folder. ARDL/SHAP may legitimately be skipped, as documented.


Use CELL_REPLACEMENT_GUIDE.md first. The eleven publication PNGs and their aligned data tables are in Output/Paper_Figures. The ten marked existing Python code cells directly reproduce the eleven plots and output tables; one cell generates figures 9 and 10 separately. No external paper plotting helper is required.

The remaining original project materials and results below are retained as legacy research context, not all verified publication outputs. In particular do not use the previous EV proxy series, partial 2024 annual endpoint, old scenario assumptions or stock/flow cost sensitivities as support for the new figures. Read Datasets/Paper_Graph_Source_Notes.txt. Existing narrative/Word report metadata can be stale and must be revised separately. The updated graphs cover India only; the rest of the original project may still include supplementary state diagnostics.

---

# Electric Vehicle Adoption and Economic Transformation in India

## A Data-Driven Analysis of Sustainable Mobility, Energy Transition and Economic Growth

This workspace contains the code, data, notebooks, graph outputs, insight notes, and compiled report for a three-objective study of India's petroleum consumption, vehicle registrations, and electric-vehicle (EV) adoption. It includes 13 Jupyter notebooks, organized by objective, and preserves the supplied source datasets.

## Research objectives

1. **Petroleum consumption and economic growth** — examine petrol and diesel consumption patterns and their descriptive relationship with GDP and selected economic indicators.
2. **Vehicle registrations and fuel transition** — compare registrations across fuel types and explore their relationship to petroleum consumption and road-transport activity.
3. **EV adoption and economic transformation** — describe EV adoption and its relationship with economic indicators, then assess scenario-based energy and cost sensitivities.

## Project contents

| Path | Contents |
|---|---|
| `Code/objective_01/` | Four notebooks covering petroleum trends, economic relationships, correlation and stationarity, and ARDL/ECM readiness. |
| `Code/objective_02/` | Four notebooks covering fuel registrations, transition patterns, registration/petroleum comparisons, and transport demand. |
| `Code/objective_03/` | Five notebooks covering EV adoption, economic factors, econometric/ML analysis, scenarios, and economic impacts. |
| `Code/` | Shared research utilities and scripts for supplemental graphs, data extensions, graph organization, integrated charts, and report generation. |
| `Datasets/` | Supplied ZIP archives and extracted source data, organized by objective. The supplemental World Bank snapshot and source note are in the Objective 3 dataset folder. |
| `Output/objective_01/`–`Output/objective_03/` | Notebook outputs, including tables, reports, scenario results, and **95 PNG charts** across the three objectives, with `Output/Graph_Manifest.txt` cataloging the chart paths. |
| `Output/Paper_Figures/` | Eleven final paper figure outputs and aligned data tables. Original exploratory charts are retained; the relevant publication aliases have been updated. |
| `Insights/` | Three objective-wise Markdown reports with links and interpretations for all 95 output charts, plus this folder's index. |
| `Research_Objectives_Methodology_and_Graph_Insights.docx` | Compiled research report with objectives, methodology, limitations, and the graph catalogue. |
| `README_Code_and_Outputs.md` | This project guide. |

## Getting started

Use Python 3.15 and the single project environment set up as described above. In VS Code use the .venv315 Python interpreter for all notebooks.

Open a notebook under `Code/objective_01/`, `Code/objective_02/`, or `Code/objective_03/` and run cells from top to bottom. Follow the notebook's Markdown instructions and use the same project environment for all cells. Run Objective 1 before Objective 2 if you want Objective 2 to use the optional petroleum-consumption outputs from Objective 1.

Notebook cells display tables and charts and save applicable results into the matching `Output/objective_XX/` folder. The delivered notebooks currently contain embedded cell outputs. Rerun cells from top to bottom when reproducing results, and save the notebook (`Ctrl+S`) if you want refreshed outputs retained in the `.ipynb` file.

## Optional project scripts

Run these commands from the project root when you need to refresh or rebuild the corresponding deliverable:

- `python Code/complete_missing_graphs.py` — regenerate supplemental comparative charts and summaries.
- `python Code/refine_objective_alignment.py` — retrieve and apply supplemental India World Bank indicators, refresh related outputs, and update the source note. This requires an internet connection.
- `python Code/make_integrated_ev_forecast_graph.py` — rebuild the integrated historical-registration and illustrative EV-scenario chart from its prepared registration CSV.
- `python Code/build_research_report.py` — rebuild the Word report from the current `Output/` images and the methodology and insight text maintained by the report generator.

`python Code/organize_graph_folder.py` scans PNG files under `Output/` and updates `Output/Graph_Manifest.txt`.

## Recommended notebook order

- **Objective 1:** `01_Petrol_Diesel.ipynb` → `02_Economic_Relationship.ipynb` → `03_Correlation_Stationarity.ipynb` → `04_Cointegration_ARDL_ECM.ipynb`
- **Objective 2:** `01_Fuel_Registration.ipynb` → `02_Fuel_Transition.ipynb` → `03_Vehicle_Petroleum.ipynb` → `04_Transport_Demand.ipynb`
- **Objective 3:** `01_EV_Adoption.ipynb` → `02_EV_Economic_Factors.ipynb` → `03_EV_Econometric_ML.ipynb` → `04_EV_Scenarios.ipynb` → `05_Economic_Impact.ipynb`

## Data and interpretation notes

- The supplemental World Bank series include GDP in current US dollars, GDP in constant 2015 US dollars, annual real GDP growth, and GNI per capita in current INR through 2024. GNI per capita is used as the available national per-capita-income measure; it is not identical to India's official per-capita Net National Income.
- The post-2022 integrated economic comparisons cover only 2022–2024. The 2024 EV total in the source field (`EV_Sales_Quantity`) is 143,182 and may be incomplete or differently covered. Confirm the source definition and coverage before describing these values as registrations, sales, or a full-year market trend.
- Fuel-registration, EV-sales, state-level, and West Bengal series may come from different sources and use different time periods or definitions. National calendar years and state financial years are not directly interchangeable.
- GDP/current-price series, real GDP, per-capita income, fuel consumption, and registration counts have different units. Indexed or dual-axis charts support descriptive comparisons only; correlations and co-movement do not establish causality.
- EV registrations are annual flows, not active-fleet stock. Scenario and impact charts depend on stated assumptions; they are sensitivities, not official forecasts or measured savings.
- Some supplied variables—such as dated subsidies, electricity tariffs, interest rates, and historical EV transaction prices—are not available as validated comparable time series in the supplied files. The analyses flag these limitations rather than invent observations.

Read the relevant [insight reports](Insights/README.md), notebook notes, and output assumptions before using results in academic conclusions. No synthetic observations have been added to the supplied datasets.

The additional Objective 2 figure (Figure 5) is generated in all-cell 18 of `Code/objective_02/03_Vehicle_Petroleum.ipynb`. The prior correlation sensitivity chart is now paper Figure 8.
