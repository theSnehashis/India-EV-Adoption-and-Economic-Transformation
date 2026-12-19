from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Datasets"
OUTPUT = ROOT / "Output"


def save_plot(folder: Path, filename: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(folder / filename, dpi=180, bbox_inches="tight")
    plt.close()


def heatmap(frame: pd.DataFrame, title: str, filename: Path) -> None:
    corr = frame.corr(numeric_only=True)
    fig, ax = plt.subplots(figsize=(10, 8))
    image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.index)), corr.index)
    for i in range(len(corr.index)):
        for j in range(len(corr.columns)):
            value = corr.iloc[i, j]
            if np.isfinite(value):
                ax.text(j, i, f"{value:.2f}", ha="center", va="center",
                        fontsize=8, color="white" if abs(value) > 0.55 else "black")
    fig.colorbar(image, ax=ax, label="Pearson correlation")
    ax.set_title(title)
    save_plot(filename.parent, filename.name)


# Objective 1
obj1_out = OUTPUT / "objective_01"
annual = pd.read_csv(obj1_out / "01_petrol_diesel" / "02_india_annual_petrol_diesel.csv")
annual_wide = annual.pivot(index="year", columns="fuel", values="quantity_000_mt").sort_index()
annual_wide = annual_wide.loc[annual_wide.index <= 2024]

growth = annual_wide.pct_change(fill_method=None) * 100
growth = growth.dropna(how="all")
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(growth.index, growth["Petrol"], marker="o", label="Petrol")
ax.plot(growth.index, growth["Diesel"], marker="o", label="Diesel")
ax.axhline(0, color="0.35", linewidth=0.8)
ax.set_title("Annual growth rates of petrol and diesel consumption")
ax.set_xlabel("Year")
ax.set_ylabel("Growth (%)")
ax.grid(alpha=0.25)
ax.legend()
save_plot(obj1_out / "01_petrol_diesel", "14_annual_petrol_diesel_growth.png")
growth.reset_index().rename(columns={"index": "Year"}).to_csv(
    obj1_out / "01_petrol_diesel" / "14_annual_petrol_diesel_growth.csv", index=False
)

econ = pd.read_csv(obj1_out / "02_economic_relationship" / "07_11_annual_economic_merged_dataset.csv")
econ_2024 = econ[econ["year"].between(1998, 2024)]
fig, ax = plt.subplots(figsize=(12, 7))
for column, label in [
    ("Petrol", "Petrol"),
    ("Diesel", "Diesel"),
    ("gdp_usd_billion", "GDP (USD billion)"),
]:
    series = econ_2024.set_index("year")[column]
    normalized = series / series.dropna().iloc[0] * 100
    ax.plot(normalized.index, normalized, marker="o", linewidth=2, label=f"{label} (1998=100)")
ax.set_title("Petrol consumption vs diesel consumption vs GDP")
ax.set_xlabel("Year")
ax.set_ylabel("Index: series-specific first available year = 100")
ax.grid(alpha=0.25)
ax.legend()
plt.close(fig)  # replaced by paper_graphs: 07_petrol_diesel_gdp_combined.png

retail = pd.read_csv(
    DATA / "Objective_03_EV_Adoption_and_Economic_Transformation" / "Retail_petrol_and_diesel_prices.csv"
)
retail["Date"] = pd.to_datetime(retail["Date"], errors="coerce")
retail = retail.dropna(subset=["Date"])
retail["year"] = retail["Date"].dt.year
petrol_price_cols = [c for c in retail.columns if c.startswith("Petrol_")]
diesel_price_cols = [c for c in retail.columns if c.startswith("Diesel_")]
retail_annual = pd.DataFrame({
    "year": retail.groupby("year").size().index,
    "Average_petrol_retail_price": retail.groupby("year")[petrol_price_cols].mean().mean(axis=1).values,
    "Average_diesel_retail_price": retail.groupby("year")[diesel_price_cols].mean().mean(axis=1).values,
})
petroleum_price = econ_2024.set_index("year")[["Petrol", "Diesel"]].join(
    retail_annual.set_index("year"), how="inner"
)
petroleum_price["Total_petroleum"] = petroleum_price["Petrol"] + petroleum_price["Diesel"]
petroleum_price.to_csv(
    obj1_out / "02_economic_relationship" / "09_petroleum_consumption_retail_prices.csv"
)

fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(petroleum_price.index, petroleum_price["Petrol"], marker="o", label="Petrol consumption")
ax.plot(petroleum_price.index, petroleum_price["Diesel"], marker="o", label="Diesel consumption")
ax2 = ax.twinx()
ax2.plot(petroleum_price.index, petroleum_price["Average_petrol_retail_price"],
         color="tab:red", linestyle="--", marker="s", label="Average petrol retail price")
ax2.plot(petroleum_price.index, petroleum_price["Average_diesel_retail_price"],
         color="tab:purple", linestyle="--", marker="s", label="Average diesel retail price")
ax.set_title("Petroleum consumption vs retail fuel prices")
ax.set_xlabel("Year")
ax.set_ylabel("Consumption (000 MT)")
ax2.set_ylabel("Retail price (INR/litre)")
ax.grid(alpha=0.25)
lines, labels = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines + lines2, labels + labels2)
save_plot(obj1_out / "02_economic_relationship", "09_petroleum_vs_retail_fuel_prices.png")

inflation = econ.dropna(subset=["wpi_fuel"])
fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(inflation["year"], inflation["Petrol"], marker="o", label="Petrol consumption")
ax.plot(inflation["year"], inflation["Diesel"], marker="o", label="Diesel consumption")
ax2 = ax.twinx()
ax2.plot(inflation["year"], inflation["wpi_fuel"], color="tab:red",
         linestyle="--", marker="s", label="WPI fuel proxy")
ax.set_title("Petroleum consumption vs WPI fuel inflation proxy")
ax.set_xlabel("Year")
ax.set_ylabel("Consumption (000 MT)")
ax2.set_ylabel("WPI fuel proxy")
ax.grid(alpha=0.25)
lines, labels = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines + lines2, labels + labels2)
save_plot(obj1_out / "02_economic_relationship", "10_petroleum_vs_inflation_proxy.png")

monthly = pd.read_csv(obj1_out / "01_petrol_diesel" / "01_india_monthly_petrol_diesel.csv")
monthly["month"] = pd.to_numeric(monthly["month"], errors="coerce")
seasonal = monthly.pivot_table(index="month", columns="fuel", values="quantity_000_mt", aggfunc="mean")
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(seasonal.index, seasonal["Petrol"], marker="o", label="Petrol")
ax.plot(seasonal.index, seasonal["Diesel"], marker="o", label="Diesel")
ax.set_xticks(seasonal.index)
ax.set_xticklabels([pd.Timestamp(2024, int(m), 1).strftime("%b") for m in seasonal.index])
ax.set_title("Monthly seasonal patterns of petrol and diesel consumption")
ax.set_xlabel("Month")
ax.set_ylabel("Average consumption (000 MT)")
ax.grid(alpha=0.25)
ax.legend()
save_plot(obj1_out / "01_petrol_diesel", "12_monthly_seasonal_patterns.png")
seasonal.to_csv(obj1_out / "01_petrol_diesel" / "12_monthly_seasonal_patterns.csv")

econ_columns = econ[["Diesel", "Petrol", "gdp_usd_billion", "USD_INR", "wpi_fuel"]].dropna()
heatmap(
    econ_columns,
    "Correlation heatmap: petroleum consumption and economic indicators",
    obj1_out / "03_correlation_stationarity" / "13_correlation_heatmap.png",
)

# Objective 2
obj2_out = OUTPUT / "objective_02"
reg = pd.read_csv(obj2_out / "01_fuel_registration" / "annual_fuel_registrations.csv")

fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(reg["Year"], reg["Petrol"], marker="o", label="Petrol")
ax.plot(reg["Year"], reg["Diesel"], marker="o", label="Diesel")
ax.plot(reg["Year"], reg["Electric"], marker="o", label="Electric")
ax.set_title("Petrol vs diesel vs electric vehicle registrations")
ax.set_xlabel("Year")
ax.set_ylabel("Registrations")
ax.grid(alpha=0.25)
ax.legend()
plt.close(fig)  # replaced by paper_graphs: 05_petrol_diesel_ev_registrations.png

fig, ax = plt.subplots(figsize=(12, 7))
for column in ["Petrol", "Diesel", "Electric", "CNG", "Hybrid"]:
    ax.plot(reg["Year"], reg[column], marker="o", label=column)
ax.set_yscale("log")
ax.set_title("Petrol vs diesel vs EV vs CNG vs hybrid registrations")
ax.set_xlabel("Year")
ax.set_ylabel("Registrations (log scale)")
ax.grid(alpha=0.25, which="both")
ax.legend()
save_plot(obj2_out / "02_fuel_transition", "05_petrol_diesel_ev_cng_hybrid_registrations.png")

reg["Conventional"] = reg["Petrol"] + reg["Diesel"]
fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(reg["Year"], reg["Conventional"], marker="o", label="Conventional (Petrol + Diesel)")
ax.plot(reg["Year"], reg["Electric"], marker="o", label="Electric")
ax.set_title("Conventional fuel vehicle registrations vs electric vehicle registrations")
ax.set_xlabel("Year")
ax.set_ylabel("Registrations")
ax.grid(alpha=0.25)
ax.legend()
save_plot(obj2_out / "02_fuel_transition", "09_conventional_vs_ev_registrations.png")

merged = pd.read_csv(obj2_out / "03_vehicle_petroleum" / "registration_consumption_merged.csv")
heatmap(
    merged.drop(columns=["Year"]),
    "Correlation heatmap: vehicle registrations and petroleum consumption",
    obj2_out / "03_vehicle_petroleum" / "12_registration_petroleum_correlation_heatmap.png",
)

# Objective 3
obj3_out = OUTPUT / "objective_03"
ev_econ = pd.read_csv(obj3_out / "02_ev_economic_factors" / "06_ev_gdp_per_capita_merged.csv")

fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(ev_econ["Year"], ev_econ["Per_Capita_Rupees"], marker="o", color="tab:orange")
ax.set_title("Historical per capita income trends in India")
ax.set_xlabel("Year")
ax.set_ylabel("Per capita income (INR)")
ax.grid(alpha=0.25)
save_plot(obj3_out / "02_ev_economic_factors", "05_historical_per_capita_income.png")

ev_econ["EV_index"] = ev_econ["EV_Registrations"] / ev_econ["EV_Registrations"].iloc[0] * 100
ev_econ["GDP_index"] = ev_econ["GDP_USD_Billion"] / ev_econ["GDP_USD_Billion"].iloc[0] * 100
ev_econ["PCI_index"] = ev_econ["Per_Capita_Rupees"] / ev_econ["Per_Capita_Rupees"].iloc[0] * 100
fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(ev_econ["Year"], ev_econ["EV_index"], marker="o", label="EV registrations/sales (2014=100)")
ax.plot(ev_econ["Year"], ev_econ["GDP_index"], marker="o", label="GDP (2014=100)")
ax.plot(ev_econ["Year"], ev_econ["PCI_index"], marker="o", label="Per capita income (2014=100)")
ax.set_title("EV adoption vs GDP vs per capita income")
ax.set_xlabel("Year")
ax.set_ylabel("Index (2014 = 100)")
ax.grid(alpha=0.25)
ax.legend()
plt.close(fig)  # replaced by paper_graphs: 06_ev_gdp_per_capita_combined.png

ev_raw = pd.read_csv(
    DATA / "Objective_03_EV_Adoption_and_Economic_Transformation" / "ev.csv"
)
ev_raw["Year"] = pd.to_numeric(ev_raw["Year"], errors="coerce")
ev_post = ev_raw.groupby("Year", as_index=False)["EV_Sales_Quantity"].sum()
ev_post = ev_post[ev_post["Year"] >= 2022]
post = ev_post.rename(columns={"EV_Sales_Quantity": "EV_Registrations"})
econ_post = econ[["year", "gdp_usd_billion", "Petrol", "Diesel"]].rename(
    columns={"year": "Year", "gdp_usd_billion": "GDP_USD_Billion"}
)
post = post.merge(econ_post, on="Year", how="left")

fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(post["Year"], post["EV_Registrations"], marker="o", label="EV registrations/sales")
ax.plot(post["Year"], post["GDP_USD_Billion"], marker="o", label="GDP (USD billion; available 2022 only)")
ax.set_title("Post-2022 EV adoption (GDP and PCI unavailable)")
ax.text(0.01, 0.02,
        "GDP and per-capita-income observations in the supplied merged source end in 2021.",
        transform=ax.transAxes, fontsize=9)
ax.set_xlabel("Year")
ax.set_ylabel("Annual EV registrations/sales quantity")
ax.grid(alpha=0.25)
ax.legend()
save_plot(obj3_out / "02_ev_economic_factors", "09_ev_gdp_per_capita_from_2022.png")

post_norm = post.set_index("Year")
for column in ["EV_Registrations", "GDP_USD_Billion", "Petrol", "Diesel"]:
    series = post_norm[column].dropna()
    if series.empty:
        continue
    post_norm[f"{column}_index"] = post_norm[column] / series.iloc[0] * 100
fig, ax = plt.subplots(figsize=(12, 7))
for column, label in [
    ("EV_Registrations_index", "EV"),
    ("Petrol_index", "Petrol"),
    ("Diesel_index", "Diesel"),
    ("GDP_USD_Billion_index", "GDP"),
]:
    if column in post_norm.columns:
        ax.plot(post_norm.index, post_norm[column], marker="o", label=label)
ax.set_title("Petrol vs diesel consumption vs EV adoption vs GDP from 2022 onwards")
ax.set_xlabel("Year")
ax.set_ylabel("Index (2022 = 100 for available series)")
ax.grid(alpha=0.25)
ax.legend()
plt.close(fig)  # replaced by paper_graphs: 10_petrol_diesel_ev_gdp_post2022.png

heatmap(
    pd.read_csv(obj3_out / "03_ev_econometric_ml" / "13_model_dataset.csv")[
        ["EV_Registrations", "GDP_USD_Billion", "Per_Capita_Rupees"]
    ].rename(columns={"EV_Registrations": "EV adoption"}),
    "Correlation heatmap: EV adoption and economic indicators",
    obj3_out / "03_ev_econometric_ml" / "11_ev_economic_correlation_heatmap.png",
)

predictions = pd.read_csv(obj3_out / "03_ev_econometric_ml" / "16_ml_ev_predictions.csv")
models = predictions["Model"].drop_duplicates()
fig, axes = plt.subplots(1, len(models), figsize=(15, 5), sharey=True)
if len(models) == 1:
    axes = [axes]
for ax, model in zip(axes, models):
    subset = predictions[predictions["Model"] == model].sort_values("Year")
    ax.plot(subset["Year"], subset["Actual_EV_Registrations"], marker="o", label="Actual")
    ax.plot(subset["Year"], subset["Predicted_EV_Registrations"], marker="o", label="Predicted")
    ax.set_title(model)
    ax.set_xlabel("Year")
    ax.ticklabel_format(axis="y", style="plain")
    ax.grid(alpha=0.25)
axes[0].set_ylabel("EV registrations")
axes[-1].legend(loc="upper left")
fig.suptitle("Actual vs predicted EV adoption")
save_plot(obj3_out / "03_ev_econometric_ml", "12_actual_vs_predicted_ev_adoption.png")

performance = pd.read_csv(obj3_out / "03_ev_econometric_ml" / "16_ml_model_performance.csv")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].bar(performance["Model"], performance["MAE"], color="tab:blue")
axes[0].set_title("Mean absolute error")
axes[0].tick_params(axis="x", rotation=20)
axes[0].set_ylabel("EV registrations")
axes[1].bar(performance["Model"], performance["RMSE"], color="tab:orange")
axes[1].set_title("Root mean squared error")
axes[1].tick_params(axis="x", rotation=20)
axes[1].set_ylabel("EV registrations")
fig.suptitle("Machine learning model performance comparison")
save_plot(obj3_out / "03_ev_econometric_ml", "13_ml_model_performance_comparison.png")

impact = pd.read_csv(obj3_out / "05_economic_impact" / "21_22_23_energy_transition_sensitivity.csv")
scenario_column = "Scenario"
scenario_colors = {
    "Low — Conservative": "tab:blue",
    "Moderate — Baseline": "tab:orange",
    "High — Accelerated": "tab:red",
}

for fuel, filename, title in [
    ("Petrol_litres_displaced_proxy", "16_future_petrol_demand_scenario.png",
     "Future petrol demand avoided/displaced under EV adoption scenarios"),
    ("Diesel_litres_displaced_proxy", "17_future_diesel_demand_scenario.png",
     "Future diesel demand avoided/displaced under EV adoption scenarios"),
]:
    fig, ax = plt.subplots(figsize=(12, 7))
    for scenario, subset in impact.groupby(scenario_column):
        ax.plot(subset["Year"], subset[fuel] / 1e6, marker="o",
                label=scenario, color=scenario_colors.get(scenario))
    ax.set_title(title)
    ax.set_xlabel("Year")
    ax.set_ylabel("Annual litres displaced proxy (million)")
    ax.grid(alpha=0.25)
    ax.legend()
    save_plot(obj3_out / "05_economic_impact", filename)


# Refresh corrected selected publication figures.
from paper_graphs import build_paper_graphs
build_paper_graphs([2, 3, 5, 6])
