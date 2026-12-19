from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Datasets" / "Objective_03_EV_Adoption_and_Economic_Transformation"
OUTPUT = ROOT / "Output"
START_YEAR = 1960
END_YEAR = 2024
ACCESS_DATE = "2026-12-15"

INDICATORS = {
    "GDP_current_USD_billion": ("NY.GDP.MKTP.CD", 1_000_000_000),
    "GDP_real_2015_USD_billion": ("NY.GDP.MKTP.KD", 1_000_000_000),
    "GDP_real_growth_pct": ("NY.GDP.MKTP.KD.ZG", 1),
    "GNI_per_capita_current_INR": ("NY.GNP.PCAP.CN", 1),
}


def fetch_indicator(code: str) -> tuple[dict[int, float], str]:
    url = (
        f"https://api.worldbank.org/v2/country/IND/indicator/{code}"
        f"?date={START_YEAR}:{END_YEAR}&format=json&per_page=1000"
    )
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "EV-Research-Workspace/1.0"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = json.load(response)
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[1], list):
        raise RuntimeError(f"Unexpected World Bank response for indicator {code}.")
    values = {
        int(item["date"]): float(item["value"])
        for item in payload[1]
        if item.get("value") is not None
    }
    if not values:
        raise RuntimeError(f"World Bank returned no observations for indicator {code}.")
    return values, url


def load_world_bank_data() -> tuple[pd.DataFrame, dict[str, str]]:
    rows = []
    urls = {}
    series_by_year: dict[int, dict[str, float]] = {}
    for column, (code, divisor) in INDICATORS.items():
        series, url = fetch_indicator(code)
        urls[column] = url
        for year, value in series.items():
            series_by_year.setdefault(year, {})[column] = value / divisor
    for year, values in sorted(series_by_year.items()):
        row = {"Year": year}
        row.update(values)
        rows.append(row)
    frame = pd.DataFrame(rows)
    required = {2022, 2023, 2024}
    for column in INDICATORS:
        missing = required.difference(
            frame.loc[frame[column].notna(), "Year"].astype(int).tolist()
        )
        if missing:
            raise RuntimeError(f"{column} is missing required years: {sorted(missing)}")
    return frame, urls


def save_fig(fig, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=190, bbox_inches="tight")
    plt.close(fig)


def index_series(series: pd.Series, base_year: int) -> pd.Series:
    base = series.loc[base_year]
    if pd.isna(base) or base == 0:
        raise ValueError(f"Cannot index {series.name}: invalid {base_year} base.")
    return series / base * 100


def main() -> None:
    wb, source_urls = load_world_bank_data()
    dataset_path = DATA / "World_Bank_India_Economic_Indicators.csv"
    wb.to_csv(dataset_path, index=False, encoding="utf-8-sig")

    note_path = DATA / "World_Bank_India_Economic_Indicators_Source.txt"
    with note_path.open("w", encoding="utf-8") as file:
        file.write("Supplemental India economic indicators\n")
        file.write("Source: World Bank, World Development Indicators API.\n")
        file.write(f"Accessed: {ACCESS_DATE}\n")
        file.write(
            "Indicators: GDP current US dollars (converted to USD billion); "
            "GDP constant 2015 US dollars (converted to USD billion); annual GDP "
            "growth (percent); and GNI per capita in current local currency (INR).\n"
        )
        file.write(
            "GNI per capita is used as the available national per-capita-income measure "
            "for the recent-year extension. It is not identical to India's official "
            "per-capita Net National Income (NNI/PCI); comparisons with the earlier "
            "workspace series should note the definition/source change.\n\n"
        )
        for label, url in source_urls.items():
            file.write(f"{label}: {url}\n")
        file.write(
            "\nWorld Bank observations are calendar-year data and may be revised by the "
            "provider. Do not mix nominal/current-price series with real/constant-price "
            "series without identifying the basis.\n"
        )

    # Objective 1: use one GDP source for historical GDP and fuel comparisons.
    consumption_path = (
        OUTPUT / "objective_01" / "01_petrol_diesel" / "02_india_annual_petrol_diesel.csv"
    )
    consumption_long = pd.read_csv(consumption_path)
    consumption = consumption_long.pivot(
        index="year", columns="fuel", values="quantity_000_mt"
    ).rename_axis("Year")
    economic = wb.set_index("Year")
    combined = consumption.join(
        economic[["GDP_current_USD_billion", "GDP_real_2015_USD_billion",
                  "GDP_real_growth_pct"]],
        how="left",
    )
    economic_old_path = (
        OUTPUT
        / "objective_01"
        / "02_economic_relationship"
        / "07_11_annual_economic_merged_dataset.csv"
    )
    economic_old = pd.read_csv(economic_old_path).set_index("year")
    for column in ("USD_INR", "wpi_fuel"):
        if column in economic_old:
            combined[column] = economic_old[column].reindex(combined.index)
    combined = combined.loc[combined.index <= END_YEAR]
    combined.to_csv(
        OUTPUT / "objective_01" / "02_economic_relationship"
        / "07_11_wb_augmented_annual_economic_dataset.csv",
        index_label="Year",
        encoding="utf-8-sig",
    )

    gdp = wb.dropna(subset=["GDP_current_USD_billion"])
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(gdp["Year"], gdp["GDP_current_USD_billion"], color="tab:blue")
    ax.set_title("India GDP, current US dollars (World Bank)")
    ax.set_xlabel("Year")
    ax.set_ylabel("GDP (USD billion, current prices)")
    ax.grid(alpha=0.25)
    gdp_chart = OUTPUT / "objective_01" / "03_correlation_stationarity" / "series_gdp_usd_billion.png"
    save_fig(fig, gdp_chart)

    common = combined.dropna(subset=["Petrol", "Diesel", "GDP_current_USD_billion"])
    fig, ax = plt.subplots(figsize=(12, 7))
    for column, label in [
        ("Petrol", "Petrol consumption"),
        ("Diesel", "Diesel consumption"),
        ("GDP_current_USD_billion", "GDP (current USD)"),
    ]:
        ax.plot(
            common.index,
            index_series(common[column], int(common.index.min())),
            marker="o",
            linewidth=2,
            label=f"{label} (1998=100)",
        )
    ax.set_title("Petrol consumption vs diesel consumption vs GDP")
    ax.set_xlabel("Year")
    ax.set_ylabel("Index (1998=100)")
    ax.grid(alpha=0.25)
    ax.legend()
    combined_chart = (
        OUTPUT / "objective_01" / "02_economic_relationship"
        / "07_petrol_diesel_gdp_combined.png"
    )
    plt.close(fig)  # superseded by corrected FY-aligned paper figure

    for fuel, filename, display_name in [
        ("Petrol", "output_petrol_gdp.png", "Petrol"),
        ("Diesel", "output_diesel_gdp.png", "Diesel"),
    ]:
        data = common[["Year", fuel, "GDP_current_USD_billion"]].dropna().sort_values(
            "Year"
        )
        r = data[fuel].corr(data["GDP_current_USD_billion"])
        fig, ax1 = plt.subplots(figsize=(9, 5.2))
        fuel_color = "#0072B2" if fuel == "Petrol" else "#D97706"
        gdp_color = "#6D28D9"
        l1 = ax1.plot(
            data["Year"],
            data[fuel],
            color=fuel_color,
            marker="o",
            linewidth=2.3,
            markersize=5,
            label=f"{display_name} consumption (000 MT)",
        )
        ax1.set_xlabel("Year")
        ax1.set_ylabel(f"{display_name} consumption (000 metric tonnes)", color=fuel_color)
        ax1.tick_params(axis="y", labelcolor=fuel_color)
        ax1.grid(alpha=0.25)

        ax2 = ax1.twinx()
        l2 = ax2.plot(
            data["Year"],
            data["GDP_current_USD_billion"],
            color=gdp_color,
            marker="s",
            linewidth=2.0,
            linestyle="--",
            markersize=4.5,
            label="GDP (USD billion, current)",
        )
        ax2.set_ylabel("GDP (USD billion, current prices)", color=gdp_color)
        ax2.tick_params(axis="y", labelcolor=gdp_color)

        lines = l1 + l2
        ax1.legend(lines, [ln.get_label() for ln in lines], loc="upper left", frameon=False)
        ax1.set_title(
            f"{display_name} consumption and GDP over time "
            f"(Pearson r={r:.2f}, n={len(data)})"
        )
        chart = OUTPUT / "objective_01" / "02_economic_relationship" / filename
        save_fig(fig, chart)

    corr_data = combined[
        ["Diesel", "Petrol", "GDP_current_USD_billion", "USD_INR", "wpi_fuel"]
    ]
    corr = corr_data.corr(min_periods=3)
    corr_path = (
        OUTPUT / "objective_01" / "03_correlation_stationarity"
        / "13_wb_augmented_correlation_matrix.csv"
    )
    corr.to_csv(corr_path, encoding="utf-8-sig")
    fig, ax = plt.subplots(figsize=(9, 7))
    image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)), corr.columns, rotation=40, ha="right")
    ax.set_yticks(range(len(corr.index)), corr.index)
    for row in range(len(corr.index)):
        for col in range(len(corr.columns)):
            value = corr.iloc[row, col]
            if np.isfinite(value):
                ax.text(col, row, f"{value:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(image, ax=ax, label="Pairwise Pearson correlation")
    ax.set_title("Petroleum and economic-indicator correlations (World Bank GDP)")
    heatmap = (
        OUTPUT / "objective_01" / "03_correlation_stationarity"
        / "13_correlation_heatmap.png"
    )
    save_fig(fig, heatmap)

    # Objective 3: national income and real GDP indicators, with the source
    # definition explicitly disclosed in the companion data note.
    ev_path = DATA / "ev.csv"
    ev_raw = pd.read_csv(ev_path)
    ev_raw["Year"] = pd.to_numeric(ev_raw["Year"], errors="coerce")
    ev_raw["EV_Sales_Quantity"] = pd.to_numeric(
        ev_raw["EV_Sales_Quantity"], errors="coerce"
    )
    ev_year = (
        ev_raw.dropna(subset=["Year", "EV_Sales_Quantity"])
        .groupby("Year", as_index=False)["EV_Sales_Quantity"]
        .sum()
        .rename(columns={"EV_Sales_Quantity": "EV_Registrations_or_Sales"})
    )
    ev_year["Year"] = ev_year["Year"].astype(int)
    ev_economic = ev_year.merge(
        wb[
            [
                "Year",
                "GDP_current_USD_billion",
                "GDP_real_2015_USD_billion",
                "GDP_real_growth_pct",
                "GNI_per_capita_current_INR",
            ]
        ],
        on="Year",
        how="inner",
    )
    ev_economic = ev_economic.loc[
        ev_economic["Year"].between(2014, END_YEAR)
    ].sort_values("Year")
    ev_output = (
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "06_ev_world_bank_gdp_gni_merged.csv"
    )
    ev_economic.to_csv(ev_output, index=False, encoding="utf-8-sig")

    pci_chart = OUTPUT / "objective_03" / "02_ev_economic_factors" / "05_historical_per_capita_income.png"
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(
        ev_economic["Year"],
        ev_economic["GNI_per_capita_current_INR"],
        marker="o",
        color="tab:orange",
    )
    ax.set_title("India per-capita income: GNI per capita (current INR)")
    ax.set_xlabel("Year")
    ax.set_ylabel("GNI per capita (INR, current prices)")
    ax.grid(alpha=0.25)
    ax.text(
        0.01,
        0.02,
        "World Bank GNI per capita is the operational income measure; it is not identical "
        "to official per-capita NNI.",
        transform=ax.transAxes,
        fontsize=8,
    )
    save_fig(fig, pci_chart)

    # Include the 2024 EV point for transparent history, but mark it as a
    # potentially incomplete endpoint rather than dropping it silently.
    indexed = ev_economic.set_index("Year")
    fig, ax = plt.subplots(figsize=(12, 7))
    for column, label in [
        ("EV_Registrations_or_Sales", "EV registrations/sales"),
        ("GDP_real_2015_USD_billion", "Real GDP (constant 2015 USD)"),
        ("GNI_per_capita_current_INR", "GNI per capita (current INR)"),
    ]:
        ax.plot(
            indexed.index,
            index_series(indexed[column], 2014),
            marker="o",
            linewidth=2,
            label=f"{label} (2014=100)",
        )
    ax.axvline(2024, color="0.5", linestyle=":", linewidth=1)
    ax.set_title("EV adoption vs real GDP vs per-capita income")
    ax.set_xlabel("Year")
    ax.set_ylabel("Index (2014=100)")
    ax.grid(alpha=0.25)
    ax.legend()
    ax.text(
        0.01,
        0.02,
        "The 2024 EV source total falls sharply and may be incomplete; see source coverage note.",
        transform=ax.transAxes,
        fontsize=8,
    )
    combined_econ_chart = (
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "06_ev_gdp_per_capita_combined.png"
    )
    plt.close(fig)  # superseded by corrected FY-aligned paper figure

    # Exclude the questionable 2024 EV endpoint from bivariate association
    # plots and report the exact overlap size in each title.
    association = ev_economic.loc[ev_economic["Year"] <= 2023]
    scatter_specs = [
        (
            "GDP_real_2015_USD_billion",
            "Real GDP (billion constant 2015 US$)",
            "06_ev_vs_gdp_usd_billion.png",
        ),
        (
            "GNI_per_capita_current_INR",
            "GNI per capita (INR, current prices)",
            "06_ev_vs_per_capita_rupees.png",
        ),
    ]
    for x_column, x_label, output_name in scatter_specs:
        data = association[["Year", "EV_Registrations_or_Sales", x_column]].dropna().sort_values(
            x_column
        )
        r = data["EV_Registrations_or_Sales"].corr(data[x_column])
        fig, ax = plt.subplots(figsize=(8, 5.2))
        ax.plot(
            data[x_column],
            data["EV_Registrations_or_Sales"],
            marker="o",
            linewidth=2.2,
            markersize=6,
            label="Observed trend",
        )
        for _, row in data.iterrows():
            yr = int(row["Year"])
            if yr in (2014, 2016, 2019, 2020, 2021, 2022, 2023):
                offset = (6, -12) if yr == 2020 else (-6, 8)
                ax.annotate(
                    str(yr),
                    xy=(row[x_column], row["EV_Registrations_or_Sales"]),
                    xytext=offset,
                    textcoords="offset points",
                    fontsize=8,
                    color="#334155",
                )
        slope, intercept = np.polyfit(data[x_column], data["EV_Registrations_or_Sales"], 1)
        x = np.linspace(data[x_column].min(), data[x_column].max(), 100)
        ax.plot(x, slope * x + intercept, color="tab:red", linestyle="--", label="Linear trend")
        ax.legend(loc="upper left", frameon=False)
        ax.set_title(f"EV adoption vs {x_label} (Pearson r={r:.2f}, n={len(data)})")
        ax.set_xlabel(x_label)
        ax.set_ylabel("Annual EV registrations/sales quantity")
        ax.grid(alpha=0.25)
        chart = OUTPUT / "objective_03" / "02_ev_economic_factors" / output_name
        save_fig(fig, chart)

    post = ev_economic.loc[ev_economic["Year"] >= 2022].set_index("Year")
    post_columns = [
        "EV_Registrations_or_Sales",
        "GDP_real_2015_USD_billion",
        "GNI_per_capita_current_INR",
    ]
    post_index = pd.DataFrame(
        {column: index_series(post[column], 2022) for column in post_columns}
    )
    post_index.to_csv(
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "09_post_2022_ev_gdp_gni_index.csv",
        index_label="Year",
        encoding="utf-8-sig",
    )
    fig, ax = plt.subplots(figsize=(10, 6))
    for column, label in [
        ("EV_Registrations_or_Sales", "EV registrations/sales"),
        ("GDP_real_2015_USD_billion", "Real GDP"),
        ("GNI_per_capita_current_INR", "GNI per capita"),
    ]:
        ax.plot(post_index.index, post_index[column], marker="o", label=label)
    ax.set_title("EV adoption vs GDP vs per-capita income from 2022 onwards")
    ax.set_xlabel("Year")
    ax.set_ylabel("Index (2022=100)")
    ax.grid(alpha=0.25)
    ax.legend()
    ax.text(
        0.01,
        0.02,
        "2024 EV value may be incomplete; economic indicators are World Bank observations.",
        transform=ax.transAxes,
        fontsize=8,
    )
    post_econ_chart = (
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "09_ev_gdp_per_capita_from_2022.png"
    )
    save_fig(fig, post_econ_chart)

    petroleum = consumption.loc[
        (consumption.index >= 2022) & (consumption.index <= 2024)
    ].copy()
    post_full = petroleum.join(
        ev_economic.set_index("Year")[
            ["EV_Registrations_or_Sales", "GDP_real_2015_USD_billion"]
        ],
        how="inner",
    )
    post_full.to_csv(
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "10_post_2022_petroleum_ev_gdp_dataset.csv",
        index_label="Year",
        encoding="utf-8-sig",
    )
    fig, ax = plt.subplots(figsize=(12, 7))
    for column, label in [
        ("Petrol", "Petrol consumption"),
        ("Diesel", "Diesel consumption"),
        ("EV_Registrations_or_Sales", "EV registrations/sales"),
        ("GDP_real_2015_USD_billion", "Real GDP (constant 2015 USD)"),
    ]:
        ax.plot(
            post_full.index,
            index_series(post_full[column], 2022),
            marker="o",
            linewidth=2,
            label=f"{label} (2022=100)",
        )
    ax.set_title("Petrol, diesel, EV adoption and real GDP from 2022 onwards")
    ax.set_xlabel("Year")
    ax.set_ylabel("Index (2022=100)")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8)
    ax.text(
        0.01,
        0.02,
        "2024 EV source total may be incomplete. GDP uses constant 2015 US dollars; "
        "fuel series use PPAC 000 MT.",
        transform=ax.transAxes,
        fontsize=8,
    )
    post_full_chart = (
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "10_petrol_diesel_ev_gdp_post2022.png"
    )
    plt.close(fig)  # superseded by corrected FY-aligned paper figure

    gdp_growth = wb.loc[wb["Year"].between(2022, 2024)].dropna(
        subset=["GDP_real_growth_pct"]
    )
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(gdp_growth["Year"].astype(str), gdp_growth["GDP_real_growth_pct"],
           color="tab:blue")
    ax.set_title("India annual real GDP growth, 2022–2024")
    ax.set_xlabel("Calendar year")
    ax.set_ylabel("Real GDP growth (%)")
    ax.grid(axis="y", alpha=0.25)
    growth_chart = (
        OUTPUT / "objective_03" / "02_ev_economic_factors"
        / "12_india_real_gdp_growth_2022_2024.png"
    )
    save_fig(fig, growth_chart)

    # Correlation heatmap uses 2014–2023 to exclude the anomalous EV endpoint.
    corr_ev = association[
        [
            "EV_Registrations_or_Sales",
            "GDP_real_2015_USD_billion",
            "GNI_per_capita_current_INR",
        ]
    ].corr()
    corr_ev.to_csv(
        OUTPUT / "objective_03" / "03_ev_econometric_ml"
        / "11_wb_ev_gdp_gni_correlation.csv",
        encoding="utf-8-sig",
    )
    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(corr_ev, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr_ev.columns)), corr_ev.columns, rotation=35, ha="right")
    ax.set_yticks(range(len(corr_ev.index)), corr_ev.index)
    for row in range(len(corr_ev.index)):
        for col in range(len(corr_ev.columns)):
            ax.text(col, row, f"{corr_ev.iloc[row, col]:.2f}",
                    ha="center", va="center", fontsize=9)
    fig.colorbar(image, ax=ax, label="Pearson correlation")
    ax.set_title("EV adoption and economic indicators (2014–2023, n=10)")
    heatmap_ev = (
        OUTPUT / "objective_03" / "03_ev_econometric_ml"
        / "11_ev_economic_correlation_heatmap.png"
    )
    save_fig(fig, heatmap_ev)

    print("Saved supplemental source data:", dataset_path)
    print("Saved source note:", note_path)
    print("EV/GDP/GNI overlap:", int(ev_economic["Year"].min()),
          "to", int(ev_economic["Year"].max()))
    print("Post-2022 combined observations:", len(post_full))
    print("2024 EV endpoint:", int(ev_economic.loc[
        ev_economic["Year"] == 2024, "EV_Registrations_or_Sales"
    ].iloc[0]), "(coverage should be verified)")


if __name__ == "__main__":
    main()
    from paper_graphs import build_paper_graphs
    build_paper_graphs([2, 5, 6])
