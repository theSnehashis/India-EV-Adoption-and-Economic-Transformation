<div align="center">

# India EV Adoption and Economic Transformation

### A Data-Driven Study of Energy Consumption, Economic Growth and Sustainable Mobility

![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy)
[![Code License](https://img.shields.io/badge/Code%20License-MIT-blue?style=for-the-badge)](LICENSE)
[![Content License](https://img.shields.io/badge/Content%20License-CC%20BY%204.0-lightgrey?style=for-the-badge)](https://creativecommons.org/licenses/by/4.0/)

**Energy Economics · Electric Mobility · Data Science · Sustainable Development**

[Overview](#overview) · [Key Findings](#key-findings) · [Data Sources](#data-sources) · [Getting Started](#getting-started) · [Citation](#citation) · [License](#license)

</div>

---

## Overview

Can electric mobility expand in India while conventional fuel consumption continues to grow?

This research examines India's petroleum consumption, vehicle registrations, electric vehicle (EV) adoption and economic growth using historical datasets, statistical analysis and reproducible Python workflows. It brings together energy, transportation and macroeconomic indicators to provide an empirical perspective on India's mobility transition.

The repository is intended for researchers, students, economists, data scientists and anyone interested in sustainable transportation. Visitors can explore saved results without installing software, reproduce the analysis using Jupyter notebooks, or adapt the original code for related research.

## Project Highlights

| Component | Coverage |
| :--- | :--- |
| Study area | India |
| Petroleum consumption | FY 1998–99 to FY 2024–25 |
| Recorded fuel-type registrations | FY 2014–15 to FY 2022–23 |
| Official national EV registrations | FY 2014–15 to FY 2024–25 |
| Scenario horizon | FY 2035–36 |
| Research objectives | 3 |
| Jupyter notebooks | 13 |
| Approach | Descriptive and empirical analysis |
| Target environment | Python 3.15 |

## Research Objectives

1. **Petroleum consumption and economic growth:** Examine historical petrol and diesel consumption and their statistical relationships with real GDP.
2. **Vehicle registrations and fuel transition:** Analyse recorded petrol, diesel and electric vehicle registrations and compare their trends with petroleum consumption.
3. **EV adoption and economic transformation:** Examine EV registrations alongside economic indicators and explore conditional future registration scenarios.

## Key Findings

### Conventional fuel consumption has grown substantially

| Fuel | FY 1998–99 | FY 2024–25 | Total increase |
| :--- | ---: | ---: | ---: |
| Petrol | 5.508 MMT | 40.004 MMT | 626.29% |
| Diesel | 37.216 MMT | 91.406 MMT | 145.61% |

*MMT = million metric tonnes.*

### Electric mobility is expanding rapidly

Official annual EV registrations increased from approximately 2,000 vehicles in FY 2014–15 to 1.968 million in FY 2024–25, based on published figures rounded in lakh units.

### Electrification and conventional fuel demand coexist

National petrol consumption, diesel consumption, real GDP and EV registrations increased between FY 2022–23 and FY 2024–25. The observed expansion of electric mobility was therefore not accompanied by an absolute decline in national petrol or diesel consumption over this period. This does not establish that EVs have no fuel-saving effect relative to a hypothetical scenario without electrification.

### Economic relationships depend on analytical choices

| Pearson correlation with real GDP | Petrol | Diesel |
| :--- | ---: | ---: |
| Annual levels (n = 27) | 0.997 | 0.967 |
| Annual growth rates (n = 26) | 0.657 | 0.670 |
| Growth rates excluding pandemic and rebound years (n = 24) | 0.152 | 0.386 |

The sensitivity of these descriptive correlations highlights why long-term co-movement should not be interpreted as causality.

### Future EV registration scenarios

Using FY 2024–25 annual registrations of 19.68 lakh as the baseline:

| Scenario | Assumed annual growth | FY 2035–36 annual registrations |
| :--- | ---: | ---: |
| Low growth | 5% | 33.66 lakh |
| Moderate growth | 10% | 56.15 lakh |
| High growth | 15% | 91.56 lakh |

*One lakh equals 100,000. These are conditional compound-growth scenarios over 11 annual intervals, not statistical forecasts or government targets.*

[Explore research charts and analytical outputs →](Output/)

## Research Methodology

```mermaid
flowchart TD
    A[Secondary data collection] --> B[Data cleaning and validation]
    B --> C[Financial-year alignment]
    C --> D[Data integration and transformation]
    D --> E[Petroleum and GDP]
    D --> F[Vehicle registrations and fuel use]
    D --> G[EV adoption and economic indicators]
    E --> H[Descriptive statistical analysis]
    F --> H
    G --> H
    H --> I[Correlation and sensitivity checks]
    G --> J[Conditional growth scenarios]
    I --> K[Visualisation and interpretation]
    J --> K
```

| Technique | Application |
| :--- | :--- |
| Exploratory data analysis | Identify historical patterns and data characteristics |
| Financial-year aggregation | Align observations across sources |
| Year-on-year growth | Compare annual changes |
| Base-year indexing | Compare variables measured in different units |
| Pearson correlation | Describe statistical associations |
| Sensitivity analysis | Examine changes across transformations and sample periods |
| Compound growth | Construct hypothetical EV registration trajectories |
| Data visualisation | Communicate empirical results |

Exploratory econometric and machine-learning implementations are retained for educational context. They are distinct from the primary descriptive findings and should not be interpreted as validated predictive models.

## Data Sources

| Provider | Data | Official resource |
| :--- | :--- | :--- |
| Petroleum Planning and Analysis Cell (PPAC) | Petrol and diesel consumption | [PPAC](https://ppac.gov.in/) |
| Ministry of Road Transport and Highways (MoRTH) | Transportation statistics | [MoRTH](https://morth.nic.in/) |
| VAHAN | Vehicle registrations by fuel type | [VAHAN Dashboard](https://vahan.parivahan.gov.in/vahan4dashboard/) |
| Ministry of Heavy Industries (MHI) | National EV registration statistics | [MHI](https://heavyindustries.gov.in/) |
| Press Information Bureau (PIB) | Official statistical releases | [PIB](https://pib.gov.in/) |
| World Bank | Macroeconomic indicators | [World Bank Open Data](https://data.worldbank.org/) |

### Economic indicators

| Indicator | World Bank series |
| :--- | :--- |
| Real GDP (constant 2015 US dollars) | [NY.GDP.MKTP.KD](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD?locations=IN) |
| Annual GDP growth | [NY.GDP.MKTP.KD.ZG](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=IN) |
| Nominal GNI per capita (current local currency) | [NY.GNP.PCAP.CN](https://data.worldbank.org/indicator/NY.GNP.PCAP.CN?locations=IN) |

Nominal GNI per capita is a per-capita income indicator, not a measure of real purchasing power.

- [Browse datasets](Datasets/)
- [Read source definitions, coverage and qualifications](Datasets/Paper_Graph_Source_Notes.txt)
- [Explore analytical outputs](Output/)

The supplied data are historical snapshots. Consult original providers for updated observations and redistribution conditions.

## Applications

| Domain | Potential use |
| :--- | :--- |
| Energy economics | Historical petroleum demand analysis |
| Transportation economics | Fuel-type registration and mobility trends |
| Data science | Applied Python, statistics and visualisation |
| Public policy | Evidence-informed discussion of sustainable transportation |
| Academic education | Research methodology and reproducible analysis |
| Scenario analysis | Exploring alternative EV growth assumptions |

The research relates to UN Sustainable Development Goals 7, 8, 9, 11 and 13, but does not directly measure emissions reductions or SDG achievement.

## Technology Stack

| Category | Tools |
| :--- | :--- |
| Programming and interactive computing | Python, Jupyter Notebook |
| Data processing | Pandas, NumPy, OpenPyXL |
| Statistical computing | SciPy, Statsmodels |
| Visualisation | Matplotlib, Seaborn |
| Optional exploratory modelling | Scikit-learn, SHAP |
| Version control | Git, GitHub |

## Repository Structure

```text
India-EV-Adoption-and-Economic-Transformation/
├── Code/
│   ├── objective_01/
│   ├── objective_02/
│   └── objective_03/
├── Datasets/
├── Output/
├── Insights/
├── README_Code_and_Outputs.md
├── requirements.txt
├── SETUP_WINDOWS.bat
├── LICENSE
└── README.md
```

| Resource | Description |
| :--- | :--- |
| [Code](Code/) | Jupyter notebooks and analytical implementations |
| [Datasets](Datasets/) | Source data and documentation |
| [Output](Output/) | Saved charts, tables and analytical results |
| [Insights](Insights/) | Objective-wise interpretation notes |
| [Technical documentation](README_Code_and_Outputs.md) | Detailed implementation and notebook guide |

## Getting Started

You can browse the saved outputs directly on GitHub without installing Python. To reproduce the analysis locally, follow the instructions below. VS Code is optional; Jupyter Notebook runs in a web browser.

### 1. Download the repository

```bash
git clone https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation.git
cd India-EV-Adoption-and-Economic-Transformation
```

Alternatively, select **Code → Download ZIP** on GitHub and extract the archive. Windows users may benefit from a short extraction path.

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -3.15 -m venv .venv315
.\.venv315\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
python3.15 -m venv .venv315
source .venv315/bin/activate
```

Python 3.15 is the target environment. Compatible binary packages may not be available for every Python build, operating system or architecture.

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip install notebook ipykernel
python -m pip check
```

Windows users can alternatively run `SETUP_WINDOWS.bat` from the project root.

### 4. Launch Jupyter Notebook

```bash
python -m ipykernel install --user --name india-ev-315 --display-name "Python 3.15 - India EV Research"
python -m notebook
```

Select the **Python 3.15 - India EV Research** kernel in Jupyter.

## Exploring and Reproducing the Research

| Module | Notebook directory |
| :--- | :--- |
| Petroleum consumption and economic growth | [Objective 1](Code/objective_01/) |
| Vehicle registrations and fuel transition | [Objective 2](Code/objective_02/) |
| EV adoption and economic transformation | [Objective 3](Code/objective_03/) |

1. Read the source notes before interpreting the data.
2. Select an objective and consult its notebook guide.
3. Run notebooks from the project root in objective and notebook-number order.
4. Execute notebook cells sequentially using the selected kernel.
5. Review the saved results and interpretation notes.

The repository includes source snapshots, executable notebooks, documented dependencies and saved results to support reproducibility. Re-running notebooks may overwrite outputs; use a separate working copy when experimenting.

See the [technical documentation](README_Code_and_Outputs.md) for additional details. Optional ARDL and SHAP analyses may be skipped when data or dependency requirements are not satisfied. Some legacy outputs use earlier definitions or assumptions and should not be treated as equivalent to the primary results.

## Research Limitations

- Descriptive associations do not establish causal relationships.
- The supplied fuel-type registration extract has unconfirmed extraction filters and is not a certified nationwide census.
- Annual EV registrations are flows, not cumulative active-fleet stock or independently measured sales.
- Nominal GNI per capita does not measure inflation-adjusted purchasing power.
- Petroleum consumption units were reconciled with published PPAC totals.
- Short EV time series constrain complex predictive modelling.
- Scenario results depend on fixed growth assumptions and do not estimate petroleum displacement or lifecycle emissions.
- Historical source snapshots may differ from subsequently revised official statistics.

## Research Team

| Author | Affiliation |
| :--- | :--- |
| Ankita Kabiraj | Bhawanipur Global Campus |
| Snehashis Dalui | Bhawanipur Global Campus |
| Madhurima Paul | Shoolini University, Himachal Pradesh |

Ankita Kabiraj and Snehashis Dalui contributed equally to this research. Madhurima Paul contributed to methodology and visualisation.

**Corresponding author:** Madhurima Paul

## Citation

Please acknowledge the research team and original data providers when using this repository in academic work.

```bibtex
@misc{kabiraj_dalui_paul_ev_research,
  author       = {Kabiraj, Ankita and Dalui, Snehashis and Paul, Madhurima},
  title        = {India EV Adoption and Economic Transformation},
  howpublished = {GitHub research repository},
  url          = {https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation},
  note         = {Academic research repository}
}
```

**Suggested reference:** Kabiraj, A., Dalui, S., & Paul, M. *India EV Adoption and Economic Transformation*. GitHub research repository.

This citation refers to the repository, not a peer-reviewed journal publication.

## Contributing

Constructive academic and technical feedback is welcome. Contributions may include reporting data inconsistencies, identifying implementation errors, suggesting official sources, improving reproducibility or proposing alternative analytical methods.

Please include relevant evidence, source references or reproducible examples when reporting issues.

[Open an issue](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation/issues)

## License

Copyright © 2026 Ankita Kabiraj, Snehashis Dalui, and Madhurima Paul.

| Material | License or terms |
| :--- | :--- |
| Original source code and executable notebook code | [MIT License](LICENSE) |
| Original explanatory documentation, notebook narrative and author-created visualisations | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Third-party datasets and materials | Original providers' applicable terms |
| Associated research manuscript | Excluded unless explicitly licensed separately |

The MIT License permits use, modification and redistribution, including commercial use, subject to retention of its copyright and permission notices. Its scope is limited to original software and associated software documentation, excluding research narrative, visualisations, datasets and manuscript materials covered separately above.

CC BY 4.0 permits sharing and adaptation, including commercial use, with appropriate attribution, a link to the license and an indication of changes. Reuse must not imply endorsement by the authors. Only materials for which the authors hold the necessary rights are covered.

Third-party materials remain subject to their original terms. Neither license grants rights to redistribute third-party datasets or overrides institutional or publisher agreements. The associated manuscript is not covered by these general licenses.

The software and research materials are provided without warranty, to the extent permitted by applicable law.

## Acknowledgements

The authors acknowledge Bhawanipur Global Campus and the supervising faculty for academic guidance, and the government institutions and international organisations responsible for maintaining the statistical resources used in this research.

## Contact

For research questions, technical feedback or collaboration enquiries, use the [GitHub Issues section](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation/issues).

---

<div align="center">

**Understanding India's Mobility Transition Through Data**

If you find this repository useful, consider giving it a star.

[![GitHub Stars](https://img.shields.io/github/stars/theSnehashis/India-EV-Adoption-and-Economic-Transformation?style=social)](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation)

</div>
