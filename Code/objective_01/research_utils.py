
from pathlib import Path
import re, warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parents[1]
DATA_DIR = PROJECT_ROOT / "Datasets" / "Objective_01_Petroleum_Consumption_and_Economic_Growth"
OUTPUT_DIR = PROJECT_ROOT / "Output" / "objective_01"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def find_file(fragment):
    matches = list(DATA_DIR.glob("*"))
    hits = [p for p in matches if fragment.lower() in p.name.lower()]
    return hits[0] if hits else None

def save_table(df, folder, name):
    """Save a table as CSV and Excel, and report the generated file paths."""
    folder.mkdir(parents=True, exist_ok=True)
    csv_path = folder / f"{name}.csv"
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"Saved CSV: {csv_path}")

    try:
        excel_path = folder / f"{name}.xlsx"
        df.to_excel(excel_path, index=False)
        print(f"Saved Excel: {excel_path}")
    except Exception as exc:
        print(f"Excel export skipped for {name}: {exc}")

    return csv_path


def save_fig(folder, name):
    """Display the current chart in the notebook, then save it as a PNG."""
    folder.mkdir(parents=True, exist_ok=True)
    fig = plt.gcf()
    fig.tight_layout()

    # Display the figure as this cell's output before writing it to disk.
    display(fig)

    image_path = folder / f"{name}.png"
    fig.savefig(image_path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved chart: {image_path}")
    return image_path

def load_ppac_monthly():
    """National monthly PPAC product consumption. Units in supplied file: 000 metric tonnes."""
    p = find_file("Domestic Consumption of Petroleum Product")
    if p is None:
        p = find_file("petroleum_consumption_clean.csv")
        if p is None: return pd.DataFrame()
        d = pd.read_csv(p)
        d["date"] = pd.to_datetime(d["date"], errors="coerce")
        d["product"] = d["products"].astype(str).str.upper()
        d["quantity_000_mt"] = pd.to_numeric(d["quantity_000_metric_tonnes"], errors="coerce")
        return d[["date","product","quantity_000_mt"]].dropna(subset=["date"])
    d = pd.read_excel(p)
    d.columns = [str(c).strip() for c in d.columns]
    product = next((c for c in d.columns if c.lower()=="products"), None)
    year = next((c for c in d.columns if c.lower()=="year"), None)
    month = next((c for c in d.columns if c.lower()=="month"), None)
    qty = next((c for c in d.columns if "consumption" in c.lower() and ("metric" in c.lower() or "tonne" in c.lower())), None)
    if not all([product,year,month,qty]): return pd.DataFrame()
    d["date"] = pd.to_datetime(dict(year=pd.to_numeric(d[year],errors="coerce"),
                                    month=pd.to_numeric(d[month],errors="coerce"),day=1), errors="coerce")
    d["product"] = d[product].astype(str).str.upper().str.strip()
    d["quantity_000_mt"] = pd.to_numeric(d[qty], errors="coerce")
    return d[["date","product","quantity_000_mt"]].dropna(subset=["date","quantity_000_mt"])

def load_wb_statewise():
    p = find_file("Petrol and diesel consumption.xlsx")
    if p is None: return pd.DataFrame()
    out=[]
    xls=pd.ExcelFile(p)
    for sheet, product in [("PT_Cons_Statewise MS","MS"),("PT_Cons_Statewise HSD","HSD")]:
        if sheet not in xls.sheet_names: continue
        raw=pd.read_excel(p,sheet_name=sheet,header=None)
        header_idx=next((i for i,row in raw.iterrows() if str(row.iloc[0]).strip().upper()=="STATE/UT"),None)
        if header_idx is None: continue
        d=raw.iloc[header_idx+1:].copy()
        d.columns=[str(x).strip() for x in raw.iloc[header_idx].tolist()]
        state_col=d.columns[0]
        d=d[d[state_col].astype(str).str.upper().str.contains("WEST BENGAL",na=False)]
        if d.empty: continue
        row=d.iloc[0]
        for col,val in row.items():
            if re.match(r"^\d{4}-\d{2}$",str(col)) and pd.notna(val):
                out.append({"financial_year":str(col),"product":product,"consumption_000_mt":pd.to_numeric(val,errors="coerce")})
    return pd.DataFrame(out)

def load_exchange_annual():
    p=find_file("Historical Data.csv")
    if p is None: return pd.DataFrame()
    d=pd.read_csv(p)
    datecol=next((c for c in d.columns if c.lower()=="date"),None)
    inr=next((c for c in d.columns if "inr" in c.lower()),None)
    if not datecol or not inr: return pd.DataFrame()
    d["date"]=pd.to_datetime(d[datecol],dayfirst=True,errors="coerce")
    d["USD_INR"]=pd.to_numeric(d[inr],errors="coerce")
    return d.dropna(subset=["date"]).set_index("date")["USD_INR"].resample("YS").mean().rename_axis("date").reset_index().assign(year=lambda x:x.date.dt.year)

def load_india_gdp():
    p=find_file("India_GDP_1960-2022.csv")
    if p is None: return pd.DataFrame()
    raw=pd.read_csv(p,header=None)
    # Dataset has a title row followed by a header row.
    header=next((i for i in range(min(8,len(raw))) if raw.iloc[i].astype(str).str.contains("Year",case=False).any()),None)
    if header is None: return pd.DataFrame()
    d=raw.iloc[header+1:].copy()
    d.columns=[str(x).strip() for x in raw.iloc[header]]
    yearcol=next((c for c in d.columns if str(c).lower()=="year"),None)
    gdpcol=next((c for c in d.columns if "billion" in str(c).lower()),None)
    if not yearcol or not gdpcol: return pd.DataFrame()
    return pd.DataFrame({"year":pd.to_numeric(d[yearcol],errors="coerce"),
                         "gdp_usd_billion":pd.to_numeric(d[gdpcol],errors="coerce")}).dropna()

def load_wpi_annual():
    p=find_file("INDIAN_GOVT_WHOLESALE_PRICE_INDEX.csv")
    if p is None: return pd.DataFrame()
    d=pd.read_csv(p)
    # The file is a commodity-wide index matrix. Extract petroleum/fuel-related rows and annual columns.
    name=next((c for c in d.columns if c.upper()=="COMM_NAME"),None)
    if name is None: return pd.DataFrame()
    mask=d[name].astype(str).str.contains("petrol|diesel|fuel|mineral oil|high speed",case=False,na=False)
    sub=d.loc[mask].copy()
    if sub.empty: return pd.DataFrame()
    annual_cols=[c for c in sub.columns if re.fullmatch(r"INDEX\d{4}",str(c))]
    if not annual_cols: return pd.DataFrame()
    vals=sub[annual_cols].apply(pd.to_numeric,errors="coerce").mean()
    return pd.DataFrame({"year":[int(c.replace("INDEX","")) for c in annual_cols],"wpi_fuel":vals.values})

def national_petrol_diesel():
    d=load_ppac_monthly()
    if d.empty: return d
    # PPAC product nomenclature: MS = Motor Spirit (petrol), HSD = High Speed Diesel.
    d=d[d["product"].isin(["MS","HSD"])].copy()
    d["fuel"]=d["product"].map({"MS":"Petrol","HSD":"Diesel"})
    d["year"]=d.date.dt.year
    d["month"]=d.date.dt.month
    return d

def add_growth(df, group="fuel", value="quantity_000_mt", date="date"):
    df=df.sort_values([group,date]).copy()
    df["growth_pct"]=df.groupby(group)[value].pct_change(fill_method=None)*100
    return df

def wb_gsdp():
    p=find_file("GSDP, constant prices")
    if p is None: return pd.DataFrame()
    xls=pd.ExcelFile(p); parts=[]
    for sh in xls.sheet_names:
        raw=pd.read_excel(p,sheet_name=sh,header=None)
        # Locate year header row and West Bengal row.
        h=next((i for i in range(len(raw)) if raw.iloc[i].astype(str).str.fullmatch(r"\d{4}-\d{2}").any()),None)
        if h is None: continue
        years=[str(v) for v in raw.iloc[h].tolist()]
        for _,r in raw.iloc[h+1:].iterrows():
            if "WEST BENGAL" in str(r.iloc[1]).upper():
                for j,y in enumerate(years):
                    if re.fullmatch(r"\d{4}-\d{2}",y):
                        parts.append({"financial_year":y,"gsdp_constant_lakh":pd.to_numeric(r.iloc[j],errors="coerce")})
    return pd.DataFrame(parts).dropna() if parts else pd.DataFrame()
