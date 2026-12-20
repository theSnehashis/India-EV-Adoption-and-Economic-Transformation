# Latest addition — Objective 2, manuscript Figure 5

`Code/objective_02/03_Vehicle_Petroleum.ipynb` — final cell 17 (Python code cell 8). The previous 16 cells were untouched. This cell generates the two-panel indexed registration/consumption comparison, saves the PNG and CSV under Output/Paper_Figures, and displays them. The existing correlation sensitivity code cell remains at Objective 3 cell 18, now numbered Figure 8.

# Final additions — manuscript Figures 3 and 8

Only the two previously empty final code cells were filled in this update. The original seven marked cells, all other notebooks, and all source datasets remain unchanged.

| Final paper figure | Existing notebook | Overall cell (includes Markdown) | Code cell only |
|---|---|---:|---:|
| 3 — Annual growth of petrol, diesel and real GDP | Code/objective_01/02_Economic_Relationship.ipynb | 22 | 11 |
| 8 — Descriptive correlation sensitivity | Code/objective_03/02_EV_Economic_Factors.ipynb | 18 | 9 |

Search for `PAPER FIGURE 3 — ANNUAL GROWTH` or `PAPER FIGURE 8 — DESCRIPTIVE CORRELATION SENSITIVITY`. Both cells generate their PNG and CSV in the existing Output/Paper_Figures folder and display the results in the notebook. Run the cells individually or Run All in the existing notebooks. The published paper's numbering differs from the original seven graph IDs below. No new notebooks or project directories were introduced.

---

# Corrected research graphs — exact cell replacement guide

This is the updated EV_RESEARCH workspace based on the user-supplied EV_RESEARCH(1).zip. The seven replacement cells are already installed, executed and saved with their PNG and table output. No manual replacement is needed if you open the corrected ZIP.

## Locations (1-based indices)
The "all cells" column counts Markdown and code cells from the very top; the "code cells only" column counts only code cells, including the formerly empty final cell. A Jupyter execution count in square brackets is NOT a fixed cell number. Use the old heading or search PAPER FIGURE N to locate the corrected cell.

| Figure | Original notebook (relative to Code/) | All cells | Code cells only | Previous heading/anchor | Replacement file |
| --- | --- | ---: | ---: | --- | --- |
| 1 | objective_01/01_Petrol_Diesel.ipynb | 17 | 8 | SECTION 8: PETROL-DIESEL COMPARISON | Paper_Graph_Cell_Replacements/figure_01_replace_cell.py |
| 2 | objective_01/02_Economic_Relationship.ipynb | 13 | 6 | SECTION 5: PETROLEUM CONSUMPTION AND GDP | Paper_Graph_Cell_Replacements/figure_02_replace_cell.py |
| 3 | objective_02/01_Fuel_Registration.ipynb | 17 | 8 | Previously empty final code cell after output inventory | Paper_Graph_Cell_Replacements/figure_03_replace_cell.py |
| 4 | objective_03/01_EV_Adoption.ipynb | 7 | 3 | OUTPUT 1: HISTORICAL NATIONAL EV REGISTRATIONS | Paper_Graph_Cell_Replacements/figure_04_replace_cell.py |
| 5 | objective_03/02_EV_Economic_Factors.ipynb | 7 | 3 | EV REGISTRATIONS VS GDP AND PER CAPITA INCOME | Paper_Graph_Cell_Replacements/figure_05_replace_cell.py |
| 6 | objective_03/02_EV_Economic_Factors.ipynb | 17 | 8 | Previously empty final code cell after output inventory | Paper_Graph_Cell_Replacements/figure_06_replace_cell.py |
| 7 | objective_03/04_EV_Scenarios.ipynb | 7 | 3 | Outputs 18–20: Three EV adoption scenarios | Paper_Graph_Cell_Replacements/figure_07_replace_cell.py |

Companion correction: objective_03/01_EV_Adoption.ipynb, all-cell 11 / code-cell 5, Output 3: Annual EV registration growth. Replacement: Paper_Graph_Cell_Replacements/companion_ev_growth_replace_cell.py. This cell must follow Figure 4.

## How to use
1. Extract the corrected ZIP into a new directory; open EV_RESEARCH in VS Code. Do not merge old output folders over this revision.
2. Select your current project Python environment. If required, install graph dependencies with python -m pip install -r Code/requirements-paper-graphs.txt.
3. To regenerate all seven with one terminal command from project root: python Code/paper_graphs.py
4. Or run the seven marked notebook cells individually. They automatically locate the shared Code/paper_graphs.py module by checking the working directory and its parents. Figure 4 normally follows the notebook initialization; the official growth companion uses its national table and original save_plot utilities.
5. Every graph updates the original objective output path and a clean copy in Output/Paper_Figures. All plot-specific FY data and the recalculated correlations are in Output/Paper_Figures/data/. Corresponding paper_*.csv data copies exist alongside original graph paths.
6. For manual replacement in a prior workspace, copy the shared Code/paper_graphs.py file AND Datasets/Objective_03_EV_Adoption_and_Economic_Transformation/Official_VAHAN_EV_Registrations_FY.csv, then copy the complete corresponding replacement cell file from Code/Paper_Graph_Cell_Replacements. Prefer the corrected ZIP to avoid stale legacy scripts and incompatible scenario tables.

## Actual seven cell codes
Complete independent plotting algorithms are in Code/paper_graphs.py. The cells below call exactly the same shared implementation to avoid duplicate, divergent analysis. Each cell displays the saved table and image in Jupyter.

### Figure 1 — objective_01/01_Petrol_Diesel.ipynb, cell 17

```python
# PAPER FIGURE 1: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_1 = show_paper_graph(1)
```

### Figure 2 — objective_01/02_Economic_Relationship.ipynb, cell 13

```python
# PAPER FIGURE 2: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_2 = show_paper_graph(2)
```

### Figure 3 — objective_02/01_Fuel_Registration.ipynb, cell 17

```python
# PAPER FIGURE 3: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_3 = show_paper_graph(3)
```

### Figure 4 — objective_03/01_EV_Adoption.ipynb, cell 7

```python
# PAPER FIGURE 4: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_4 = show_paper_graph(4)

# Preserve detailed records for separate legacy category/state diagnostics.
if "ev_data" in globals():
    ev = ev_data()
import pandas as pd
national = pd.read_csv(paper_result_4["table"])
```

### Figure 5 — objective_03/02_EV_Economic_Factors.ipynb, cell 7

```python
# PAPER FIGURE 5: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_5 = show_paper_graph(5)
```

### Figure 6 — objective_03/02_EV_Economic_Factors.ipynb, cell 17

```python
# PAPER FIGURE 6: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_6 = show_paper_graph(6)
```

### Figure 7 — objective_03/04_EV_Scenarios.ipynb, cell 7

```python
# PAPER FIGURE 7: revised financial-year line/bar chart
from pathlib import Path
import sys

project_root = next(
    (p for p in (Path.cwd(), *Path.cwd().parents)
     if (p / "Code" / "paper_graphs.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Open the extracted EV_RESEARCH folder in VS Code.")
sys.path.insert(0, str(project_root / "Code"))
from paper_graphs import show_paper_graph

paper_result_7 = show_paper_graph(7)
```

### Companion EV growth cell — 01_EV_Adoption.ipynb, all-cell 11

```python
# Companion correction: official FY-on-FY EV registration growth
# Run PAPER FIGURE 4 first. Official series is in lakh.
import matplotlib.pyplot as plt
from IPython.display import display

growth = national[["FY_start", "Financial_year", "EV_registrations_lakh", "EV_growth_pct"]].copy()
display(growth)
save_table(growth, "01_ev_adoption", "03_ev_annual_growth.csv")
plt.figure(figsize=(10, 5))
plt.bar(growth["Financial_year"], growth["EV_growth_pct"], color="#147F71")
plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(rotation=30)
plt.title("Official year-on-year EV registration growth")
plt.xlabel("Financial year")
plt.ylabel("Growth (%)")
save_plot("01_ev_adoption", "03_ev_annual_growth.png")
```

## What was and was not changed
- The original seven PNG paths are updated, clean copies are collected in Output/Paper_Figures, and the seven corrected cells and companion growth cell were executed successfully. Old chart-saving code in complete_missing_graphs.py and refine_objective_alignment.py no longer overwrites these designated PNGs with the old definitions.
- The official published EV data preserve lakh precision, not invented exact vehicle counts. Figure 3 still has unconfirmed original VAHAN extraction coverage. Figure 7 is hypothetical, not a forecast. See Datasets/Paper_Graph_Source_Notes.txt for citation URLs and fiscal-year definitions.
- The older scenario table is preserved as 18_19_20_ev_adoption_scenarios_legacy.csv solely for the legacy 05_Economic_Impact.ipynb; the revised scenario CSV is now in lakh with clearly named columns. The legacy notebook is explicitly warned not to use registration flow as active fleet or to cite its results.
- Other notebooks, raw data tables, saved graphs, insights and the earlier Word report remain as legacy project material; their methods and results were not comprehensively rerun or revalidated. The PDF manuscript is not edited. Avoid mixing old dates, statistics or graphs with these seven corrected paper figures.
- Generated checkpoints and Python bytecode cache copies are omitted from the ZIP to avoid presenting stale graphs/code as editable originals.
- The seven replacement cells and the directly dependent growth cell were executed from their actual notebook directories using the available Python libraries. Their outputs and all seven plot-data files were verified; the full 13-notebook research pipeline was not executed.
