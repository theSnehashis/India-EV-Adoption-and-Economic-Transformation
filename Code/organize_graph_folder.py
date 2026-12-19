from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Output"

OUTPUT_NAME_OVERRIDES = {
    "output_petrol_historical.png": "01_historical_petrol_consumption.png",
    "output_diesel_historical.png": "02_historical_diesel_consumption.png",
    "05_petrol_diesel_comparison.png": "03_petrol_vs_diesel_consumption.png",
    "14_annual_petrol_diesel_growth.png": "04_annual_petrol_diesel_growth.png",
    "series_gdp_usd_billion.png": "05_historical_gdp_trend.png",
    "07_petrol_diesel_gdp_combined.png": "06_petrol_vs_diesel_vs_gdp.png",
    "output_petrol_gdp.png": "07_petrol_consumption_vs_gdp.png",
    "output_diesel_gdp.png": "08_diesel_consumption_vs_gdp.png",
    "09_petroleum_vs_retail_fuel_prices.png": "09_petroleum_consumption_vs_retail_fuel_prices.png",
    "10_petroleum_vs_inflation_proxy.png": "10_petroleum_consumption_vs_inflation_proxy.png",
    "output_petrol_USD_INR.png": "11_petrol_consumption_vs_usd_inr.png",
    "output_diesel_USD_INR.png": "11_diesel_consumption_vs_usd_inr.png",
    "12_monthly_seasonal_patterns.png": "12_monthly_seasonal_patterns.png",
    "13_correlation_heatmap.png": "13_petroleum_economic_correlation_heatmap.png",
    "02_petrol_annual.png": "01_historical_petrol_vehicle_registrations.png",
    "02_diesel_annual.png": "02_historical_diesel_vehicle_registrations.png",
    "02_electric_annual.png": "03_historical_ev_vehicle_registrations.png",
    "05_petrol_diesel_ev_registrations.png": "04_petrol_vs_diesel_vs_ev_registrations.png",
    "05_petrol_diesel_ev_cng_hybrid_registrations.png": "05_petrol_diesel_ev_cng_hybrid_registrations.png",
    "03_fuel_category_growth.png": "06_annual_fuel_registration_growth.png",
    "08_fuel_shares.png": "07_fuel_registration_market_share.png",
    "09_conventional_vs_ev_registrations.png": "08_conventional_vs_ev_registrations.png",
    "13_petrol_registration_vs_consumption.png": "09_petrol_registration_vs_petrol_consumption.png",
    "14_diesel_registration_vs_consumption.png": "10_diesel_registration_vs_diesel_consumption.png",
    "15_ev_vs_petrol_consumption.png": "11_ev_vs_petrol_consumption.png",
    "15_ev_vs_diesel_consumption.png": "11_ev_vs_diesel_consumption.png",
    "12_registration_petroleum_correlation_heatmap.png": "12_vehicle_registration_petroleum_correlation_heatmap.png",
    "01_historical_ev_registrations.png": "01_historical_ev_adoption.png",
    "03_ev_annual_growth.png": "02_ev_adoption_annual_growth.png",
    "04_ev_market_penetration.png": "03_ev_market_penetration.png",
    "05_historical_per_capita_income.png": "05_historical_per_capita_income.png",
    "06_ev_gdp_per_capita_combined.png": "06_ev_adoption_vs_gdp_vs_per_capita_income.png",
    "06_ev_vs_gdp_usd_billion.png": "07_ev_adoption_vs_gdp.png",
    "06_ev_vs_per_capita_rupees.png": "08_ev_adoption_vs_per_capita_income.png",
    "09_ev_gdp_per_capita_from_2022.png": "09_ev_vs_gdp_vs_per_capita_income_from_2022.png",
    "10_petrol_diesel_ev_gdp_post2022.png": "10_petrol_vs_diesel_vs_ev_vs_gdp_from_2022.png",
    "11_ev_economic_correlation_heatmap.png": "11_ev_adoption_economic_correlation_heatmap.png",
    "12_actual_vs_predicted_ev_adoption.png": "12_actual_vs_predicted_ev_adoption.png",
    "13_ml_model_performance_comparison.png": "13_ml_model_performance_comparison.png",
    "17_feature_importance.png": "14_feature_importance_of_ev_adoption_factors.png",
    "17_shap_summary.png": "14_shap_feature_importance.png",
    "18_19_20_three_scenarios.png": "15_future_ev_adoption_low_moderate_high_scenarios.png",
    "16_future_petrol_demand_scenario.png": "16_future_petrol_demand_by_ev_scenario.png",
    "17_future_diesel_demand_scenario.png": "17_future_diesel_demand_by_ev_scenario.png",
}

OBJECTIVES = [
    ("objective_01", "Objective_01"),
    ("objective_02", "Objective_02"),
    ("objective_03", "Objective_03"),
]

OUTPUT.mkdir(parents=True, exist_ok=True)
manifest = []

for source_folder, target_folder in OBJECTIVES:
    source = OUTPUT / source_folder

    used_names = set()
    files = sorted(
        path for path in source.rglob("*.png")
        if ".ipynb_checkpoints" not in path.parts
    )

    for path in files:
        name = OUTPUT_NAME_OVERRIDES.get(path.name, path.name)
        if name in used_names:
            stem = path.stem
            suffix = 2
            name = f"{stem}_{suffix}{path.suffix}"
            while name in used_names:
                suffix += 1
                name = f"{stem}_{suffix}{path.suffix}"
        used_names.add(name)
        manifest.append((target_folder, name, str(path.relative_to(ROOT))))

manifest_path = OUTPUT / "Graph_Manifest.txt"
with open(manifest_path, "w", encoding="utf-8") as handle:
    handle.write("EV India Research - Output Graph Manifest\n")
    handle.write("=========================================\n\n")
    for folder in ("Objective_01", "Objective_02", "Objective_03"):
        handle.write(folder + "\n")
        handle.write("-" * len(folder) + "\n")
        for target_folder, name, source in manifest:
            if target_folder == folder:
                handle.write(f"{name} <- {source}\n")
        handle.write("\n")

print("Updated manifest:", manifest_path)
for source_folder, target_folder in OBJECTIVES:
    count = len([
        p for p in (OUTPUT / source_folder).rglob("*.png")
        if ".ipynb_checkpoints" not in p.parts
    ])
    print(target_folder, count)
