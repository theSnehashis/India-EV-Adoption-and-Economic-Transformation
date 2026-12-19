from pathlib import Path
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_ROOT = ROOT / "Output"
OUTPUT = ROOT / "Research_Objectives_Methodology_and_Graph_Insights.docx"
FONT = "Times New Roman"

OBJECTIVE_DIRS = {
    "Objective_01": "objective_01",
    "Objective_02": "objective_02",
    "Objective_03": "objective_03",
}

OBJECTIVES = {
    "Objective_01": (
        "Objective 1: Petroleum Consumption and Economic Growth",
        "To examine the historical trends and changing patterns of petrol and diesel "
        "consumption in India and analyse their relationship with Gross Domestic Product "
        "(GDP) and selected macroeconomic indicators.",
    ),
    "Objective_02": (
        "Objective 2: Vehicle Registrations and Fuel Transition",
        "To analyse the historical trends and changing patterns of vehicle registrations "
        "across different fuel types, particularly petrol, diesel and electric vehicles, "
        "and examine their relationship with petroleum consumption and India's transition "
        "towards sustainable mobility.",
    ),
    "Objective_03": (
        "Objective 3: EV Adoption and Economic Transformation",
        "To examine the relationship between electric vehicle adoption, Gross Domestic "
        "Product (GDP) and Per Capita Income (PCI) in India, and assess the interconnected "
        "trends in EV adoption, petrol and diesel consumption, and economic growth from "
        "2022 onwards to evaluate their implications for sustainable mobility, energy "
        "transition and economic transformation.",
    ),
}

METHODOLOGY = [
    (
        "Research design",
        "The workspace uses secondary data and quantitative descriptive analysis. "
        "It combines historical time-series plots, annual growth calculations, fuel-share "
        "comparisons, scatter plots, correlations, stationarity tests, exploratory "
        "econometric and machine-learning exercises, and transparent scenario sensitivities. "
        "The analyses describe observed series and do not establish causality.",
    ),
    (
        "Objective 1 methods",
        "National monthly PPAC Motor Spirit (MS, standardised as petrol) and High Speed "
        "Diesel (HSD, standardised as diesel) data cover April 1998 to March 2025 and are "
        "reported in thousand metric tonnes. Calendar-year totals are formed by summing "
        "monthly observations; partial first or last years must not be treated as full years. "
        "economic comparisons use a World Bank GDP series (current US dollars, 1998–2024) "
        "alongside annual USD/INR averages, a fuel-related WPI proxy, and dated retail-price "
        "observations where available. "
        "Pearson and Spearman correlations, ADF and KPSS tests, and ARDL/ECM readiness "
        "checks are included in the notebooks. The stationarity tests and ARDL/ECM "
        "readiness assessment remain based on their original local-source samples and "
        "were not rerun on the supplemental World Bank GDP series. The ARDL/ECM models were not estimated "
        "because the available complete annual sample was insufficient for the planned "
        "specifications.",
    ),
    (
        "Objective 2 methods",
        "The supplied national fuel-registration table is aggregated by year and fuel "
        "category to compare petrol, diesel, electric, CNG and hybrid registrations, "
        "calculate annual growth and registration shares, and align vehicle registrations "
        "with petroleum-consumption series for overlapping years. EV sales/registration "
        "tables are treated separately from the all-fuel registration source to avoid "
        "double counting. Selected state and West Bengal charts are supplementary and "
        "are not represented as national fuel results.",
    ),
    (
        "Objective 3 methods",
        "Annual EV_Sales_Quantity observations are aggregated for adoption trends. The "
        "updated comparisons use World Bank real GDP (constant 2015 US dollars) and GNI "
        "per capita (current INR) as the available national per-capita-income measure "
        "through 2024. GNI per capita is a transparent PCI proxy and is not identical to "
        "India's official per-capita Net National Income. Post-2022 petroleum comparisons "
        "use the overlapping annual fuel-consumption observations and display all series "
        "as indices based at 2022=100. The refreshed descriptive graphs use these "
        "supplemental indicators; the original OLS/ML outputs have not been refit and "
        "retain their shorter 2014–2021 local-data sample. The economic-factor notebook "
        "reports descriptive associations; the econometric/ML notebook includes OLS "
        "associations and expanding-window one-step-ahead predictions evaluated using "
        "MAE, RMSE and R-squared on a very small test sample. Feature importance and "
        "SHAP outputs are exploratory. Scenario and impact charts apply explicit growth "
        "and vehicle-use assumptions; they are sensitivities, not official forecasts or "
        "measured fuel savings.",
    ),
]

LIMITATIONS = [
    "The post-2022 World Bank extension supplies calendar-year real GDP and GNI per capita "
    "through 2024. GNI per capita (current INR) is used as the available national PCI "
    "measure, but it is not identical to official Indian per-capita NNI; this definition "
    "must be retained when interpreting or citing results.",
    "The EV source field is named EV_Sales_Quantity. Its source methodology should be "
    "confirmed before describing every observation as a registration or sale.",
    "Several fuel-registration series show sharp endpoint changes, especially in 2023 "
    "and 2024. The workspace notes these as possible source-coverage or completeness "
    "issues; they are not treated as verified market collapses.",
    "WPI fuel is a commodity-price proxy, not retail fuel prices or CPI inflation. "
    "Retail fuel prices are location-specific and cover a shorter period than consumption.",
    "Pearson/Spearman correlations are descriptive. Shared trends, short overlap and "
    "non-stationary levels can produce misleading associations; correlation is not causation.",
    "The existing OLS and machine-learning model outputs were not refit after adding the "
    "World Bank snapshot; they retain the original short 2014–2021 data and four-year "
    "expanding-window test. Do not treat those model outputs as results from the extended dataset.",
    "The post-2022 integrated comparison has only three common calendar years (2022–2024). "
    "The EV source total for 2024 is 143,182, sharply below 2023, and may be incomplete; "
    "the graph flags this endpoint rather than treating it as a confirmed market decline.",
    "The separate Fig. 7 compares complete-year petrol, diesel and electric registrations "
    "from 2014 through 2022. The supplied monthly table has only January-July observations "
    "for 2023, so that partial year is excluded. Its EV panel overlays observed registrations "
    "with an illustrative 20% annual-growth scenario from the 2022 baseline through 2035; "
    "the panels use separate vertical scales. This is not a validated forecast, and annual "
    "registrations are flows rather than active-fleet stock.",
]

WORLD_BANK_INDICATORS = [
    (
        "GDP, current US dollars, NY.GDP.MKTP.CD",
        "https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.CD?date=1960:2024&format=json&per_page=1000",
    ),
    (
        "GDP, constant 2015 US dollars, NY.GDP.MKTP.KD",
        "https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.KD?date=1960:2024&format=json&per_page=1000",
    ),
    (
        "GDP growth, annual percent, NY.GDP.MKTP.KD.ZG",
        "https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.KD.ZG?date=1960:2024&format=json&per_page=1000",
    ),
    (
        "GNI per capita, current local currency (INR), NY.GNP.PCAP.CN",
        "https://api.worldbank.org/v2/country/IND/indicator/NY.GNP.PCAP.CN?date=1960:2024&format=json&per_page=1000",
    ),
]

EXTRA_INSIGHTS = {
    "04_annual_petrol_diesel_growth.png":
        "The annual growth series shows the pandemic-period contraction around 2020 and "
        "subsequent recovery. Petrol and diesel do not move by identical percentages; "
        "growth rates should be interpreted with the partial-year endpoints excluded.",
    "04_petrol_vs_diesel_vs_ev_registrations.png":
        "Petrol registrations remain far larger than diesel and electric registrations "
        "over the displayed period. Electric registrations rise substantially from a small "
        "base, but the latest-year changes are sensitive to source coverage.",
    "05_historical_per_capita_income.png":
        "The supplied annual PCI series rises overall from 2014 through 2021, with a "
        "decline in 2020 and recovery in 2021. No later PCI observations are present in "
        "the merged source used for this analysis.",
    "05_petrol_diesel_ev_cng_hybrid_registrations.png":
        "The logarithmic vertical scale makes the smaller EV, CNG and hybrid series visible "
        "alongside much larger petrol counts. Petrol dominates registrations; electric "
        "counts rise from a low base. The 2023 endpoint requires a source-completeness check.",
    "06_ev_adoption_vs_gdp_vs_per_capita_income.png":
        "Indexed series compare EV registrations/sales, real GDP and GNI per capita across "
        "2014–2024. The 2024 EV endpoint is unusually low and may be incomplete. Indexing "
        "compares relative changes, not original units, and does not establish causality.",
    "06_petrol_vs_diesel_vs_gdp.png":
        "Petrol, diesel and World Bank current-USD GDP are indexed to 1998=100 and shown "
        "through 2024. They generally rise over the period with a 2020 interruption. "
        "The common trend is descriptive, not evidence that GDP caused fuel consumption.",
    "08_conventional_vs_ev_registrations.png":
        "Petrol-plus-diesel registrations remain substantially higher than electric "
        "registrations in absolute counts. The EV series grows rapidly from a small base; "
        "this comparison alone does not demonstrate replacement of conventional vehicles.",
    "09_ev_vs_gdp_vs_per_capita_income_from_2022.png":
        "The chart compares EV adoption, real GDP and GNI per capita from 2022–2024 as "
        "indices (2022=100). Only three years overlap, and the 2024 EV endpoint may be "
        "incomplete. GNI per capita is the explicitly documented PCI proxy.",
    "09_petroleum_consumption_vs_retail_fuel_prices.png":
        "The chart juxtaposes national petrol/diesel consumption with annual averages of "
        "dated retail prices across the included cities. Price coverage is shorter and "
        "geographically different from the national consumption series; the visual does "
        "not estimate price elasticity.",
    "10_petrol_vs_diesel_vs_ev_vs_gdp_from_2022.png":
        "Petrol and diesel consumption, EV registrations/sales, and real GDP are indexed "
        "to 2022=100 for the three overlapping years 2022–2024. Real GDP is from the "
        "World Bank constant-2015-US-dollar series. The 2024 EV value may be incomplete.",
    "10_petroleum_consumption_vs_inflation_proxy.png":
        "The chart compares consumption with the supplied fuel-related WPI proxy over their "
        "short overlap. WPI is not CPI inflation or a direct retail petrol/diesel price, "
        "and the limited overlap supports only cautious descriptive interpretation.",
    "11_ev_adoption_economic_correlation_heatmap.png":
        "The heatmap summarises pairwise correlations among EV adoption, real GDP and GNI "
        "per capita for 2014–2023 (10 observations), excluding the questionable 2024 EV "
        "endpoint. The series are trending and the results are descriptive, not causal.",
    "07_ev_adoption_vs_gdp.png":
        "This scatter uses 2014–2023 EV observations and World Bank real GDP (constant "
        "2015 US dollars). The sample is short and both series trend over time; the "
        "relationship is descriptive, not causal.",
    "08_ev_adoption_vs_per_capita_income.png":
        "This scatter uses 2014–2023 EV observations and World Bank GNI per capita in "
        "current INR as the documented PCI proxy. The short, trending sample and nominal "
        "income measure limit interpretation; the association is not causal.",
    "05_historical_per_capita_income.png":
        "The graph shows World Bank GNI per capita in current INR from 2014–2024, used as "
        "the national per-capita-income measure for the extension. It is not identical to "
        "official Indian per-capita NNI and is not adjusted for inflation.",
    "12_india_real_gdp_growth_2022_2024.png":
        "The graph shows World Bank annual real GDP growth rates for 2022–2024. It provides "
        "the economic-growth context for the post-2022 comparison; it does not identify "
        "the effect of EV adoption on GDP.",
    "12_actual_vs_predicted_ev_adoption.png":
        "Predictions are shown for four expanding-window one-step-ahead test years (2018–2021). "
        "The small test set and errors visible in the plot do not support treating these "
        "models as reliable long-range forecasts.",
    "12_monthly_seasonal_patterns.png":
        "The plot shows average consumption by calendar month across the available monthly "
        "record. It describes within-year monthly variation; it is not a formal seasonal "
        "decomposition or a causal explanation of seasonality.",
    "12_vehicle_registration_petroleum_correlation_heatmap.png":
        "The heatmap is based on the overlapping annual vehicle-registration and "
        "petroleum-consumption dataset, with only ten years (2014–2023). Shared time trends "
        "and the abrupt 2023 registration change can materially influence correlations.",
    "13_ml_model_performance_comparison.png":
        "In the saved four-observation test, ExtraTrees has the lowest reported MAE "
        "(about 71,205) and RMSE (about 91,280) among the three models, but all reported "
        "log-scale R-squared values are negative. This is a very small exploratory comparison.",
    "13_petroleum_economic_correlation_heatmap.png":
        "The heatmap displays pairwise correlations among consumption, GDP, USD/INR and "
        "the WPI fuel proxy using available overlaps. Missing values mean the underlying "
        "pairwise sample sizes differ; strong level correlations may reflect common trends.",
    "14_feature_importance_of_ev_adoption_factors.png":
        "The saved exploratory model assigns approximately 53.5% importance to GDP and "
        "46.5% to PCI. With only eight annual observations, these are model-specific "
        "importance scores, not causal effects or stable rankings.",
    "14_shap_feature_importance.png":
        "This is the optional SHAP summary generated for the fitted tree model. It describes "
        "model-attributed contributions for the fitted sample; the small annual dataset "
        "limits stability and does not support causal interpretation.",
    "16_future_petrol_demand_by_ev_scenario.png":
        "The series shows scenario-based petrol litres displaced, not observed or absolute "
        "future petrol demand. Values depend on the EV scenario and fixed vehicle-use, "
        "efficiency and displacement assumptions documented in the economic-impact notebook.",
    "17_future_diesel_demand_by_ev_scenario.png":
        "The series shows scenario-based diesel litres displaced, not observed or absolute "
        "future diesel demand. Values depend on the EV scenario and fixed vehicle-use, "
        "efficiency and displacement assumptions documented in the economic-impact notebook.",
    "17_registrations_vs_road_freight_tonne_km_billion.png":
        "The figure compares annual registration measures with reported road freight "
        "activity over the overlapping years. Registration counts measure additions, not "
        "vehicle use; the plotted association is descriptive and does not establish demand causation.",
    "17_registrations_vs_road_passenger_km_billion.png":
        "The figure compares annual registration measures with reported road passenger "
        "activity over the overlapping years. Registration counts are not passenger-kilometres "
        "or a direct measure of vehicle use; interpret the co-movement descriptively.",
    "Fig_7_Petrol_Diesel_History_and_EV_Forecast_2022_2035.png":
        "Complete-year petrol, diesel and electric vehicle registrations are shown for "
        "2014-2022, the available complete calendar years in the supplied monthly fuel-type "
        "registration table. January-July 2023 is excluded as a partial year. Three aligned "
        "panels use separate vertical scales to keep each fuel trajectory legible. The EV "
        "panel overlays observed registrations with an illustrative scenario that compounds "
        "the 2022 baseline of 1,024,796 at 20% per year to about 10.96 million annual "
        "registrations in 2035. The scenario is not validated; registrations are annual "
        "flows, not active-fleet stock.",
    "output_petrol_gdp_time_series.png":
        "Annual petrol consumption and GDP are plotted on separate y-axes for their "
        "overlapping years. The axes retain different units and scales, so visible "
        "co-movement is descriptive and does not establish that GDP drives petrol use.",
    "output_diesel_gdp_time_series.png":
        "Annual diesel consumption and GDP are plotted on separate y-axes for their "
        "overlapping years. The axes retain different units and scales, so visible "
        "co-movement is descriptive and does not establish that GDP drives diesel use.",
    "output_petrol_wpi_fuel_time_series.png":
        "Annual petrol consumption is compared with the fuel-related WPI proxy on a "
        "separate axis over the available overlap. WPI is not CPI inflation or a retail "
        "petrol price, and the time-series comparison is not a price-elasticity estimate.",
    "output_diesel_wpi_fuel_time_series.png":
        "Annual diesel consumption is compared with the fuel-related WPI proxy on a "
        "separate axis over the available overlap. WPI is not CPI inflation or a retail "
        "diesel price, and the time-series comparison is not a price-elasticity estimate.",
    "output_petrol_USD_INR_time_series.png":
        "Annual petrol consumption and the average USD/INR exchange rate are plotted on "
        "separate y-axes for overlapping years. Their distinct units and the time trend "
        "make this descriptive co-movement, not evidence of an exchange-rate effect.",
    "output_diesel_USD_INR_time_series.png":
        "Annual diesel consumption and the average USD/INR exchange rate are plotted on "
        "separate y-axes for overlapping years. Their distinct units and the time trend "
        "make this descriptive co-movement, not evidence of an exchange-rate effect.",
    "17_composite_vehicle_petroleum_bar_graph.png":
        "The chart separately indexes petrol, diesel, EV, CNG and hybrid registrations "
        "and petrol/diesel consumption to the 2014 base (=100). It compares relative "
        "changes only; unlike units are not directly comparable and the graph does not "
        "show that one category replaces another.",
    "17_composite_vehicle_registration_bar_chart.png":
        "Annual registration counts are grouped by petrol, diesel, EV, CNG and hybrid "
        "categories for direct comparison. Petrol remains much larger in absolute count; "
        "the latest-year endpoint should be interpreted with the source-completeness caveat.",
    "17_registration_vs_road_freight_tonne_km_billion_trend.png":
        "Annual registration measures are joined to published road-freight activity for "
        "overlapping complete years and plotted as time trends. Registrations are vehicle "
        "additions, while tonne-kilometres measure freight activity; co-movement is descriptive.",
    "17_registration_vs_road_passenger_km_billion_trend.png":
        "Annual registration measures are joined to published road-passenger activity for "
        "overlapping complete years and plotted as time trends. Registrations are vehicle "
        "additions, not passenger-kilometres or a direct measure of vehicle use.",
    "06A_ev_registrations_vs_gdp_indexed.png":
        "Annual EV observations and GDP are indexed separately to a base value of 100 and "
        "compared over their available overlap. Indexing shows relative movement rather "
        "than original units; the association is descriptive, not causal.",
    "06B_ev_registrations_vs_per_capita_income_indexed.png":
        "Annual EV observations and per-capita income are indexed separately to a base "
        "value of 100 and compared over their available overlap. Indexing shows relative "
        "movement rather than original units; the association is descriptive, not causal.",
    "11A_state_wise_operational_charging_stations.png":
        "Operational charging-station counts are grouped by state and displayed as bars. "
        "The graph describes reported infrastructure counts, not charger utilization or "
        "the adequacy of charging access.",
    "11B_state_wise_ev_sales.png":
        "EV_Sales_Quantity is summed by state and the totals are ordered for a horizontal "
        "bar comparison. The source field is retained as named; its exact sales-versus-"
        "registration meaning should be confirmed before interpretation.",
    "18_petrol_diesel_history_ev_forecast_2022_2035.png":
        "Complete-year petrol, diesel and electric vehicle registrations are shown for "
        "2014-2022; January-July 2023 is excluded as partial. Three panels use separate "
        "vertical scales. The EV panel overlays observed registrations with an illustrative "
        "20% annual-growth scenario from the 2022 baseline through 2035. This is not a "
        "validated forecast, and registrations are annual flows rather than active-fleet stock.",
}


def insight_index(objective: str) -> dict[str, str]:
    path = ROOT / "Insights_Text" / f"{objective.replace('_', '_')}_Insights.txt"
    if not path.exists():
        return {}
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    result: dict[str, str] = {}
    for index, line in enumerate(lines):
        if not line.startswith("Saved figure") or index + 1 >= len(lines):
            continue
        following = lines[index + 1]
        if not following.startswith("Insight:"):
            continue
        text = following.split("Insight:", 1)[1].strip()
        for filename in re.findall(r"([^/\\()\s]+\.png)", line):
            result[filename] = text
    return result


def source_index() -> dict[tuple[str, str], str]:
    manifest = OUTPUT_ROOT / "Graph_Manifest.txt"
    result: dict[tuple[str, str], str] = {}
    if not manifest.exists():
        return result
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        match = re.match(
            r"([^<]+\.png) <- Output\\(objective_0[123])\\.*\\([^\\]+\.png)$",
            line,
        )
        if match:
            target_name = match.group(1).strip()
            objective = "Objective_0" + match.group(2)[-1:]
            result[(objective, target_name)] = "Output\\" + line.split("<- Output\\", 1)[1]
    return result


def set_run_font(run, size: float | None = None, bold: bool | None = None) -> None:
    run.font.name = FONT
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    properties = run._element.get_or_add_rPr()
    fonts = properties.rFonts
    if fonts is None:
        from docx.oxml import OxmlElement

        fonts = OxmlElement("w:rFonts")
        properties.insert(0, fonts)
    for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(f"{{http://schemas.openxmlformats.org/wordprocessingml/2006/main}}{attribute}", FONT)


def title_from_filename(filename: str) -> str:
    title = Path(filename).stem
    title = re.sub(r"^Fig_\d+_", "", title)
    title = re.sub(r"^\d+_", "", title)
    title = title.replace("_", " ").replace(" vs ", " versus ")
    title = re.sub(r"\b(ev|gdp|pci|cng|wpi|usd|inr|ml|shap)\b",
                   lambda match: match.group(1).upper(), title, flags=re.I)
    return title[:1].upper() + title[1:]


def graph_methodology(filename: str, objective: str) -> str:
    name = filename.lower()
    if "heatmap" in name or "correlation" in name:
        method = (
            "Available numeric series are aligned by observation period, pairwise "
            "Pearson correlations are calculated, and coefficients are shown in a "
            "color-coded matrix."
        )
    elif "actual_vs_predicted" in name:
        method = (
            "Expanding-window, one-step-ahead predictions are plotted against observed "
            "values for the held-out test years."
        )
    elif "performance" in name:
        method = (
            "Model predictions are compared on the saved test sample using the reported "
            "error and fit metrics."
        )
    elif "shap" in name:
        method = (
            "SHAP contributions from the fitted tree model are summarized for the "
            "available analysis sample."
        )
    elif "feature_importance" in name:
        method = (
            "The fitted model's feature-importance scores are summarized as an "
            "exploratory description of that model."
        )
    elif name == "06_ev_adoption_vs_gdp_vs_per_capita_income.png":
        method = (
            "Annual EV adoption, GDP, and per-capita-income series are each indexed to "
            "their 2014 value (=100) and compared over the available overlap."
        )
    elif name == "18_petrol_diesel_history_ev_forecast_2022_2035.png":
        method = (
            "Complete-year registration series are plotted in separate panels through "
            "2022; the EV panel extends the 2022 baseline using the stated 20% annual "
            "growth scenario through 2035."
        )
    elif "scenario" in name or "forecast" in name:
        method = (
            "The saved baseline is extended using the graph's stated scenario assumptions; "
            "the resulting paths are sensitivities, not official forecasts."
        )
    elif "electricity_requirement" in name or "energy_cost" in name or "displacement" in name:
        method = (
            "Scenario adoption paths are converted to the displayed energy or "
            "displacement measure using the notebook's stated vehicle-use assumptions."
        )
    elif "time_series" in name:
        method = (
            "Fuel consumption and the named economic indicator are paired by year and "
            "plotted as separate-axis time series using only overlapping non-missing "
            "observations."
        )
    elif "growth" in name:
        method = (
            "Year-over-year percentage changes are calculated from consecutive annual "
            "observations and plotted by year."
        )
    elif "share" in name or "penetration" in name:
        method = (
            "Annual category counts are divided by the corresponding total to calculate "
            "the displayed registration share for each year."
        )
    elif "composite_vehicle_petroleum_bar_graph" in name:
        method = (
            "Each registration and consumption series is independently indexed to the "
            "2014 base (=100) and shown as grouped bars."
        )
    elif "indexed" in name or "from_2022" in name or "petrol_vs_diesel_vs_gdp" in name:
        method = (
            "Each included series is independently normalized to the stated base year "
            "(=100) and compared over its available common period."
        )
    elif "state_wise" in name or "state_comparison" in name:
        method = (
            "The reported measure is grouped by state and plotted to compare the "
            "state-level observations."
        )
    elif "road_freight" in name or "road_passenger" in name:
        method = (
            "Annual registration observations are joined to the published road-activity "
            "series by year; only overlapping complete years are plotted."
        )
    elif "seasonal" in name:
        method = (
            "Monthly observations are grouped by calendar month and averaged across the "
            "available record to compare within-year patterns."
        )
    elif "monthly" in name:
        method = (
            "The source's monthly observations are plotted in chronological order without "
            "annual aggregation."
        )
    elif "scatter" in name:
        method = (
            "Paired observations for the two named variables are plotted as points over "
            "their available overlap; any fitted line is descriptive."
        )
    elif "bar" in name or "category" in name:
        method = (
            "The source values are grouped by the labeled vehicle or fuel category and "
            "plotted using the years or category labels shown."
        )
    elif "vs" in name or "versus" in name or "comparison" in name:
        method = (
            "The named series are aligned on their shared observation periods and plotted "
            "for descriptive comparison using the units shown on the axes."
        )
    else:
        method = (
            "The source series are plotted using the periods, categories, and measurement "
            "units labeled in the saved figure."
        )

    objective_context = {
        "Objective_01": (
            "The figure uses the petroleum-consumption or economic source series named "
            "in its labels, retaining the supplied periods and units. "
        ),
        "Objective_02": (
            "The figure uses the registration, petroleum, or transport source series "
            "named in its labels, retaining the supplied periods and units. "
        ),
        "Objective_03": (
            "The figure uses the source series named in its labels, including annual "
            "EV_Sales_Quantity or economic indicators where applicable. "
        ),
    }
    return objective_context[objective] + method


def natural_key(path: Path):
    match = re.match(r"(\d+)", path.name)
    return (int(match.group(1)) if match else 999, path.name.lower())


def add_page_number(section) -> None:
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("Page ")
    set_run_font(run, 9)
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    paragraph._p.append(field)


def add_bullet(document: Document, text: str) -> None:
    paragraph = document.add_paragraph(style="List Bullet")
    run = paragraph.add_run(text)
    set_run_font(run, 11)


def apply_document_font(document: Document) -> None:
    containers = list(document.sections)
    for paragraph in document.paragraphs:
        for run in paragraph.runs:
            set_run_font(run)
    for section in containers:
        for container in (
            section.header,
            section.footer,
            section.first_page_header,
            section.first_page_footer,
            section.even_page_header,
            section.even_page_footer,
        ):
            for paragraph in container.paragraphs:
                for run in paragraph.runs:
                    set_run_font(run)


def build() -> None:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)
    add_page_number(section)

    for style_name in (
        "Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Heading 3",
        "Caption", "List Bullet", "Header", "Footer"
    ):
        style = doc.styles[style_name]
        style.font.name = FONT
        style._element.rPr.rFonts.set(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ascii", FONT
        )
        style._element.rPr.rFonts.set(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}hAnsi", FONT
        )
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Heading 1"].font.size = Pt(16)
    doc.styles["Heading 2"].font.size = Pt(13)
    doc.styles["Heading 3"].font.size = Pt(11)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(90)
    run = title.add_run(
        "Electric Vehicle Adoption and Economic Transformation in India: "
        "A Data-Driven Analysis of Sustainable Mobility, Energy Transition and Economic Growth"
    )
    set_run_font(run, 22, True)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("Research objectives, methodology, graph catalogue and insights")
    set_run_font(run, 15)

    note = doc.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    note.paragraph_format.space_before = Pt(20)
    set_run_font(note.add_run("Research objectives, methodology, graph catalogue and insights"), 10)
    doc.add_page_break()

    doc.add_heading("Research objectives", level=1)
    for heading, objective_text in OBJECTIVES.values():
        doc.add_heading(heading, level=2)
        paragraph = doc.add_paragraph(objective_text)
        for run in paragraph.runs:
            set_run_font(run, 11)

    doc.add_heading("Methodology", level=1)
    for heading, text in METHODOLOGY:
        doc.add_heading(heading, level=2)
        paragraph = doc.add_paragraph(text)
        for run in paragraph.runs:
            set_run_font(run, 11)

    doc.add_heading("Data interpretation and limitations", level=1)
    for limitation in LIMITATIONS:
        add_bullet(doc, limitation)

    doc.add_heading("Supplemental economic data source", level=1)
    paragraph = doc.add_paragraph(
        "World Bank World Development Indicators API, accessed 15 December 2026. "
        "The downloaded snapshot is stored in "
        "Datasets/Objective_03_EV_Adoption_and_Economic_Transformation/World_Bank_India_Economic_Indicators.csv. "
        "The indicator-specific source URLs are:"
    )
    for run in paragraph.runs:
        set_run_font(run, 10)
    for label, url in WORLD_BANK_INDICATORS:
        add_bullet(doc, f"{label}: {url}")

    graph_count = sum(
        len([
            p for p in (OUTPUT_ROOT / OBJECTIVE_DIRS[objective]).rglob("*.png")
            if ".ipynb_checkpoints" not in p.parts
        ])
        for objective in OBJECTIVES
    )
    doc.add_heading("Graph catalogue: methodology, image, and insights", level=1)
    paragraph = doc.add_paragraph(
        f"The catalogue includes all {graph_count} PNGs in Output/objective_01–03. "
        "Each figure is presented as methodology, image, then insight."
    )
    for run in paragraph.runs:
        set_run_font(run, 11)

    index = {objective: insight_index(objective) for objective in OBJECTIVES}
    figure_number = 0

    for objective, (objective_heading, _) in OBJECTIVES.items():
        doc.add_heading(objective_heading, level=1)
        image_dir = OUTPUT_ROOT / OBJECTIVE_DIRS[objective]
        images = sorted(
            (
                p for p in image_dir.rglob("*.png")
                if ".ipynb_checkpoints" not in p.parts
            ),
            key=natural_key,
        )

        for image in images:
            figure_number += 1
            doc.add_heading(
                f"Figure {figure_number}. {title_from_filename(image.name)}",
                level=2,
            )
            source_text = str(image.relative_to(ROOT))

            paragraph = doc.add_paragraph()
            run = paragraph.add_run("Methodology: ")
            set_run_font(run, 10, True)
            run = paragraph.add_run(graph_methodology(image.name, objective))
            set_run_font(run, 10)

            paragraph = doc.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.add_run().add_picture(str(image), width=Inches(6.25))

            insight = EXTRA_INSIGHTS.get(image.name)
            source_basename = Path(source_text.replace("\\", "/")).name
            if insight is None:
                insight = index[objective].get(source_basename)
            if insight is None:
                raise ValueError(f"No insight is available for {image}.")

            paragraph = doc.add_paragraph()
            run = paragraph.add_run("Insight: ")
            set_run_font(run, 10, True)
            run = paragraph.add_run(insight)
            set_run_font(run, 10)

            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.space_after = Pt(10)
            run = paragraph.add_run("Image file: ")
            set_run_font(run, 9, True)
            run = paragraph.add_run(source_text)
            set_run_font(run, 9)

            if image != images[-1]:
                doc.add_page_break()

    doc.core_properties.title = (
        "Electric Vehicle Adoption and Economic Transformation in India: A Data-Driven "
        "Analysis of Sustainable Mobility, Energy Transition and Economic Growth"
    )
    doc.core_properties.subject = (
        "Research objectives, methodology, data limitations, graph catalogue and insights"
    )
    doc.core_properties.author = "Prepared from the supplied EV_RESEARCH workspace"
    apply_document_font(doc)
    doc.save(OUTPUT)
    print(f"Saved {OUTPUT}")
    print(f"Embedded figures: {figure_number}")


if __name__ == "__main__":
    build()
