# India EV Adoption and Economic Transformation

This research project examines India's petroleum consumption, vehicle fuel registrations, and electric-vehicle (EV) adoption using Python, Jupyter notebooks, source datasets, and generated figures.

## Research objectives

1. **Petroleum and economic growth** — describe petrol and diesel consumption and compare it with selected economic indicators.
2. **Vehicle registrations and fuel transition** — examine registrations by fuel type and their relationship to petroleum use and transport activity.
3. **EV adoption and economic transformation** — analyze EV registration patterns and economic indicators, with clearly labeled scenario sensitivities.

These are primarily descriptive analyses. Correlations and visual co-movement do not establish causality, and scenario outputs are not official forecasts.

## Repository contents

- [`Code/`](Code/) — 13 Jupyter notebooks, shared utilities, and scripts.
- [`Datasets/`](Datasets/) — supplied source datasets, extracts, and source notes.
- [`Output/`](Output/) — saved analysis results and charts, including seven revised paper figures in `Output/Paper_Figures/`.
- [`Insights/`](Insights/) — chart interpretation notes organized by objective.
- [`README_Code_and_Outputs.md`](README_Code_and_Outputs.md) — detailed notebook, output, and methodology guide.
- [`CELL_REPLACEMENT_GUIDE.md`](CELL_REPLACEMENT_GUIDE.md) — notes on the revised paper-figure notebook cells.
- [`Research_Objectives_Methodology_and_Graph_Insights.docx`](Research_Objectives_Methodology_and_Graph_Insights.docx) — compiled research report; some narrative or metadata may predate the revised figures.

## Getting started

Use Python and Jupyter. Each objective has its own dependency file. Install the requirements for the objective you plan to run, then open its notebooks in order:

```powershell
python -m pip install -r Code\objective_01\requirements.txt
```

For Objective 2 or 3, install its corresponding `requirements.txt` instead. Because dependency versions differ across objectives, separate virtual environments are recommended.

Run notebooks from the project root and execute cells from top to bottom. The notebooks load their source files from `Datasets/` and save generated files under the matching `Output/objective_XX/` folder. See each objective's README for notebook order:

- [Objective 1](Code/objective_01/README.md)
- [Objective 2](Code/objective_02/README.md)
- [Objective 3](Code/objective_03/README.md)

To regenerate the revised paper figures, install `Code/requirements-paper-graphs.txt` and run from the project root:

```powershell
python Code\paper_graphs.py
```

## Data, sources, and limitations

Read [`Datasets/Paper_Graph_Source_Notes.txt`](Datasets/Paper_Graph_Source_Notes.txt) before interpreting or reusing the revised figures. It documents source definitions, coverage, alignment, and qualifications. In particular:

- The fuel-registration extract used for one comparison has unconfirmed extraction filters and should not be treated as a certified all-India census.
- EV figures are annual registration flows, not sales measured separately or active-fleet stock.
- Several legacy datasets, analyses, and outputs remain for research context and may use different definitions, coverage, or assumptions from the revised figures.
- Verify the original sources' redistribution terms before republishing their data. Source attribution and notes are provided where available.

## Reproducibility

The repository includes saved charts and outputs for reference. Re-running notebooks may overwrite generated files. Optional scripts and their limitations are described in [`README_Code_and_Outputs.md`](README_Code_and_Outputs.md).
