import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator, StrMethodFormatter
from statsmodels.tsa.holtwinters import Holt


ROOT = Path(__file__).resolve().parents[1]
PPAC_MONTHLY = (
    ROOT
    / "Output"
    / "objective_01"
    / "01_petrol_diesel"
    / "01_india_monthly_petrol_diesel.csv"
)
EV_DATASET = (
    ROOT
    / "Datasets"
    / "Objective_03_EV_Adoption_and_Economic_Transformation"
    / "ev.csv"
)
ASSUMPTIONS_FILE = (
    ROOT
    / "Output"
    / "objective_03"
    / "05_economic_impact"
    / "assumptions_used.json"
)
DESTINATION = (
    ROOT
    / "Output"
    / "objective_03"
    / "05_economic_impact"
    / "18_petrol_diesel_history_ev_forecast_2022_2035.png"
)
TABLE_DESTINATION = (
    ROOT
    / "Output"
    / "objective_03"
    / "05_economic_impact"
    / "18_fuel_demand_forecast_2014_2035.csv"
)

DISPLAY_START_YEAR = 2014
FORECAST_END_YEAR = 2035
HIGH_EV_GROWTH_RATE = 0.30  # High — Accelerated scenario from 04_EV_Scenarios.ipynb
EV_FLEET_LIFETIME_YEARS = 10

# Standard automotive fuel densities used to convert displaced litres to MMT.
PETROL_KG_PER_LITRE = 0.74
DIESEL_KG_PER_LITRE = 0.83

DEFAULT_PARAMS = {
    "annual_km_per_EV": 10000,
    "petrol_vehicle_share_displaced": 0.60,
    "diesel_vehicle_share_displaced": 0.40,
    "petrol_litres_per_100km": 6.0,
    "diesel_litres_per_100km": 5.0,
    "ev_kwh_per_100km": 15.0,
}

COLORS = {
    "Petrol": "#0072B2",
    "Diesel": "#D97706",
    "Electric": "#00866A",
}


def load_assumptions() -> dict[str, float]:
    """Load notebook energy assumptions, falling back to documented defaults."""
    params = dict(DEFAULT_PARAMS)
    if ASSUMPTIONS_FILE.is_file():
        loaded = json.loads(ASSUMPTIONS_FILE.read_text(encoding="utf-8"))
        for key in params:
            if key in loaded:
                params[key] = float(loaded[key])
    return params


def load_complete_petroleum_demand() -> pd.DataFrame:
    """Aggregate complete 12-month calendar years of PPAC petrol & diesel demand (MMT)."""
    monthly = pd.read_csv(PPAC_MONTHLY)
    required = {"year", "month", "fuel", "quantity_000_mt"}
    missing = required.difference(monthly.columns)
    if missing:
        raise ValueError(f"PPAC consumption data missing columns: {sorted(missing)}")

    monthly["year"] = pd.to_numeric(monthly["year"], errors="coerce")
    monthly["month"] = pd.to_numeric(monthly["month"], errors="coerce")
    monthly["quantity_000_mt"] = pd.to_numeric(
        monthly["quantity_000_mt"], errors="coerce"
    )
    monthly = monthly.dropna(subset=["year", "month", "fuel", "quantity_000_mt"])

    annual = (
        monthly.groupby(["year", "fuel"], as_index=False)
        .agg(
            months=("month", "nunique"),
            quantity_000_mt=("quantity_000_mt", "sum"),
        )
    )
    annual = annual.loc[annual["months"] == 12].copy()
    wide = (
        annual.pivot(index="year", columns="fuel", values="quantity_000_mt")
        .dropna(subset=["Petrol", "Diesel"])
        .sort_index()
    )
    wide.index = wide.index.astype(int)
    return wide[["Petrol", "Diesel"]] / 1000.0


def load_complete_ev_counts() -> pd.Series:
    """Aggregate complete 12-month calendar years of EV counts from ev.csv."""
    ev = pd.read_csv(EV_DATASET)
    required = {"Year", "Month_Name", "EV_Sales_Quantity"}
    missing = required.difference(ev.columns)
    if missing:
        raise ValueError(f"EV dataset missing columns: {sorted(missing)}")

    ev["Year"] = pd.to_numeric(ev["Year"], errors="coerce")
    ev["EV_Sales_Quantity"] = pd.to_numeric(ev["EV_Sales_Quantity"], errors="coerce")
    ev = ev.dropna(subset=["Year", "Month_Name", "EV_Sales_Quantity"])

    by_year = (
        ev.groupby("Year", as_index=True)
        .agg(
            months=("Month_Name", "nunique"),
            ev_count=("EV_Sales_Quantity", "sum"),
        )
        .sort_index()
    )
    complete = by_year.loc[by_year["months"] == 12, "ev_count"]
    complete.index = complete.index.astype(int)
    if complete.empty:
        raise ValueError("No complete 12-month calendar years available in EV dataset.")
    return complete


def forecast_holt_linear(series: pd.Series, end_year: int) -> pd.Series:
    """Fit Holt linear trend on complete historical years and project to end_year."""
    last_year = int(series.index.max())
    steps = end_year - last_year
    if steps <= 0:
        return pd.Series(dtype=float)

    model = Holt(series.astype(float).values, initialization_method="estimated").fit()
    projected = model.forecast(steps)
    years = list(range(last_year, end_year + 1))
    values = [float(series.loc[last_year]), *[float(v) for v in projected]]
    return pd.Series(values, index=years)


def build_demand_dataset() -> tuple[pd.DataFrame, dict[str, int | float]]:
    """Build observed and 2035 EV-transition fuel demand series for Petrol, Diesel, and EV."""
    params = load_assumptions()
    petrol_diesel_mmt = load_complete_petroleum_demand()
    ev_counts = load_complete_ev_counts()

    pd_last_year = int(petrol_diesel_mmt.index.max())
    ev_last_year = int(ev_counts.index.max())
    ev_start_year = int(ev_counts.index.min())

    petrol_trend = forecast_holt_linear(petrol_diesel_mmt["Petrol"], FORECAST_END_YEAR)
    diesel_trend = forecast_holt_linear(petrol_diesel_mmt["Diesel"], FORECAST_END_YEAR)

    # Project annual EV sales under the High (+30% p.a.) scenario from 04_EV_Scenarios.ipynb.
    ev_sales_full = ev_counts.copy()
    for yr in range(ev_last_year + 1, FORECAST_END_YEAR + 1):
        ev_sales_full.loc[yr] = ev_sales_full.loc[yr - 1] * (1.0 + HIGH_EV_GROWTH_RATE)

    # 10-year rolling cumulative active EV fleet stock.
    ev_stock = pd.Series(
        {
            yr: float(
                ev_sales_full.loc[
                    max(ev_start_year, yr - EV_FLEET_LIFETIME_YEARS + 1) : yr
                ].sum()
            )
            for yr in range(ev_start_year, FORECAST_END_YEAR + 1)
        }
    )

    kwh_per_ev = params["annual_km_per_EV"] / 100.0 * params["ev_kwh_per_100km"]
    ev_stock_twh = ev_stock * kwh_per_ev / 1e9

    # Incremental fuel displacement from EV fleet growth after 2024.
    inc_stock = ev_stock - float(ev_stock.loc[pd_last_year])
    petrol_mmt_per_ev = (
        params["annual_km_per_EV"]
        / 100.0
        * params["petrol_litres_per_100km"]
        * params["petrol_vehicle_share_displaced"]
        * PETROL_KG_PER_LITRE
        / 1e9
    )
    diesel_mmt_per_ev = (
        params["annual_km_per_EV"]
        / 100.0
        * params["diesel_litres_per_100km"]
        * params["diesel_vehicle_share_displaced"]
        * DIESEL_KG_PER_LITRE
        / 1e9
    )

    all_years = list(range(DISPLAY_START_YEAR, FORECAST_END_YEAR + 1))
    df = pd.DataFrame({"Year": all_years}).set_index("Year")

    df["Petrol_Observed_MMT"] = petrol_diesel_mmt["Petrol"].reindex(all_years)
    df["Diesel_Observed_MMT"] = petrol_diesel_mmt["Diesel"].reindex(all_years)
    df["Petrol_Trend_Baseline_MMT"] = petrol_trend.reindex(all_years)
    df["Diesel_Trend_Baseline_MMT"] = diesel_trend.reindex(all_years)

    df["Petrol_EV_Adjusted_MMT"] = (
        df["Petrol_Trend_Baseline_MMT"] - inc_stock.reindex(all_years) * petrol_mmt_per_ev
    ).clip(lower=0.0)
    df["Diesel_EV_Adjusted_MMT"] = (
        df["Diesel_Trend_Baseline_MMT"] - inc_stock.reindex(all_years) * diesel_mmt_per_ev
    ).clip(lower=0.0)

    df["EV_Active_Fleet_Count"] = ev_stock.reindex(all_years)
    df["EV_Electricity_Observed_TWh"] = ev_stock_twh.loc[:ev_last_year].reindex(all_years)
    df["EV_Electricity_Forecast_TWh"] = ev_stock_twh.loc[ev_last_year:].reindex(all_years)

    meta = {
        "pd_start_year": int(petrol_diesel_mmt.index.min()),
        "pd_last_year": pd_last_year,
        "ev_start_year": ev_start_year,
        "ev_last_year": ev_last_year,
        "kwh_per_ev": kwh_per_ev,
    }
    return df.reset_index(), meta


def build_figure(df: pd.DataFrame, meta: dict[str, int | float]) -> Figure:
    """Create a single dual-axis chart showing Petrol, Diesel, and EV fuel demand to 2035."""
    pd_last = int(meta["pd_last_year"])
    ev_last = int(meta["ev_last_year"])
    pd_hist_start = int(meta["pd_start_year"])

    obs_pd = df[df["Year"] <= pd_last]
    fcst_pd = df[df["Year"] >= pd_last]
    obs_ev = df[df["Year"] <= ev_last]
    fcst_ev = df[df["Year"] >= ev_last]

    ticks = [2014, 2017, 2020, 2022, 2024, 2026, 2029, 2032, 2035]

    with plt.rc_context(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.titleweight": "bold",
            "axes.labelcolor": "#25364A",
            "xtick.color": "#526477",
            "ytick.color": "#526477",
            "text.color": "#172B4D",
        }
    ):
        fig, ax = plt.subplots(figsize=(13.8, 7.6))
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")

        ax.axvspan(
            pd_last,
            FORECAST_END_YEAR,
            color="#EAF1F7",
            alpha=0.75,
            zorder=0,
        )
        ax.axvline(
            2022,
            color="#94A3B8",
            linewidth=1.0,
            linestyle=":",
            zorder=1,
        )
        ax.axvline(
            pd_last,
            color="#62758A",
            linewidth=1.1,
            linestyle=(0, (3, 3)),
            zorder=1,
        )
        ax.grid(axis="y", color="#DCE4EC", linewidth=0.8, zorder=0)
        ax.spines["top"].set_visible(False)
        ax.spines["left"].set_color("#AAB7C4")
        ax.spines["bottom"].set_color("#AAB7C4")

        # Left Y-axis: Petrol and Diesel demand (MMT).
        line_diesel_obs, = ax.plot(
            obs_pd["Year"],
            obs_pd["Diesel_Observed_MMT"],
            color=COLORS["Diesel"],
            linewidth=2.8,
            marker="o",
            markersize=5,
            markeredgecolor="#FFFFFF",
            markeredgewidth=1,
            label=f"Diesel demand — observed ({DISPLAY_START_YEAR}–{pd_last}, MMT)",
            zorder=4,
        )
        line_diesel_fcst, = ax.plot(
            fcst_pd["Year"],
            fcst_pd["Diesel_EV_Adjusted_MMT"],
            color=COLORS["Diesel"],
            linewidth=2.6,
            linestyle=(0, (5, 3)),
            marker="o",
            markersize=4.2,
            markerfacecolor="#FFFFFF",
            markeredgewidth=1.4,
            label=f"Diesel demand — EV-adjusted forecast ({pd_last}–{FORECAST_END_YEAR}, MMT)",
            zorder=3,
        )

        line_petrol_obs, = ax.plot(
            obs_pd["Year"],
            obs_pd["Petrol_Observed_MMT"],
            color=COLORS["Petrol"],
            linewidth=2.8,
            marker="o",
            markersize=5,
            markeredgecolor="#FFFFFF",
            markeredgewidth=1,
            label=f"Petrol demand — observed ({DISPLAY_START_YEAR}–{pd_last}, MMT)",
            zorder=4,
        )
        line_petrol_fcst, = ax.plot(
            fcst_pd["Year"],
            fcst_pd["Petrol_EV_Adjusted_MMT"],
            color=COLORS["Petrol"],
            linewidth=2.6,
            linestyle=(0, (5, 3)),
            marker="o",
            markersize=4.2,
            markerfacecolor="#FFFFFF",
            markeredgewidth=1.4,
            label=f"Petrol demand — EV-adjusted forecast ({pd_last}–{FORECAST_END_YEAR}, MMT)",
            zorder=3,
        )

        ax.set_ylabel(
            "Petrol & Diesel fuel demand / consumption (Million Metric Tonnes, MMT)",
            labelpad=8,
        )
        ax.yaxis.set_major_locator(MultipleLocator(20))
        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        ax.set_ylim(0, 130)

        # Right Y-axis: EV cumulative active-fleet electricity demand (TWh).
        ax2 = ax.twinx()
        ax2.spines["top"].set_visible(False)
        ax2.spines["left"].set_visible(False)
        ax2.spines["right"].set_color(COLORS["Electric"])
        ax2.tick_params(axis="y", colors=COLORS["Electric"])

        line_ev_obs, = ax2.plot(
            obs_ev["Year"],
            obs_ev["EV_Electricity_Observed_TWh"],
            color=COLORS["Electric"],
            linewidth=2.8,
            marker="s",
            markersize=4.8,
            markeredgecolor="#FFFFFF",
            markeredgewidth=0.9,
            label=f"EV electricity demand — observed active fleet ({DISPLAY_START_YEAR}–{ev_last}, TWh)",
            zorder=5,
        )
        line_ev_fcst, = ax2.plot(
            fcst_ev["Year"],
            fcst_ev["EV_Electricity_Forecast_TWh"],
            color=COLORS["Electric"],
            linewidth=2.6,
            linestyle=(0, (5, 3)),
            marker="s",
            markersize=4.0,
            markerfacecolor="#FFFFFF",
            markeredgewidth=1.4,
            label=f"EV electricity demand — High +30%/yr forecast ({ev_last}–{FORECAST_END_YEAR}, TWh)",
            zorder=4,
        )
        ax2.set_ylabel(
            "EV active-fleet electricity demand (TWh / Billion kWh per year)",
            color=COLORS["Electric"],
            labelpad=10,
        )
        ax2.yaxis.set_major_locator(MultipleLocator(40))
        ax2.set_ylim(0, 240)

        ax.set_xticks(ticks)
        ax.set_xlim(DISPLAY_START_YEAR - 0.5, FORECAST_END_YEAR + 4.8)
        ax.set_xlabel("Calendar year", labelpad=8)

        d_2024 = float(df.loc[df["Year"] == pd_last, "Diesel_Observed_MMT"].iloc[0])
        d_peak = float(df.loc[df["Year"] >= pd_last, "Diesel_EV_Adjusted_MMT"].max())
        d_peak_yr = int(
            df.loc[df["Diesel_EV_Adjusted_MMT"] == d_peak, "Year"].iloc[0]
        )
        d_2035 = float(
            df.loc[df["Year"] == FORECAST_END_YEAR, "Diesel_EV_Adjusted_MMT"].iloc[0]
        )

        p_2024 = float(df.loc[df["Year"] == pd_last, "Petrol_Observed_MMT"].iloc[0])
        p_peak = float(df.loc[df["Year"] >= pd_last, "Petrol_EV_Adjusted_MMT"].max())
        p_peak_yr = int(
            df.loc[df["Petrol_EV_Adjusted_MMT"] == p_peak, "Year"].iloc[0]
        )
        p_2035 = float(
            df.loc[df["Year"] == FORECAST_END_YEAR, "Petrol_EV_Adjusted_MMT"].iloc[0]
        )
        p_pct = (p_2035 / p_2024 - 1.0) * 100.0

        ev_2022 = float(
            df.loc[df["Year"] == 2022, "EV_Electricity_Observed_TWh"].iloc[0]
        )
        ev_2023 = float(
            df.loc[df["Year"] == ev_last, "EV_Electricity_Observed_TWh"].iloc[0]
        )
        ev_2035 = float(
            df.loc[df["Year"] == FORECAST_END_YEAR, "EV_Electricity_Forecast_TWh"].iloc[0]
        )

        ax.annotate(
            f"Diesel {pd_last}: {d_2024:.1f} MMT\n(peaks {d_peak:.1f} in {d_peak_yr})",
            xy=(pd_last, d_2024),
            xytext=(pd_last - 4.7, d_2024 - 23),
            fontsize=8.3,
            color=COLORS["Diesel"],
            bbox={
                "boxstyle": "round,pad=0.22",
                "facecolor": "#FFFFFF",
                "edgecolor": "#DCE4EC",
            },
            arrowprops={"arrowstyle": "-", "color": COLORS["Diesel"], "linewidth": 0.8},
            zorder=6,
        )
        ax.annotate(
            f"Diesel 2035\n{d_2035:.1f} MMT\n(easing from {d_peak_yr} peak)",
            xy=(FORECAST_END_YEAR, d_2035),
            xytext=(8, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8.5,
            fontweight="bold",
            color=COLORS["Diesel"],
            zorder=6,
        )

        ax.annotate(
            f"Petrol {pd_last}: {p_2024:.1f} MMT\n(peaks {p_peak:.1f} in {p_peak_yr})",
            xy=(pd_last, p_2024),
            xytext=(pd_last - 4.9, p_2024 + 9),
            fontsize=8.3,
            color=COLORS["Petrol"],
            bbox={
                "boxstyle": "round,pad=0.22",
                "facecolor": "#FFFFFF",
                "edgecolor": "#DCE4EC",
            },
            arrowprops={"arrowstyle": "-", "color": COLORS["Petrol"], "linewidth": 0.8},
            zorder=6,
        )
        ax.annotate(
            f"Petrol 2035\n{p_2035:.1f} MMT ({p_pct:+.0f}% vs {pd_last})",
            xy=(FORECAST_END_YEAR, p_2035),
            xytext=(8, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8.6,
            fontweight="bold",
            color=COLORS["Petrol"],
            zorder=6,
        )

        ax2.annotate(
            f"EV 2022–23:\n{ev_2022:.1f} → {ev_2023:.1f} TWh",
            xy=(ev_last, ev_2023),
            xytext=(ev_last - 4.8, 30),
            fontsize=8.3,
            color=COLORS["Electric"],
            bbox={
                "boxstyle": "round,pad=0.22",
                "facecolor": "#FFFFFF",
                "edgecolor": "#DCE4EC",
            },
            arrowprops={"arrowstyle": "-", "color": COLORS["Electric"], "linewidth": 0.8},
            zorder=6,
        )
        ax2.annotate(
            f"EV 2035\n{ev_2035:.1f} TWh",
            xy=(FORECAST_END_YEAR, ev_2035),
            xytext=(8, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8.8,
            fontweight="bold",
            color=COLORS["Electric"],
            zorder=6,
        )

        ax.text(
            pd_last + 0.25,
            0.94,
            "Forecast period (to 2035)",
            transform=ax.get_xaxis_transform(),
            fontsize=8.4,
            color="#526477",
        )

        handles = [
            line_diesel_obs,
            line_diesel_fcst,
            line_petrol_obs,
            line_petrol_fcst,
            line_ev_obs,
            line_ev_fcst,
        ]
        labels = [h.get_label() for h in handles]
        ax.legend(
            handles,
            labels,
            loc="upper left",
            frameon=True,
            facecolor="#FFFFFF",
            edgecolor="#DCE4EC",
            fontsize=8.1,
            ncol=1,
        )

        fig.text(
            0.075,
            0.972,
            "OBJECTIVE 3  /  INTEGRATED FUEL-DEMAND TRANSITION FORECAST",
            fontsize=9,
            fontweight="bold",
            color="#00866A",
        )
        fig.suptitle(
            "India's Fuel Demand Transition: Petrol, Diesel & EV (2014–2035)",
            x=0.075,
            y=0.945,
            ha="left",
            fontsize=20,
            fontweight="bold",
            color="#172B4D",
        )
        fig.text(
            0.075,
            0.892,
            f"Observed PPAC petrol & diesel demand through {pd_last} (left axis, MMT) with cumulative High-EV displacement  |  "
            f"EV active-fleet electricity demand (right axis, TWh)",
            fontsize=9.6,
            color="#526477",
        )
        fig.text(
            0.075,
            0.062,
            f"Sources: PPAC national monthly petroleum consumption (complete calendar years {pd_hist_start}–{pd_last}; "
            f"2025 partial excluded); EV counts through {ev_last} (2024 Jan-only partial excluded).",
            fontsize=8.1,
            color="#526477",
        )
        fig.text(
            0.075,
            0.018,
            "Notes: Observed 2014–2024 petrol and diesel demand rises through 2024; post-2024 forecasts subtract incremental "
            "fuel displacement from a 10-year rolling active EV fleet growing\n"
            "at the High scenario (+30% p.a. additions; 10,000 km/yr, 60% petrol at 6 L/100 km, 40% diesel at 5 L/100 km, "
            "15 kWh/100 km). Dual axes retain native MMT and TWh units.",
            fontsize=8.1,
            color="#526477",
        )
        fig.subplots_adjust(left=0.075, right=0.91, top=0.85, bottom=0.16)

    return fig


def main(show: bool = False) -> None:
    df, meta = build_demand_dataset()
    fig = build_figure(df, meta)

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    TABLE_DESTINATION.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(TABLE_DESTINATION, index=False, encoding="utf-8-sig")
    fig.savefig(
        DESTINATION,
        dpi=300,
        bbox_inches="tight",
        facecolor=fig.get_facecolor(),
    )
    if show:
        plt.show()
    plt.close(fig)

    row_2024 = df.loc[df["Year"] == meta["pd_last_year"]].iloc[0]
    row_2023 = df.loc[df["Year"] == meta["ev_last_year"]].iloc[0]
    row_2035 = df.loc[df["Year"] == FORECAST_END_YEAR].iloc[0]

    print(
        f"Observed complete PPAC petroleum years: {meta['pd_start_year']}-{meta['pd_last_year']}"
    )
    print(
        f"Petrol demand: {row_2024['Petrol_Observed_MMT']:.2f} MMT ({meta['pd_last_year']}) -> "
        f"{row_2035['Petrol_EV_Adjusted_MMT']:.2f} MMT EV-adjusted (2035)"
    )
    print(
        f"Diesel demand: {row_2024['Diesel_Observed_MMT']:.2f} MMT ({meta['pd_last_year']}) -> "
        f"{row_2035['Diesel_EV_Adjusted_MMT']:.2f} MMT EV-adjusted (2035)"
    )
    print(
        f"EV active-fleet electricity demand ({meta['ev_start_year']}-{meta['ev_last_year']} observed): "
        f"{row_2023['EV_Electricity_Observed_TWh']:.2f} TWh ({meta['ev_last_year']}) -> "
        f"{row_2035['EV_Electricity_Forecast_TWh']:.2f} TWh High +30%/yr (2035)"
    )
    print(f"Saved forecast table: {TABLE_DESTINATION}")
    print(f"Saved graph: {DESTINATION}")


if __name__ == "__main__":
    main()
