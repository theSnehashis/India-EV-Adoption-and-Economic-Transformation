"""Shared helpers for Objective 2 vehicle registration and fuel-transition analysis."""
from pathlib import Path
import zipfile, warnings, re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parents[1]
OUTPUT = PROJECT_ROOT / "Output" / "objective_02"
DATA_DIR = PROJECT_ROOT / "Datasets" / "Objective_02_Vehicle_Registrations_and_Fuel_Transition"
ARCHIVE = DATA_DIR / "Objective_02_Vehicle_Registrations_and_Fuel_Transition.zip"

def ensure_dirs():
    OUTPUT.mkdir(exist_ok=True)
    for folder in ["01_fuel_registration", "02_fuel_transition",
                   "03_vehicle_petroleum", "04_transport_demand"]:
        (OUTPUT / folder).mkdir(parents=True, exist_ok=True)

def find_member(pattern):
    """Find a supplied file in data/, project root, or the attached ZIP archive."""
    candidates = list(DATA_DIR.rglob("*")) + list(ROOT.glob("*"))
    for p in candidates:
        if p.is_file() and pattern.lower() in p.name.lower():
            return p
    if ARCHIVE.exists():
        with zipfile.ZipFile(ARCHIVE) as z:
            matches = [n for n in z.namelist() if pattern.lower() in Path(n).name.lower()]
            if matches:
                return (ARCHIVE, matches[0])
    raise FileNotFoundError(f"Could not find a file matching: {pattern}")

def read_supplied(pattern, **kwargs):
    found = find_member(pattern)
    if isinstance(found, tuple):
        with zipfile.ZipFile(found[0]) as z:
            raw = z.read(found[1])
        import io
        name = found[1].lower()
        if name.endswith(".xlsx"):
            return pd.read_excel(io.BytesIO(raw), **kwargs)
        return pd.read_csv(io.BytesIO(raw), **kwargs)
    if found.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(found, **kwargs)
    return pd.read_csv(found, **kwargs)

def numeric(series):
    """Convert numbers stored with commas or blanks into numeric values."""
    return pd.to_numeric(series.astype(str).str.replace(",", "", regex=False)
                         .str.replace(" ", "", regex=False).replace({"": np.nan, "nan": np.nan}), errors="coerce")

def save_table(df, folder, filename):
    """Save a table as CSV and print the output path."""
    path = OUTPUT / folder / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=True, encoding="utf-8-sig")
    print(f"Saved table: {path}")
    return path


def save_plot(folder, filename):
    """Display the chart in the notebook first, then save it as a PNG."""
    path = OUTPUT / folder / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.gcf()
    fig.tight_layout()

    # The chart is rendered in the cell output before it is saved.
    display(fig)

    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved chart: {path}")
    return path

def tidy_monthly_fuel_registrations():
    """Monthly India-wide fuel registrations, supplied as month x fuel columns."""
    df = read_supplied("Fuel type Registration of Vehicles.csv")
    df.columns = [str(c).strip() for c in df.columns]
    df["Date"] = pd.to_datetime(df["Month"], format="%b-%y", errors="coerce")
    fuel_cols = [c for c in df.columns if c not in ["Month", "Date"]]
    for c in fuel_cols:
        df[c] = numeric(df[c])
    df = df.dropna(subset=["Date"]).sort_values("Date")
    return df, fuel_cols

def fuel_groups(df):
    """Aggregate fuel columns into research fuel groups; mixed fuels remain separate."""
    mapping = {
        "Petrol": ["PETROL"],
        "Diesel": ["DIESEL"],
        "Electric": ["ELECTRIC(BOV)"],
        "CNG": ["CNG ONLY"],
        "Hybrid": ["PETROL/HYBRID", "DIESEL/HYBRID"],
        "Petrol-CNG blend": ["PETROL/CNG"],
        "Other/unknown": ["NOT APPLICABLE", "LPG ONLY", "ETHANOL", "PETROL/ETHANOL",
                          "PETROL/LPG", "SOLAR", "FUEL CELL HYDROGEN", "LNG",
                          "METHANOL", "DUAL DIESEL/CNG", "DUAL DIESEL/LNG"]
    }
    out = pd.DataFrame({"Date": df["Date"]})
    for label, cols in mapping.items():
        present = [c for c in cols if c in df.columns]
        out[label] = df[present].sum(axis=1, min_count=1) if present else np.nan
    return out

def annualize_monthly(df, value_cols):
    x = df.copy()
    x["Year"] = x["Date"].dt.year
    return x.groupby("Year")[value_cols].sum(min_count=1).reset_index()


def annual_vehicle_registrations():
    """Build annual registration totals for the research fuel groups."""
    monthly_raw, _ = tidy_monthly_fuel_registrations()
    monthly = fuel_groups(monthly_raw)
    annual = annualize_monthly(monthly, [c for c in monthly.columns if c != "Date"])
    return annual.rename(columns={
        "Petrol": "Petrol_vehicle_registrations",
        "Diesel": "Diesel_vehicle_registrations",
        "Electric": "Electric_vehicle_registrations",
        "CNG": "CNG_vehicle_registrations",
        "Hybrid": "Hybrid_vehicle_registrations",
    })


def load_annual_petroleum_consumption():
    """Load Objective 1 annual consumption output or a compatible supplied CSV."""
    output_file = (PROJECT_ROOT / "Output" / "objective_01" / "01_petrol_diesel"
                   / "02_india_annual_petrol_diesel.csv")
    petroleum = None
    if output_file.is_file():
        petroleum = pd.read_csv(output_file)
        print("Loaded Objective 1 annual petroleum output:", output_file)
    else:
        for candidate in ["annual_petrol_diesel_consumption.csv",
                          "annual_petroleum_consumption.csv",
                          "petrol_diesel_annual.csv",
                          "petroleum_consumption_annual.csv"]:
            try:
                petroleum = read_supplied(candidate)
                print("Loaded petroleum consumption file:", candidate)
                break
            except FileNotFoundError:
                continue
    if petroleum is None:
        return None

    column_names = {str(c).strip().lower(): c for c in petroleum.columns}
    long_columns = {"year", "fuel", "quantity_000_mt"}
    if long_columns.issubset(column_names):
        petroleum = petroleum.rename(columns={
            column_names["year"]: "Year",
            column_names["fuel"]: "Fuel",
            column_names["quantity_000_mt"]: "Consumption",
        })
        petroleum["Year"] = pd.to_numeric(petroleum["Year"], errors="coerce")
        petroleum["Fuel"] = petroleum["Fuel"].astype(str).str.strip().str.lower()
        petroleum["Consumption"] = numeric(petroleum["Consumption"])
        petroleum = (petroleum.pivot_table(index="Year", columns="Fuel", values="Consumption", aggfunc="sum")
                     .rename(columns={"petrol": "Petrol_consumption", "diesel": "Diesel_consumption"})
                     .reset_index())
        petroleum.columns.name = None

    year_col = next((c for c in petroleum.columns
                     if str(c).strip().lower() in ["year", "calendar_year"]), None)
    if year_col is None:
        raise ValueError("Petroleum file needs a Year column.")
    petrol_col = next((c for c in petroleum.columns if "petrol" in str(c).lower()), None)
    diesel_col = next((c for c in petroleum.columns if "diesel" in str(c).lower()), None)
    if petrol_col is None or diesel_col is None:
        raise ValueError("Could not identify petrol and diesel consumption columns.")

    petroleum = petroleum.rename(columns={
        year_col: "Year",
        petrol_col: "Petrol_consumption",
        diesel_col: "Diesel_consumption",
    })
    petroleum["Year"] = pd.to_numeric(petroleum["Year"], errors="coerce")
    petroleum["Petrol_consumption"] = numeric(petroleum["Petrol_consumption"])
    petroleum["Diesel_consumption"] = numeric(petroleum["Diesel_consumption"])
    return petroleum.dropna(subset=["Year"])[
        ["Year", "Petrol_consumption", "Diesel_consumption"]
    ]


def merge_registration_petroleum(annual_reg, petroleum):
    """Join annual vehicle registrations to annual petrol/diesel consumption."""
    merged = annual_reg.merge(
        petroleum[["Year", "Petrol_consumption", "Diesel_consumption"]],
        on="Year",
        how="inner",
    )
    save_table(merged.set_index("Year"), "03_vehicle_petroleum",
               "registration_consumption_merged.csv")
    return merged


def growth_table(df, year_col, value_cols):
    x = df.sort_values(year_col).copy()
    for c in value_cols:
        x[c + "_growth_pct"] = x[c].pct_change(fill_method=None) * 100
    return x

def classify_vehicle_class(label):
    s = str(label).upper()
    if "TWO WHEELER" in s or "M-CYCLE" in s or "MOPED" in s:
        return "Two-wheelers"
    if "THREE WHEELER" in s or "E-RICKSHAW" in s:
        return "Three-wheelers"
    if any(k in s for k in ["GOODS", "BUS", "HEAVY", "MEDIUM", "TRACTOR", "TRAILER"]):
        return "Commercial / goods / bus"
    if any(k in s for k in ["MOTOR CAR", "LIGHT MOTOR", "PASSENGER", "FOUR WHEELER", "MOTOR CAB"]):
        return "Passenger / four-wheelers"
    return "Other"

def wb_fuel_financial_year():
    df = read_supplied("fuel_financial year.csv")
    first = df.columns[0]
    df = df.rename(columns={first: "Fuel"})
    df["Fuel"] = df["Fuel"].astype(str).str.strip()
    year_cols = [c for c in df.columns if re.match(r"^\d{4}-\d{4}$", str(c))]
    long = df.melt(id_vars="Fuel", value_vars=year_cols, var_name="Financial_Year", value_name="Registrations")
    long["Registrations"] = numeric(long["Registrations"])
    return long

def wb_vehicle_category_fy():
    df = read_supplied("vehicle category_ financial yr.csv")
    first = df.columns[0]
    df = df.rename(columns={first: "Vehicle_Category"})
    year_cols = [c for c in df.columns if re.match(r"^\d{4}-\d{4}$", str(c))]
    long = df.melt(id_vars="Vehicle_Category", value_vars=year_cols,
                   var_name="Financial_Year", value_name="Registrations")
    long["Registrations"] = numeric(long["Registrations"])
    long["Broad_Category"] = long["Vehicle_Category"].map(classify_vehicle_class)
    return long

def wb_fuel_category_matrix():
    df = read_supplied("Fuel and Vehicle Category Data.csv")
    first = df.columns[0]
    df = df.rename(columns={first: "Fuel"})
    value_cols = [c for c in df.columns if c != "Fuel" and c != "Total"]
    for c in value_cols:
        df[c] = numeric(df[c])
    return df

def optional_petroleum_consumption():
    """Try to locate Objective 1 petroleum workbook/CSV if placed beside this project."""
    patterns = ["Petrol_Diesel", "petroleum_consumption", "Domestic Consumption"]
    for pat in patterns:
        try:
            return read_supplied(pat)
        except FileNotFoundError:
            pass
    return None

def safe_corr_plot(x, y, xlabel, ylabel, title, folder, filename, year=None):
    cols = {"x": x, "y": y}
    if year is not None:
        cols["year"] = year
    tmp = pd.DataFrame(cols).dropna()
    if len(tmp) < 3:
        print(f"Not enough overlapping observations for {title}; found {len(tmp)}.")
        return None
    r = tmp["x"].corr(tmp["y"])
    plt.figure(figsize=(9, 5))
    if year is not None:
        tmp = tmp.sort_values("year")
        base_yr = int(tmp["year"].iloc[0])
        x_idx = tmp["x"] / tmp["x"].iloc[0] * 100.0
        y_idx = tmp["y"] / tmp["y"].iloc[0] * 100.0
        plt.plot(tmp["year"], x_idx, marker="o", linewidth=2.2, label=f"{xlabel} ({base_yr}=100)")
        plt.plot(tmp["year"], y_idx, marker="s", linewidth=2.2, linestyle="--", label=f"{ylabel} ({base_yr}=100)")
        plt.xlabel("Year")
        plt.ylabel(f"Index ({base_yr} = 100)")
        plt.legend(frameon=False)
    else:
        tmp = tmp.sort_values("x")
        plt.plot(tmp["x"], tmp["y"], marker="o", linewidth=2, markersize=6)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.title(f"{title} (Pearson r={r:.3f})")
    save_plot(folder, filename)
    return r
