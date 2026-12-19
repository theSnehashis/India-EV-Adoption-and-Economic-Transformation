# Objective 1 — Petroleum consumption and economic growth

Sources: [Objective 1 code and notebooks](../Code/objective_01/). Petroleum charts use calendar-year totals derived from monthly data where noted; the West Bengal chart uses financial years.

The GDP historical series and GDP comparison graphs were refreshed with World Bank World Development Indicators through 2024. The downloaded data snapshot and indicator definitions are documented in [the supplemental source note](../Datasets/Objective_03_EV_Adoption_and_Economic_Transformation/World_Bank_India_Economic_Indicators_Source.txt). Other indicators retain their original source coverage.

## `01_Petrol_Diesel.ipynb`

| Saved figure | Insight |
|---|---|
| [Annual petrol consumption](../Output/objective_01/01_petrol_diesel/output_petrol_historical.png) | National petrol consumption generally rises over the series, with a marked interruption around 2020 and recovery thereafter. The plotted level reaches a high in 2024. |
| [Annual diesel consumption](../Output/objective_01/01_petrol_diesel/output_diesel_historical.png) | Diesel consumption is consistently above petrol consumption and trends upward over the long run, with a 2020 dip and a new high in 2024. |
| [Monthly petrol consumption](../Output/objective_01/01_petrol_diesel/output_petrol_monthly_trend.png) | Month-to-month variation sits on top of a long-run upward trend. The monthly series covers April 1998–March 2025, so the first and last calendar years are partial. |
| [Monthly diesel consumption](../Output/objective_01/01_petrol_diesel/output_diesel_monthly_trend.png) | Diesel has the same broad upward trajectory and short-run fluctuations, at substantially higher monthly volumes than petrol. The last calendar year in the series is partial. |
| [Petrol and diesel comparison](../Output/objective_01/01_petrol_diesel/05_petrol_diesel_comparison.png) | Both fuels rise over the period, but petrol grows faster relative to diesel: the diesel-to-petrol ratio falls from about 6.7 in 1998 to 2.3 in 2024. The sharp 2025 fall is not comparable with full years because only January–March 2025 are present. |
<!-- | [West Bengal petrol and diesel consumption](../Output/objective_01/01_petrol_diesel/06_west_bengal_comparison.png) | In financial-year data, both series rise overall from 2008–09 to 2025–26. Diesel remains higher throughout; the last financial-year value should be checked for completeness before comparison. This state series is not directly aligned to the national calendar-year series. |
| [Monthly seasonal patterns](../Output/objective_01/01_petrol_diesel/12_monthly_seasonal_patterns.png) | Average consumption is grouped by calendar month across the available monthly record. The chart describes average within-year variation; it is not a formal seasonal decomposition or an explanation of its causes. |
| [Annual petrol and diesel growth](../Output/objective_01/01_petrol_diesel/14_annual_petrol_diesel_growth.png) | Year-on-year percentage changes show the pandemic-period contraction and subsequent recovery. Growth rates depend on the comparison year; partial first/last calendar years should not be compared with complete annual totals. |

## `02_Economic_Relationship.ipynb`

The six scatter plots use overlapping annual observations. The correlations below come from the corresponding pairwise test table; the WPI variable is a fuel-related commodity proxy, not a retail petrol or diesel price.

| Saved figure | Insight |
|---|---|
| [Petrol consumption vs GDP](../Output/objective_01/02_economic_relationship/output_petrol_gdp.png) | The refreshed series show a strong positive association (Pearson *r* ≈ 0.99, *n* = 27, 1998–2024) with World Bank GDP in current US dollars. Both variables trend upward over time; this does not establish that GDP growth caused higher consumption. |
| [Diesel consumption vs GDP](../Output/objective_01/02_economic_relationship/output_diesel_gdp.png) | The refreshed series show a strong positive association (Pearson *r* ≈ 0.97, *n* = 27, 1998–2024), with the same common-trend and omitted-factor caveats. |
| [Petrol consumption vs WPI fuel proxy](../Output/objective_01/02_economic_relationship/output_petrol_wpi_fuel.png) | The relationship is positive but modest (Pearson *r* ≈ 0.49, *n* = 10) and not statistically persuasive in the pairwise test. Do not interpret the proxy as a direct retail-price effect. |
| [Diesel consumption vs WPI fuel proxy](../Output/objective_01/02_economic_relationship/output_diesel_wpi_fuel.png) | The points are more dispersed than in the GDP plots (Pearson *r* ≈ 0.35, *n* = 10); the pairwise test does not establish a reliable linear relationship. |
| [Petrol consumption vs USD/INR](../Output/objective_01/02_economic_relationship/output_petrol_USD_INR.png) | A positive association appears in the overlapping years (Pearson *r* ≈ 0.75, *n* = 20). Exchange rate and time trend may be confounded; this does not imply currency depreciation raises petrol consumption. |
| [Diesel consumption vs USD/INR](../Output/objective_01/02_economic_relationship/output_diesel_USD_INR.png) | The association is weaker (Pearson *r* ≈ 0.44, *n* = 20); its Pearson *p*-value is approximately 0.05, making the result borderline and sensitive to the small sample and specification. |
| [Petrol consumption and GDP trends](../Output/objective_01/02_economic_relationship/output_petrol_gdp_time_series.png) | The dual-axis time series shows both annual series over their overlapping years. Because the axes have different units and scales and both series trend over time, visual co-movement is descriptive, not evidence that GDP causes petrol consumption. |
| [Diesel consumption and GDP trends](../Output/objective_01/02_economic_relationship/output_diesel_gdp_time_series.png) | The dual-axis time series compares annual diesel consumption with GDP over their overlapping years. The separate scales and shared time trend prevent a causal or elasticity interpretation. |
| [Petrol consumption and WPI fuel-proxy trends](../Output/objective_01/02_economic_relationship/output_petrol_wpi_fuel_time_series.png) | The dual-axis chart compares petrol consumption with the fuel-related WPI proxy over available paired years. WPI is not a retail petrol price or CPI inflation, and the chart does not estimate price elasticity. |
| [Diesel consumption and WPI fuel-proxy trends](../Output/objective_01/02_economic_relationship/output_diesel_wpi_fuel_time_series.png) | The dual-axis chart compares diesel consumption with the fuel-related WPI proxy over available paired years. WPI is not a retail diesel price or CPI inflation, and the chart does not estimate price elasticity. |
| [Petrol consumption and USD/INR trends](../Output/objective_01/02_economic_relationship/output_petrol_USD_INR_time_series.png) | Petrol consumption and the annual average exchange rate are plotted on separate axes over their overlap. Their different units and common time trend mean that visual co-movement is not evidence of an exchange-rate effect. |
| [Diesel consumption and USD/INR trends](../Output/objective_01/02_economic_relationship/output_diesel_USD_INR_time_series.png) | Diesel consumption and the annual average exchange rate are plotted on separate axes over their overlap. Their different units and common time trend mean that visual co-movement is not evidence of an exchange-rate effect. |
| [Petroleum consumption vs retail fuel prices](../Output/objective_01/02_economic_relationship/09_petroleum_vs_retail_fuel_prices.png) | The chart juxtaposes national consumption and annual averages of dated retail-price observations across included cities. Price coverage is shorter and geographically different; the plot does not estimate price elasticity. |
| [Petroleum consumption vs WPI fuel proxy](../Output/objective_01/02_economic_relationship/10_petroleum_vs_inflation_proxy.png) | The chart compares petrol and diesel consumption with the fuel-related WPI proxy over the short overlap. The proxy is neither CPI inflation nor a direct retail fuel price, so interpret the comparison cautiously. |
| [Petrol, diesel, and GDP indexed trends](../Output/objective_01/02_economic_relationship/07_petrol_diesel_gdp_combined.png) | Petrol, diesel, and current-USD GDP are indexed to their first common year (1998=100) through 2024. The common upward movement is descriptive and does not establish that GDP caused fuel-consumption growth. |

## `03_Correlation_Stationarity.ipynb`

The notebook plots annual series separately and provides correlation and ADF/KPSS results on its original local-source sample. The workspace also includes a refreshed correlation heatmap using World Bank GDP; pairwise overlaps differ by indicator. The original stationarity tests and ARDL/ECM readiness assessment have not been rerun with the supplemental GDP series.

| Saved figure | Insight |
|---|---|
| [Diesel annual series](../Output/objective_01/03_correlation_stationarity/series_Diesel.png) | Diesel consumption has a strong long-run upward pattern, interrupted by a visible 2020 decline. The level-series ADF/KPSS results are consistent with non-stationarity; do not treat its level correlation with other trending series as a causal result. |
| [GDP annual series](../Output/objective_01/03_correlation_stationarity/series_gdp_usd_billion.png) | The refreshed World Bank GDP-in-current-US-dollars series extends through 2024, rises over the long run, and has a visible 2020 decline. Nominal GDP levels trend strongly and should not be assumed stationary. |
| [Petrol annual series](../Output/objective_01/03_correlation_stationarity/series_Petrol.png) | Petrol consumption generally increases, with a pandemic-period dip. The level-series tests indicate non-stationarity; first-difference tests are not uniformly decisive given the small annual samples. |
| [USD/INR annual series](../Output/objective_01/03_correlation_stationarity/series_USD_INR.png) | The annual exchange-rate series trends upward over its available years, meaning more rupees per US dollar (rupee depreciation). ADF and KPSS both support stationarity after first differencing in the saved test table. |
| [WPI fuel-proxy annual series](../Output/objective_01/03_correlation_stationarity/series_wpi_fuel.png) | The short, gappy proxy series varies and rises in its later observations; its very small overlap limits trend and stationarity conclusions. In particular, a non-rejection in a sample of only a few observations is not proof of stationarity. |
| [Petroleum and economic-indicator correlation heatmap](../Output/objective_01/03_correlation_stationarity/13_correlation_heatmap.png) | The heatmap displays pairwise correlations among fuel consumption, GDP, USD/INR, and the WPI fuel proxy. Pairwise sample sizes differ with indicator coverage; strong level correlations may reflect shared trends and do not establish causality. |

## `04_Cointegration_ARDL_ECM.ipynb`

No graph was generated. The saved model-status table says both Petrol and Diesel specifications were skipped because only 16 complete annual observations/regressors were available. There are therefore no ARDL/ECM coefficient or diagnostic plots to interpret.

## Overall reading

Petroleum consumption and GDP share strong upward trends, while petrol has grown faster relative to diesel over the full period. GDP coverage is extended to 2024 from a documented World Bank source; USD/INR and WPI overlaps remain shorter and uneven. Non-stationary levels and shared trends make simple level correlations potentially spurious. Treat associations as descriptive. The planned ARDL/ECM models remain unestimated because of insufficient complete observations for the specifications.
