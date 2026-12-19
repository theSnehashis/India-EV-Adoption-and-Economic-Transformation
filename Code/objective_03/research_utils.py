"""Shared utilities for Objective 3 EV adoption and economic transformation analysis."""
from pathlib import Path
import zipfile, io, re, warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

ROOT=Path(__file__).resolve().parent
PROJECT_ROOT=ROOT.parents[1]
DATA=PROJECT_ROOT/"Datasets"/"Objective_03_EV_Adoption_and_Economic_Transformation"
ARCHIVE=DATA/"Objective_03_EV_Adoption_and_Economic_Transformation.zip"
OUT=PROJECT_ROOT/"Output"/"objective_03"

def setup():
    for f in ["01_ev_adoption","02_ev_economic_factors","03_ev_econometric_ml",
              "04_ev_scenarios","05_economic_impact"]:
        (OUT/f).mkdir(parents=True,exist_ok=True)

def read_file(pattern, **kwargs):
    # Search extracted data first, then archive.
    for p in list(DATA.rglob("*"))+list(ROOT.glob("*")):
        if p.is_file() and pattern.lower() in p.name.lower() and p.name!="source_datasets.zip":
            if p.suffix.lower()==".xlsx": return pd.read_excel(p,**kwargs)
            if p.suffix.lower()==".csv": return pd.read_csv(p,**kwargs)
    with zipfile.ZipFile(ARCHIVE) as z:
        matches=[n for n in z.namelist() if pattern.lower() in Path(n).name.lower()]
        if not matches: raise FileNotFoundError(pattern)
        name=matches[0]; raw=z.read(name)
        if name.lower().endswith(".xlsx"): return pd.read_excel(io.BytesIO(raw),**kwargs)
        if name.lower().endswith(".csv"): return pd.read_csv(io.BytesIO(raw),**kwargs)
    raise FileNotFoundError(pattern)

def num(s):
    return pd.to_numeric(s.astype(str).str.replace(",","",regex=False).str.strip(),errors="coerce")

def save_table(df, folder, name):
    """Save a table as CSV and print the generated file path."""
    path = OUT / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"Saved table: {path}")
    return path


def save_plot(folder, name):
    """Display the chart in the notebook first, then save it as a PNG."""
    path = OUT / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.gcf()
    fig.tight_layout()

    # Render the figure in the notebook cell before saving the image file.
    display(fig)

    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved chart: {path}")
    return path

def ev_data():
    d=read_file("ev.csv")
    d["Date"]=pd.to_datetime(d["Date"],errors="coerce")
    d["EV_Sales_Quantity"]=num(d["EV_Sales_Quantity"])
    d=d.dropna(subset=["Date","EV_Sales_Quantity","State"])
    d["Year"]=d["Date"].dt.year
    return d

def ev_national_year():
    d=ev_data()
    return d.groupby("Year",as_index=False)["EV_Sales_Quantity"].sum().rename(columns={"EV_Sales_Quantity":"EV_Registrations"})

def fuel_registration_year():
    d=read_file("Fuel type Registration of Vehicles.csv")
    d["Date"]=pd.to_datetime(d["Month"],format="%b-%y",errors="coerce")
    for c in d.columns:
        if c not in ["Month","Date"]: d[c]=num(d[c])
    d=d.dropna(subset=["Date"])
    d["Year"]=d.Date.dt.year
    cols=[c for c in d.columns if c not in ["Month","Date","Year"]]
    return d.groupby("Year",as_index=False)[cols].sum(min_count=1)

def gdp_data():
    d=read_file("India_GDP_1960-2022.csv",header=None)
    # Supplied file has a title/header row followed by Year/GDP/Per-capita/Growth.
    d=d.iloc[1:].copy()
    d.columns=["Source_Index","Year","GDP_USD_Billion","Per_Capita_Rupees","GDP_Growth_pct"]
    d["Year"]=num(d["Year"])
    for c in ["GDP_USD_Billion","Per_Capita_Rupees","GDP_Growth_pct"]: d[c]=num(d[c])
    return d.dropna(subset=["Year"]).assign(Year=lambda x:x.Year.astype(int))

def ev_cat_year():
    d=ev_data()
    return d.groupby(["Year","Vehicle_Category"],as_index=False)["EV_Sales_Quantity"].sum()

def safe_corr(x,y,label,folder,filename,labels=None):
    import textwrap
    cols={"x":pd.to_numeric(x,errors="coerce"),"y":pd.to_numeric(y,errors="coerce")}
    if labels is not None:
        cols["label"]=pd.Series(labels).astype(str)
    t=pd.DataFrame(cols).dropna()
    if len(t)<3:
        print(f"Insufficient overlapping observations for {label}: n={len(t)}")
        return np.nan
    r=t.x.corr(t.y)
    if labels is not None:
        top=t.sort_values("y",ascending=True).tail(15)
        fig,axes=plt.subplots(1,2,figsize=(13,6.2),sharey=True)
        axes[0].barh(top["label"],top["y"],color="#00866A",alpha=0.9)
        axes[0].set_title("EV Sales Quantity")
        axes[0].set_xlabel("EV sales")
        axes[0].grid(axis="x",alpha=0.3)
        axes[1].barh(top["label"],top["x"],color="#0072B2",alpha=0.9)
        axes[1].set_title("Operational Public Charging Stations")
        axes[1].set_xlabel("Charging stations")
        axes[1].grid(axis="x",alpha=0.3)
        fig.suptitle(textwrap.fill(f"Top 15 States: {label} (Pearson r={r:.3f}, n={len(t)})",width=78),fontsize=12,fontweight="bold")
        save_plot(folder,filename)
        return r
    t=t.sort_values("x")
    plt.figure(figsize=(8,5))
    plt.plot(t.x,t.y,marker="o",linewidth=2,markersize=6)
    plt.grid(True,alpha=0.3)
    plt.title(textwrap.fill(f"{label} (Pearson r={r:.3f}, n={len(t)})", width=65))
    plt.xlabel("EV adoption indicator")
    plt.ylabel(textwrap.fill(label, width=38))
    save_plot(folder,filename)
    return r
