<div align="center">
  <h1>India EV Adoption and Economic Transformation</h1>
  <p><strong>A Data-Driven Study of Energy Consumption, Economic Growth and Sustainable Mobility</strong></p>
  <p>
    <img alt="Python 3.15" src="https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white">
    <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&amp;logo=jupyter&amp;logoColor=white">
    <img alt="Pandas" src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&amp;logo=pandas&amp;logoColor=white">
    <img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&amp;logo=numpy&amp;logoColor=white">
  </p>
  <p>
    <img alt="Academic research" src="https://img.shields.io/badge/Academic-Research-26734D?style=flat-square">
    <img alt="Study area India" src="https://img.shields.io/badge/Study%20Area-India-E58A24?style=flat-square">
    <a href="LICENSE"><img alt="MIT code license" src="https://img.shields.io/badge/Code-MIT-26734D?style=flat-square"></a>
    <a href="https://creativecommons.org/licenses/by/4.0/"><img alt="CC BY 4.0 content license" src="https://img.shields.io/badge/Content-CC%20BY%204.0-52677D?style=flat-square"></a>
  </p>
  <p>Energy Economics · Electric Mobility · Data Science · Sustainable Development</p>
  <p><a href="#overview">Overview</a> · <a href="#key-findings">Findings</a> · <a href="#data-sources">Data</a> · <a href="#getting-started">Setup</a> · <a href="#citation">Citation</a> · <a href="#license">License</a></p>
</div>

---

## Overview

> **Research question:** Can electric mobility transform India's transportation sector without an immediate reduction in conventional fuel consumption?

India's transition towards electric vehicles is taking place alongside rapid economic development, increasing transportation demand and changing energy consumption patterns.

This research project investigates the relationships between petroleum consumption, vehicle registrations, electric vehicle (EV) adoption and economic growth in India using historical datasets, statistical analysis and reproducible Python-based workflows.

By integrating energy, transportation and macroeconomic data, the project provides an empirical perspective on India's evolving mobility landscape and its implications for sustainable development.

The repository serves as a research and educational resource for students, researchers, economists, data scientists and individuals interested in energy transition and sustainable transportation.

---

## Project Highlights

| **27** | **13** | **3** |
| :---: | :---: | :---: |
| Fuel-data years | Notebooks | Objectives |

| Research component | Coverage |
| :--- | :--- |
| Geographical focus | India |
| Petroleum consumption | FY 1998–99 to FY 2024–25 |
| Fuel-type vehicle registrations | FY 2014–15 to FY 2022–23 |
| Electric vehicle registrations | FY 2014–15 to FY 2024–25 |
| Future scenario horizon | FY 2035–36 |
| Research objectives | 3 |
| Jupyter notebooks | 13 |
| Analytical approach | Descriptive statistics and empirical analysis |
| Data sources | Government and international statistical databases |
| Programming environment | Python 3.15 |

---

## Research Objectives

| Objective | Explore |
| :--- | :--- |
| 01 · Petroleum & GDP | [Notebooks](Code/objective_01/) |
| 02 · Fuel registrations | [Notebooks](Code/objective_02/) |
| 03 · EVs & economy | [Notebooks](Code/objective_03/) |

### 01 — Petroleum Consumption and Economic Growth

Investigate historical petrol and diesel consumption patterns in India and examine their statistical relationships with real Gross Domestic Product (GDP).

### 02 — Vehicle Registrations and Fuel Transition

Analyse changes in petrol, diesel and electric vehicle registrations and examine their relationship with conventional fuel consumption and transportation demand.

### 03 — EV Adoption and Economic Transformation

Examine electric vehicle adoption in relation to economic growth and per-capita income, investigate recent mobility transition patterns and explore alternative future EV registration scenarios.

---

## Key Findings

### Petroleum Consumption Continues to Increase

Between FY 1998–99 and FY 2024–25, India experienced substantial growth in conventional fuel consumption.

| Fuel | FY 1998–99 | FY 2024–25 | Total Increase |
| :--- | ---: | ---: | ---: |
| Petrol | 5.508 MMT | 40.004 MMT | 626.29% |
| Diesel | 37.216 MMT | 91.406 MMT | 145.61% |

*MMT = Million Metric Tonnes.*

![Historical Petroleum Consumption in India](Output/Paper_Figures/fig01_petrol_diesel_consumption.png)

### Electric Mobility Is Expanding Rapidly

Annual electric vehicle registrations increased from approximately **2,000 vehicles in FY 2014–15** to **1.968 million vehicles in FY 2024–25**.

This reflects a substantial expansion of electric mobility within India's transportation sector.

### Electrification and Conventional Fuel Demand Coexist

Between FY 2022–23 and FY 2024–25, India experienced simultaneous increases in:

- Electric vehicle registrations.
- Petrol consumption.
- Diesel consumption.
- Real GDP.

The observed trends indicate that increasing EV adoption has not yet been accompanied by an absolute decline in national petrol or diesel consumption during the study period.

This does not establish that electric vehicles have no fuel-saving effect. Aggregate demand may continue growing because of economic expansion and other factors.

### Economic Relationships Require Careful Interpretation

Statistical associations between energy consumption, EV adoption and economic indicators vary depending on the data transformation and observation period.

Correlation sensitivity analysis demonstrates why long-term co-movement should not automatically be interpreted as evidence of causality.

### Future Electric Mobility Scenarios

Using FY 2024–25 EV registrations as the baseline, the study explores three hypothetical annual growth scenarios.

| Scenario | Annual Growth Assumption | FY 2035–36 Annual Registrations |
| :--- | ---: | ---: |
| Low growth | 5% | 33.66 lakh |
| Moderate growth | 10% | 56.15 lakh |
| High growth | 15% | 91.56 lakh |

*One lakh equals 100,000.*

> [!NOTE]
> These scenarios illustrate possible registration trajectories under fixed growth assumptions. They are conditional projections, not predictive forecasts or official government targets.

---

## Research Methodology

The research follows a structured workflow designed to support transparent, consistent and reproducible analysis.

**Workflow:** Data collection → cleaning and validation → financial-year alignment → integration → objective-wise analysis → sensitivity checks and scenarios → visualisation and interpretation.

<details>
<summary>View methodology flowchart</summary>

```mermaid
flowchart TD
    A["Secondary Data Collection"] --> B["Data Cleaning and Validation"]
    B --> C["Financial Year Alignment"]
    C --> D["Data Integration and Transformation"]

    D --> E["Petroleum and Economic Growth"]
    D --> F["Vehicle Registrations and Fuel Transition"]
    D --> G["EV Adoption and Economic Indicators"]

    E --> H["Statistical Analysis"]
    F --> H
    G --> H

    H --> I["Correlation and Sensitivity Analysis"]
    H --> J["Conditional Growth Scenarios"]

    I --> K["Data Visualisation"]
    J --> K

    K --> L["Research Findings and Interpretation"]
```

</details>

### Analytical Techniques

| Technique | Application |
| :--- | :--- |
| Exploratory Data Analysis (EDA) | Identify historical patterns and data characteristics |
| Descriptive statistics | Summarise economic and transportation indicators |
| Time-series analysis | Examine changes across financial years |
| Year-on-year growth analysis | Compare annual changes in key variables |
| Base-year indexing | Compare variables with different measurement units |
| Pearson correlation | Examine statistical relationships |
| Sensitivity analysis | Evaluate relationships across transformations and sample periods |
| Compound growth modelling | Construct hypothetical EV adoption scenarios |
| Data visualisation | Communicate trends and empirical findings |

Additional exploratory econometric and machine-learning implementations are available in the repository for educational and research purposes. They are distinct from the primary descriptive findings.

---

## Data Sources

The project uses secondary aggregate datasets obtained from government institutions and international statistical databases.

| Official source | Research application |
| :--- | :--- |
| [PPAC](https://ppac.gov.in/) | Historical petrol and diesel consumption |
| [MoRTH](https://morth.nic.in/) | Transportation and vehicle statistics |
| [VAHAN](https://vahan.parivahan.gov.in/vahan4dashboard/) | Vehicle registrations by fuel type |
| [MHI](https://heavyindustries.gov.in/) | Electric vehicle registration statistics |
| [PIB](https://pib.gov.in/) | Official government statistical releases |
| [World Bank Open Data](https://data.worldbank.org/) | GDP and per-capita income indicators |

### Economic Indicators

The macroeconomic analysis incorporates selected World Development Indicators, including:

| Economic indicator | World Bank series |
| :--- | :--- |
| Real GDP — constant 2015 US dollars | [NY.GDP.MKTP.KD](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD?locations=IN) |
| Annual GDP growth | [NY.GDP.MKTP.KD.ZG](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=IN) |
| GNI per capita — current local currency | [NY.GNP.PCAP.CN](https://data.worldbank.org/indicator/NY.GNP.PCAP.CN?locations=IN) |

Nominal GNI per capita is used as a proxy for per-capita income.

### Accessing the Data

- [Browse research datasets](Datasets/)
- [Read dataset definitions and source notes](Datasets/Paper_Graph_Source_Notes.txt)
- [Explore processed analytical outputs](Output/)

The supplied datasets represent historical source snapshots. Users requiring the latest observations should consult the original data providers.

---

## Applications

This repository can support academic and independent work in several areas:

| Domain | Potential application |
| :--- | :--- |
| Energy economics | Historical petroleum demand analysis |
| Transportation economics | Vehicle registration and mobility trends |
| Sustainable development | Understanding energy transition patterns |
| Data science | Exploratory analysis and statistical visualisation |
| Economic research | Relationships between economic growth and energy demand |
| Public policy | Evidence-informed discussion of sustainable transportation |
| Academic education | Applied Python, statistics and research methodology |
| Scenario analysis | Exploring alternative electric mobility growth assumptions |

The notebooks may be used as reference implementations when developing related analytical projects, subject to applicable reuse permissions.

---

## Technology Stack

| Category | Tools & libraries |
| :--- | :--- |
| Programming language | Python 3.15 |
| Interactive computing | Jupyter Notebook |
| Data manipulation | Pandas, NumPy |
| Statistical computing | SciPy, Statsmodels |
| Data visualisation | Matplotlib, Seaborn |
| Exploratory machine learning | Scikit-learn |
| Optional model explainability | SHAP |
| Spreadsheet processing | OpenPyXL |
| Academic documentation | LaTeX, Overleaf |
| Version control | Git, GitHub |

---

## Repository Structure

```text
Project root/
│
├── Code/
│   ├── objective_01/
│   ├── objective_02/
│   └── objective_03/
│
├── Datasets/
│
├── Output/
│   ├── objective_01/
│   ├── objective_02/
│   ├── objective_03/
│   └── Paper_Figures/
│
├── Insights/
│
├── README_Code_and_Outputs.md
├── CELL_REPLACEMENT_GUIDE.md
├── Research_Objectives_Methodology_and_Graph_Insights.docx
├── requirements.txt
├── SETUP_WINDOWS.bat
├── LICENSE
├── CITATION.cff
└── README.md
```

### Explore the Repository

| Resource | Description |
| :--- | :--- |
| [`Code/`](Code/) | Python implementations and Jupyter notebooks |
| [`Datasets/`](Datasets/) | Research datasets and source documentation |
| [`Output/`](Output/) | Generated visualisations, tables and analytical results |
| [`Insights/`](Insights/) | Research interpretations and analytical observations |
| [`Technical Documentation`](README_Code_and_Outputs.md) | Detailed methodology and implementation guide |

Some exploratory outputs and supporting documents may use earlier data definitions or analytical assumptions. Consult the source notes before comparing results across different notebooks.

---

## Getting Started

The repository can be explored directly on GitHub or executed locally using Jupyter Notebook in a web browser.

Visual Studio Code is not required.

### Prerequisites

- Python 3.15
- Git, or a downloaded copy of the repository
- Internet connection for initial dependency installation
- A modern web browser

### Step 1 — Download the Repository

Clone the repository using Git:

```bash
git clone https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation.git
```

Navigate to the project directory:

```bash
cd India-EV-Adoption-and-Economic-Transformation
```

Alternatively, select **Code → Download ZIP** on GitHub and extract the complete repository.

> Windows users should use a short extraction path, such as `C:\EVResearch`, to avoid potential file-path length limitations.

<details>
<summary><strong>Windows automated setup (optional)</strong></summary>

```powershell
.\SETUP_WINDOWS.bat
```

Alternatively, follow the manual setup below.

</details>

### Step 2 — Create a Virtual Environment

**Windows PowerShell**

```powershell
py -3.15 -m venv .venv315
```

**Linux or macOS**

```bash
python3.15 -m venv .venv315
```

### Step 3 — Activate the Environment

**Windows PowerShell**

```powershell
.\.venv315\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
source .venv315/bin/activate
```

### Step 4 — Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip install notebook ipykernel
```

Verify the installed environment:

```bash
python --version
python -m pip check
```

The project targets Python 3.15. Compatible package availability may vary depending on the operating system and processor architecture.

### Step 5 — Register the Jupyter Kernel

```bash
python -m ipykernel install --user --name india-ev-315 --display-name "Python 3.15 - India EV Research"
```

### Step 6 — Launch Jupyter Notebook

```bash
python -m notebook
```

Jupyter Notebook will open in your default web browser.

Select the **Python 3.15 - India EV Research** kernel before running the notebooks.

---

## Exploring the Research

The notebooks are organised into three research objectives.

| Module | Focus |
| :--- | :--- |
| [Objective 1 | Petroleum and Economic Growth](Code/objective_01/) — Historical fuel consumption, economic relationships and growth analysis |
| [Objective 2 | Vehicle Registrations and Fuel Transition](Code/objective_02/) — Fuel-wise vehicle registration patterns and transportation demand |
| [Objective 3 | EV Adoption and Economic Transformation](Code/objective_03/) — Electric mobility trends, economic indicators and future scenarios |

### Recommended Workflow

1. Review the dataset documentation.
2. Select a research objective.
3. Open the corresponding Jupyter notebooks.
4. Execute the notebooks in numerical order.
5. Review the generated statistical tables and visualisations.
6. Explore the interpretation notes in the `Insights/` directory.

Users interested only in the research results can browse the [generated outputs](Output/) without installing Python or executing the notebooks.

---

## Reproducibility

The project is designed to support reproducible academic analysis through:

- Historical source datasets and documented definitions.
- Executable Jupyter notebooks.
- Financial-year alignment and consistent annual aggregation.
- Explicit statistical transformations and growth assumptions.
- Saved analytical tables and visualisations.
- Documented Python dependencies.
- Transparent interpretation of statistical relationships.

The main research visualisations can be regenerated directly from the relevant notebook cells.

Additional implementation details are available in the [technical documentation](README_Code_and_Outputs.md).

Re-executing notebooks may overwrite existing generated outputs. Create a separate working copy if you intend to modify the analytical implementation.

---

## Research Limitations

Responsible interpretation of the results requires consideration of the following limitations:

- Statistical associations do not establish causal relationships.
- The fuel-type vehicle registration extract has unconfirmed geographical and vehicle-category filters and should not be interpreted as a complete nationwide census.
- Annual EV registrations represent registration flows, not cumulative active vehicle stock.
- Nominal GNI per capita is used as a proxy for per-capita income.
- The petroleum consumption unit conversion is based on reconciliation with published PPAC totals.
- The available EV time series limits the reliability of complex predictive models.
- Future scenarios depend on fixed annual growth assumptions and should not be interpreted as forecasts.
- Historical data snapshots may differ from subsequently revised official statistics.
- Optional exploratory econometric and explainability analyses may be skipped when data or dependency requirements are not satisfied.

> [!IMPORTANT]
> The findings should be interpreted within the documented data coverage and methodological scope.

---

## Sustainable Development Relevance

The research addresses themes associated with the United Nations Sustainable Development Goals.

| Goal | Research relevance |
| :--- | :--- |
| SDG 7 | Affordable and Clean Energy — Alternative energy sources and transportation fuels |
| SDG 8 | Decent Work and Economic Growth — Economic development and mobility demand |
| SDG 9 | Industry, Innovation and Infrastructure — Electric mobility and technological transformation |
| SDG 11 | Sustainable Cities and Communities — Sustainable transportation systems |
| SDG 13 | Climate Action — Transition towards lower-carbon mobility |

Learn more about the [United Nations Sustainable Development Goals](https://sdgs.un.org/goals).

The research examines trends relevant to these goals but does not directly quantify emissions reductions or SDG achievement.

---

## Research Team

| Author | Institutional affiliation |
| :--- | :--- |
| **Ankita Kabiraj** | Bhawanipur Global Campus |
| **Snehashis Dalui** | Bhawanipur Global Campus |
| **Madhurima Paul** | Shoolini University, Himachal Pradesh |

Ankita Kabiraj and Snehashis Dalui contributed equally to this research. Madhurima Paul contributed to methodology and visualisation.

**Corresponding Author:** Madhurima Paul

---

## Citation

If you use this repository, its analytical implementation or research findings in your academic work, please acknowledge the research team and the original data providers.

**Suggested reference**

> Kabiraj, A., Dalui, S., & Paul, M. (n.d.). *India EV Adoption and Economic Transformation* [Research repository]. GitHub.

[Access the research repository](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation)

For citation managers, use the [citation metadata (CITATION.cff)](CITATION.cff). GitHub also provides a **Cite this repository** option on supported interfaces, with APA and BibTeX formats.

This citation refers to the research repository and does not imply journal publication or peer-reviewed acceptance.

---

## Data and Code Availability

The analytical code, supporting datasets, statistical outputs and research documentation are maintained within this repository.

Original data providers retain their respective ownership and applicable usage rights.

Users are encouraged to consult the official sources when extending the analysis, obtaining updated observations or developing related research.

---

## Research Ethics and Transparency

- **Funding:** No external funding was received for this research.
- **Competing interests:** The authors declare no competing interests.
- **Data privacy:** The study uses secondary aggregate datasets.
- **Human and animal participation:** The research does not involve human participants, identifiable personal information or animal experiments.

---

## Contributing

Constructive academic feedback and technical suggestions are welcome.

Potential contributions include:

- Identifying data inconsistencies.
- Reporting implementation errors.
- Suggesting additional official data sources.
- Improving analytical reproducibility.
- Proposing alternative statistical methodologies.
- Improving documentation and accessibility.

Please provide relevant evidence, source references or reproducible examples when reporting an issue.

[Report an Issue](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation/issues)

---

## License

Copyright © 2026 Ankita Kabiraj, Snehashis Dalui, and Madhurima Paul.

| Material | Terms of reuse |
| :--- | :--- |
| Source code | Original Python code and notebook code cells are licensed under the [MIT License](LICENSE). Use, modification and redistribution, including commercial use, are permitted subject to the licence conditions. |
| Research content | Original author-owned documentation, explanatory text and visualisations are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), unless otherwise indicated. Give appropriate credit, link to the licence and indicate changes. |
| Third-party data and materials | External datasets, third-party content and any underlying data in visualisations remain subject to their original terms. Neither licence grants rights over materials the authors do not own or control. |
| Research manuscript | Excluded from these general licences unless explicitly stated otherwise; applicable author, institutional and publisher agreements govern reuse. |

Please cite the research team and original data providers when using this work in academic research. The software is provided without warranty under the MIT License.

---

## Acknowledgements

The authors gratefully acknowledge Bhawanipur Global Campus and the supervising faculty for their academic guidance and constructive feedback.

We also acknowledge the government institutions and international organisations responsible for maintaining the statistical resources that made this research possible.

---

## Contact

For research-related questions, methodological discussions, technical feedback or potential academic collaboration, please use the repository's GitHub Issues section.

- [Research Repository](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation)
- [Questions and Feedback](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation/issues)

---

<div align="center">
  <h3>Understanding India’s Mobility Transition Through Data</h3>
  <p><strong>Research · Reproducibility · Innovation · Sustainability</strong></p>
</div>


If you find this repository useful for your research or learning, consider giving it a star.

[![GitHub Stars](https://img.shields.io/github/stars/theSnehashis/India-EV-Adoption-and-Economic-Transformation?style=social)](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation)
[![GitHub Forks](https://img.shields.io/github/forks/theSnehashis/India-EV-Adoption-and-Economic-Transformation?style=social)](https://github.com/theSnehashis/India-EV-Adoption-and-Economic-Transformation/fork)

