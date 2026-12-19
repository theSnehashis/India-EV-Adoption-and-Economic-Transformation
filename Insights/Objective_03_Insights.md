# Objective 3 — EV adoption and economic transformation

Sources: [Objective 3 code and notebooks](../Code/objective_03/). The EV field is named `EV_Sales_Quantity`; the source method should be confirmed before treating it as registrations or sales. The latest plotted year, 2024, is much lower than 2023 and may be incomplete or differently covered.

The economic comparisons and post-2022 graphs now include World Bank GDP and GNI-per-capita indicators through 2024. GNI per capita in current INR is used as the available national per-capita-income measure; it is not identical to India's official per-capita Net National Income. See the [supplemental source note](../Datasets/Objective_03_EV_Adoption_and_Economic_Transformation/World_Bank_India_Economic_Indicators_Source.txt). The EV total for 2024 remains a flagged endpoint because coverage may be incomplete.

## `01_EV_Adoption.ipynb`

| Saved figure | Insight |
|---|---|
| [Historical national EV registrations/sales](../Output/objective_03/01_ev_adoption/01_historical_ev_registrations.png) | The annual total increases from about 2,400 in 2014 to 1.53 million in 2023, apart from a 2020 dip. The 2024 value falls to 143,182; verify coverage before interpreting this as a market contraction. |
| [EV adoption by vehicle category](../Output/objective_03/01_ev_adoption/02_ev_category_trends.png) | Two- and three-wheelers account for most of the rise. Two-wheelers overtake three-wheelers by 2022 and reach about 857,000 in 2023, versus about 583,000 three-wheelers. The fall in every category in 2024 is consistent with the incomplete/different-coverage warning. |
| [Year-on-year EV registration growth](../Output/objective_03/01_ev_adoption/03_ev_annual_growth.png); [additional saved version](../Output/objective_03/01_ev_adoption/03_ev_growth_rates.png) | Growth is exceptionally high in early years from a very small base (about 539% in 2016), turns negative in 2020, then rebounds strongly in 2021–22. The approximately −91% 2024 result is not interpretable as a full-year decline unless the year is confirmed complete. The second PNG is a legacy version of the same annual-growth figure, not a separate analysis. |
| [Electric share of fuel-type registrations](../Output/objective_03/01_ev_adoption/04_ev_market_penetration.png) | The calculated Electric (BOV) share rises from about 0.012% in 2014 to 6.37% in 2023. This numerator and denominator come from the fuel-registration table, so the result is not interchangeable with shares calculated from the separate EV-sales dataset. |
| [Top states in the latest year](../Output/objective_03/01_ev_adoption/05_state_comparison.png) | In the 2024 source data, Uttar Pradesh ranks first (27,833), followed by Maharashtra (18,745) and Karnataka (14,191). This is an absolute-count ranking, not a per-capita adoption rate, and the year may be incomplete. |

## `02_EV_Economic_Factors.ipynb`

| Saved figure | Insight |
|---|---|
| [EV adoption vs GDP](../Output/objective_03/02_ev_economic_factors/06_ev_vs_gdp_usd_billion.png) | The refreshed scatter uses 2014–2023 EV observations and World Bank real GDP (constant 2015 US dollars), excluding the questionable 2024 EV endpoint. Pearson *r* ≈ 0.84 (*n* = 10); both series trend over time, so this is not causal evidence. |
| [EV adoption vs per-capita income](../Output/objective_03/02_ev_economic_factors/06_ev_vs_per_capita_rupees.png) | The refreshed scatter uses World Bank GNI per capita in current INR as the documented PCI proxy and EV observations for 2014–2023. Pearson *r* ≈ 0.88 (*n* = 10); the sample is short and nominal income trends upward. |
| [Historical per-capita income](../Output/objective_03/02_ev_economic_factors/05_historical_per_capita_income.png) | Shows GNI per capita in current INR from 2014–2024. This transparent national income measure is not identical to official Indian per-capita NNI and is not inflation-adjusted. |
| [EV adoption vs GDP vs per-capita income](../Output/objective_03/02_ev_economic_factors/06_ev_gdp_per_capita_combined.png) | Indexed series cover 2014–2024. The 2024 EV endpoint is unusually low and may be incomplete; indexing compares relative movement, not original units. |
| [EV, GDP and per-capita income from 2022](../Output/objective_03/02_ev_economic_factors/09_ev_gdp_per_capita_from_2022.png) | The three series are indexed to 2022=100 and cover 2022–2024. Only three years overlap; 2024 EV coverage may be incomplete. |
| [EV registrations vs GDP indexed trend](../Output/objective_03/02_ev_economic_factors/06A_ev_registrations_vs_gdp_indexed.png) | Both series are indexed to their base-year value (=100). EV registrations rise much faster than GDP in the displayed period, but the short, older sample and different underlying units make this a descriptive relative-trend comparison, not evidence of an economic effect. |
| [EV registrations vs per-capita-income indexed trend](../Output/objective_03/02_ev_economic_factors/06B_ev_registrations_vs_per_capita_income_indexed.png) | Both series are indexed to their base-year value (=100). EV registrations rise faster than the income series in the displayed period; this comparison of relative movement does not establish that income caused adoption. |
| [Petrol, diesel, EV adoption and real GDP from 2022](../Output/objective_03/02_ev_economic_factors/10_petrol_diesel_ev_gdp_post2022.png) | The four series are indexed to 2022=100 for 2022–2024. GDP uses constant 2015 US dollars; petroleum uses thousand metric tonnes. The 2024 EV value may be incomplete. |
| [Real GDP growth, 2022–2024](../Output/objective_03/02_ev_economic_factors/12_india_real_gdp_growth_2022_2024.png) | Reports World Bank annual real GDP growth rates for 2022–2024, giving economic context but not estimating the effect of EV adoption on GDP. |
| [EV sales vs operational public charging stations](../Output/objective_03/02_ev_economic_factors/11_ev_vs_charging_stations.png) | Across 29 matched states/territories, the displayed association is moderate and positive (Pearson *r* ≈ 0.59). It compares cumulative EV sales over the source observation period with a one-time current-station snapshot, so it cannot establish that charger counts caused adoption; population and state size may also explain part of the pattern. |
| [Operational public charging stations by state](../Output/objective_03/02_ev_economic_factors/11A_state_wise_operational_charging_stations.png) | Reported operational public charging-station counts vary across states. These absolute counts do not measure charger utilization, geographic access, or adequacy relative to population and EV numbers. |
| [EV sales by state](../Output/objective_03/02_ev_economic_factors/11B_state_wise_ev_sales.png) | The chart ranks state totals from the `EV_Sales_Quantity` field. It shows absolute source totals, not per-capita adoption; confirm whether the source records sales or registrations before labeling the measure more specifically. |

The notebook's purchase-price and other economic-factor evidence is presented as tables/data notes, not as additional saved graphs. Several requested factors lack dated, comparable series.

## `03_EV_Econometric_ML.ipynb`

The saved actual-versus-predicted and model-performance graphs retain the original local economic series and 2014–2021 sample; they were not refit with the supplemental World Bank data. They use four expanding-window test observations (2018–2021). ExtraTrees has lower MAE/RMSE than Ridge and RandomForest in this small test, but every reported log-scale R-squared is negative. Feature-importance and optional SHAP charts are exploratory and do not establish causal importance.

| Saved figure | Insight |
|---|---|
| [Actual vs predicted EV adoption](../Output/objective_03/03_ev_econometric_ml/12_actual_vs_predicted_ev_adoption.png) | The chart compares actual values with expanding-window one-step-ahead predictions for four test years (2018–2021). Forecast errors are visible and the test sample is very small; these results do not support reliable long-range prediction. |
| [ML model performance comparison](../Output/objective_03/03_ev_econometric_ml/13_ml_model_performance_comparison.png) | The saved four-observation test reports lower MAE/RMSE for ExtraTrees than Ridge and RandomForest, but all reported log-scale R-squared values are negative. Treat this as a small exploratory comparison, not a robust model ranking. |
| [Exploratory EV-adoption feature importance](../Output/objective_03/03_ev_econometric_ml/17_feature_importance.png) | The saved Random Forest assigns GDP a slightly higher importance than per-capita income. These model-specific scores, estimated from only a few annual observations, are not causal effects or stable rankings. |
| [Exploratory SHAP summary](../Output/objective_03/03_ev_econometric_ml/17_shap_summary.png) | The SHAP plot shows feature contributions for the fitted tree model; GDP has a broader displayed contribution range in this small sample. These model attributions are exploratory and do not establish causal effects. |
| [EV economic-factor correlation heatmap](../Output/objective_03/03_ev_econometric_ml/11_ev_economic_correlation_heatmap.png) | The heatmap summarizes pairwise correlations among EV adoption and economic variables in the original sample. The observations are few and the series trend over time, so coefficients are descriptive and potentially sensitive to shared trends. |

## `04_EV_Scenarios.ipynb`

| Saved figure | Insight |
|---|---|
| [Illustrative EV adoption scenarios](../Output/objective_03/04_ev_scenarios/18_19_20_three_scenarios.png) | Compounding the stated 10%, 20%, and 30% annual growth assumptions from the 2024 base produces approximately 409,000, 1.06 million, and 2.57 million annual registrations/sales in 2035, respectively. The widening gap is mathematical compounding, not a model-estimated forecast. The 2024 base itself needs a coverage check. |

## `05_Economic_Impact.ipynb`

The impact charts treat annual scenario registrations as a proxy for an active EV fleet and apply fixed driving, fuel-use, displacement-share, and price assumptions. Their magnitudes are sensitivities, not measured national savings.

| Saved figure | Insight |
|---|---|
| [Potential petrol and diesel displacement](../Output/objective_03/05_economic_impact/21_petroleum_displacement.png) | Under the assumptions, the 2035 annual displacement proxy ranges from about 229 million litres in the low scenario to 596 million in the moderate scenario and 1.44 billion in the high scenario. The lines separate because scenario registrations compound at different rates; they are not observed reductions in petroleum demand. |
| [Petrol demand under EV scenarios](../Output/objective_03/05_economic_impact/16_future_petrol_demand_scenario.png) | The chart applies the notebook's scenario assumptions to estimate petrol displacement across adoption paths. These are assumption-dependent sensitivities, not observed reductions or an independently estimated forecast of total petrol demand. |
| [Diesel demand under EV scenarios](../Output/objective_03/05_economic_impact/17_future_diesel_demand_scenario.png) | The chart applies the notebook's scenario assumptions to estimate diesel displacement across adoption paths. These are assumption-dependent sensitivities, not observed reductions or an independently estimated forecast of total diesel demand. |
| [EV electricity requirement](../Output/objective_03/05_economic_impact/23_ev_electricity_requirement.png) | The corresponding 2035 electricity-use proxy is about 0.61, 1.60, and 3.85 billion kWh/year for the low, moderate, and high scenarios. These values depend directly on assumed annual kilometres and EV efficiency and do not account for charging-time or grid constraints. |
| [Illustrative net annual energy-cost savings](../Output/objective_03/05_economic_impact/25_household_energy_cost_sensitivity.png) | The model's net annual energy-cost proxy rises to about ₹17.2 billion, ₹44.7 billion, and ₹107.8 billion in 2035 across the three scenarios. It subtracts assumed electricity cost from assumed avoided petrol/diesel spending; it is not household-level evidence and excludes vehicle purchase, financing, maintenance, infrastructure, and other system costs. |
| [Petrol, diesel, and EV history with 2035 scenario](../Output/objective_03/05_economic_impact/18_petrol_diesel_history_ev_forecast_2022_2035.png) | The figure shows complete-year petrol, diesel, and electric registrations through 2022 and an illustrative EV path through 2035, compounding the observed 2022 EV-registration baseline at 20% annually. The scenario is not validated; panels use separate scales and registrations are annual flows, not fleet stock. |

The notebook also produces crude-import and household-cost tables, but no separate chart for the import-exposure indicator.

## Overall reading

The descriptive charts support substantial recorded EV growth through 2023 and concentration in two- and three-wheelers, alongside associations with real GDP, per-capita income and charging infrastructure. The post-2022 integrated comparison now includes GDP and per-capita income indicators, but only for three years, and the 2024 EV endpoint needs validation. Scenario and impact charts compare explicit assumptions; they are not validated predictions, causal estimates, active-fleet counts, or realized savings. The separate 2022–2035 Fig. 7 forecast applies a 20% annual EV-registration growth assumption to the observed 2022 fuel-registration count and is illustrative.
