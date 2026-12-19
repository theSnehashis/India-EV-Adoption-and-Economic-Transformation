"""Reproducible publication figures for the India EV research workspace."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
import shutil
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator, FixedLocator
from scipy.stats import pearsonr

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'Datasets'/'Objective_03_EV_Adoption_and_Economic_Transformation'
FIG=ROOT/'Output'/'Paper_Figures'
OUT=FIG/'data'
FIGURE_MAP={
 1: ('fig01_petrol_diesel_consumption.png','objective_01/01_petrol_diesel/05_petrol_diesel_comparison.png','01_petrol_diesel_fy.csv'),
 2: ('fig02_petrol_diesel_real_gdp.png','objective_01/02_economic_relationship/07_petrol_diesel_gdp_combined.png','02_petrol_diesel_real_gdp_fy.csv'),
 3: ('fig03_vehicle_registrations_fuel_types.png','objective_02/01_fuel_registration/05_petrol_diesel_ev_registrations.png','03_fuel_type_registrations_fy.csv'),
 4: ('fig04_ev_adoption_india.png','objective_03/01_ev_adoption/01_historical_ev_registrations.png','04_official_ev_registrations_fy.csv'),
 5: ('fig05_ev_gdp_per_capita_income.png','objective_03/02_ev_economic_factors/06_ev_gdp_per_capita_combined.png','05_ev_gdp_gni_fy.csv'),
 6: ('fig06_post_2022_petrol_diesel_ev_gdp.png','objective_03/02_ev_economic_factors/10_petrol_diesel_ev_gdp_post2022.png','06_post_2022_energy_transition_fy.csv'),
 7: ('fig07_ev_adoption_scenarios.png','objective_03/04_ev_scenarios/18_19_20_three_scenarios.png','07_ev_scenarios_fy.csv'),
}

FIG.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
NAVY='#174B78'
ORANGE='#BA5B21'
EV='#147F71'
GDP='#74489B'
GNI='#A24861'
DARK='#233747'
GRAY='#576775'
STYLE={
'font.family':'DejaVu Sans','font.size':11,'axes.labelsize':12,
'axes.titlesize':15,'axes.titleweight':'bold','axes.labelcolor':DARK,
'axes.edgecolor':'#9AA8B4','axes.linewidth':0.8,'xtick.color':DARK,
'ytick.color':DARK,'xtick.labelsize':10,'ytick.labelsize':10,
'legend.fontsize':10,'text.color':DARK,'figure.dpi':120,'savefig.dpi':300,
'axes.spines.top':False,'axes.spines.right':False,
'axes.grid':True,'grid.color':'#E4E9EE','grid.linewidth':0.7,
'axes.axisbelow':True,'axes.grid.axis':'y','legend.frameon':False,
}
def fy_label(y):
    return f'{int(y)}-{(int(y)+1)%100:02d}'
def selected_full_fy(df,group='FY_start',date='date'):
    # A fiscal year qualifies only if all 12 distinct monthly observations exist.
    return df.groupby(group)[date].nunique().loc[lambda s:s==12].index
def write_csv(df,name):
    copy=df.copy()
    copy.insert(0,'Financial_year',copy.index.map(fy_label))
    canonical=OUT/name
    copy.to_csv(canonical,index_label='FY_start',float_format='%.9g')
    for _, original, data_name in FIGURE_MAP.values():
        if name==data_name:
            dest=(ROOT/'Output'/original).parent / ('paper_'+name)
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(canonical,dest)
def idx(df):
    assert (df.iloc[0]>0).all()
    return df.div(df.iloc[0])*100
def init(title, ylabel, size=(9,5.3), xlabel='Financial year (April-March)'):
    fig, ax=plt.subplots(figsize=size)
    fig.subplots_adjust(left=.155,right=.96,bottom=.285,top=.85)
    ax.set_title(title,loc='left',pad=14)
    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel,labelpad=9)
    return fig,ax
def axis_years(ax, years, every=1, rotate=0, pad=.3):
    years=np.array(years,dtype=int)
    ticks=list(years[::every])
    if years[-1]!=ticks[-1]:ticks.append(years[-1])
    ax.set_xticks(ticks,[fy_label(v) for v in ticks],rotation=rotate,ha='right' if rotate else 'center')
    ax.set_xlim(years[0]-pad,years[-1]+pad)
def line(ax,x,y,label,color,marker='o',ls='-',ms=4):
    return ax.plot(x,y, label=label,color=color,lw=2.2,marker=marker,ms=ms,linestyle=ls,markeredgecolor='white',markeredgewidth=.4)[0]
def finish(fig,name,note):
    fig.text(.155,.033,note,fontsize=8.7,color=GRAY,va='bottom',ha='left',linespacing=1.3)
    canonical=FIG/name
    fig.savefig(canonical,facecolor='white',dpi=300)
    for png, original, _ in FIGURE_MAP.values():
        if name==png:
            dest=ROOT/'Output'/original
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(canonical,dest)
    plt.close(fig)


def build_paper_graphs(numbers=None):
    """Generate selected figures, save original PNG aliases + tables, return paths."""
    numbers=set(range(1,8) if numbers is None else numbers)
    if not numbers or not numbers.issubset(FIGURE_MAP):
        raise ValueError("Choose figure numbers 1 through 7.")
    with plt.rc_context(STYLE):
        # Petroleum: raw workbook field is labelled metric tonne, but its numerical scale
        # matches TMT; checked against PPAC ICR 2024-25. Convert TMT to MMT by dividing by 1000.
        p=pd.read_excel(SRC/'Domestic Consumption of Petroleum Product in India by PPAC (FY1998-99 to FY2024-25).xlsx')
        p=p[p.PRODUCTS.isin(['MS','HSD'])].copy()
        p['date']=pd.to_datetime(dict(year=p.Year,month=p.Month,day=1))
        p['FY_start']=p.Year-(p.Month<4).astype(int)
        assert p['Financial Year'].eq(p.FY_start.map(fy_label)).all()
        assert not p.duplicated(['PRODUCTS','date']).any()
        col='Consumption in Metric Tonne'
        assert p[col].notna().all() and (p[col]>=0).all()
        counts=p.groupby(['FY_start','PRODUCTS']).date.nunique().unstack()
        complete_fy=counts.index[(counts==12).all(axis=1)]
        pet=p[p.FY_start.isin(complete_fy)].pivot_table(index='FY_start',columns='PRODUCTS',values=col,aggfunc='sum').rename(columns={'MS':'Petrol_TMT','HSD':'Diesel_TMT'})[['Petrol_TMT','Diesel_TMT']].sort_index()
        assert list(pet.index)==list(range(1998,2025))
        assert pet.loc[2024].tolist()==[40004,91406]
        pet['Petrol_MMT']=pet.Petrol_TMT/1000
        pet['Diesel_MMT']=pet.Diesel_TMT/1000
        pet['Petrol_growth_pct']=pet.Petrol_TMT.pct_change().mul(100)
        pet['Diesel_growth_pct']=pet.Diesel_TMT.pct_change().mul(100)

        # World Development Indicators: India's national accounts are FY-based.
        # WDI's year label is the calendar year in which most of the FY falls (FY start).
        w=pd.read_csv(SRC/'World_Bank_India_Economic_Indicators.csv').rename(columns={'Year':'FY_start'}).set_index('FY_start').sort_index()
        assert w.index.is_unique
        eco=pet.join(w[['GDP_real_2015_USD_billion','GDP_real_growth_pct','GNI_per_capita_current_INR']],how='inner')
        assert len(eco)==27 and eco[['GDP_real_2015_USD_billion','GNI_per_capita_current_INR']].notna().all().all()

        # Figure 1
        write_csv(pet,'01_petrol_diesel_fy.csv')
        if 1 in numbers:
            fig,ax=init('Petrol and diesel consumption in India','Consumption (million metric tonnes)')
            line(ax,pet.index,pet.Petrol_MMT,'Petrol',NAVY)
            line(ax,pet.index,pet.Diesel_MMT,'Diesel',ORANGE,'s')
            axis_years(ax,pet.index,4,rotate=30)
            ax.set_ylim(0,103); ax.yaxis.set_major_locator(MultipleLocator(20))
            ax.legend(loc='upper left',ncol=2)
            for c,color in [('Petrol_MMT',NAVY),('Diesel_MMT',ORANGE)]:
                v=pet[c].iloc[-1];ax.annotate(f'{v:.2f}',(2024,v),xytext=(-8,11),textcoords='offset points',ha='right',color=color,fontweight='bold')
            finish(fig,'fig01_petrol_diesel_consumption.png','Source: supplied PPAC monthly workbook; complete FYs only. TMT scale cross-checked against PPAC\nIndustry Consumption Review, FY 2024-25; converted to million metric tonnes.')

        # Figure 2
        f2=eco[['Petrol_TMT','Diesel_TMT','GDP_real_2015_USD_billion']].copy()
        f2idx=idx(f2)
        f2idx.columns=['Petrol_index','Diesel_index','Real_GDP_index']
        write_csv(f2.join(f2idx), '02_petrol_diesel_real_gdp_fy.csv')
        if 2 in numbers:
            fig,ax=init('Petroleum consumption and real GDP','Index (FY 1998-99 = 100)')
            for c,label,color,mark in [('Petrol_index','Petrol',NAVY,'o'),('Diesel_index','Diesel',ORANGE,'s'),('Real_GDP_index','Real GDP',GDP,'^')]:
                line(ax,f2idx.index,f2idx[c],label,color,mark)
            axis_years(ax,f2idx.index,4,rotate=30)
            ax.axhline(100,color='#9AA8B4',lw=.8,ls='--');ax.set_ylim(0,None)
            ax.legend(loc='upper left',ncol=3)
            finish(fig,'fig02_petrol_diesel_real_gdp.png','Sources: supplied PPAC workbook and World Bank WDI (real GDP, constant 2015 US dollars).\nAll series aligned to financial years; indexed levels show co-movement, not causal effects.')

        # Figure 3: retain the original monthly registration file and make full FY totals.
        # Do not disguise the unknown original VAHAN extraction/filter metadata.
        r=pd.read_csv(SRC/'Fuel type Registration of Vehicles.csv')
        r['date']=pd.to_datetime(r.Month,format='%b-%y')
        assert r.date.is_unique
        r['FY_start']=r.date.dt.year-(r.date.dt.month<4).astype(int)
        reg_cols=['PETROL','DIESEL','ELECTRIC(BOV)']
        assert r[reg_cols].notna().all().all() and (r[reg_cols]>=0).all().all()
        full=selected_full_fy(r)
        reg=r[r.FY_start.isin(full)].groupby('FY_start')[reg_cols].sum().rename(columns={'PETROL':'Petrol_registrations','DIESEL':'Diesel_registrations','ELECTRIC(BOV)':'Electric_BOV_registrations'})
        assert list(reg.index)==list(range(2014,2023))
        write_csv(reg,'03_fuel_type_registrations_fy.csv')
        if 3 in numbers:
            fig,ax=init('Recorded vehicle registrations by fuel type','New registrations (log scale)')
            for c,label,color,mark in [('Petrol_registrations','Petrol',NAVY,'o'),('Diesel_registrations','Diesel',ORANGE,'s'),('Electric_BOV_registrations','Electric (BOV)',EV,'^')]:
                line(ax,reg.index,reg[c],label,color,mark,ms=5)
            axis_years(ax,reg.index,1,rotate=30)
            ax.set_yscale('log');ax.set_ylim(1000,4e7)
            ax.yaxis.set_major_locator(FixedLocator([1000,10000,100000,1000000,10000000]))
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_: f'{x/100000:,.0f} lakh' if x>=100000 else f'{x:,.0f}'))
            ax.legend(loc='center left',bbox_to_anchor=(.01,.52))
            finish(fig,'fig03_vehicle_registrations_fuel_types.png','Source: supplied fuel-type registration extract; original VAHAN filters and coverage unconfirmed.\nOnly PETROL, DIESEL and ELECTRIC(BOV) categories and complete FYs; other fuel types excluded.')

        # Official EV series transcribed directly from PIB/MHI tables, in lakh as published.
        ev=pd.read_csv(SRC/'Official_VAHAN_EV_Registrations_FY.csv').set_index('FY_start').sort_index()
        assert list(ev.index)==list(range(2014,2025))
        assert ev.loc[2024,'EV_registrations_lakh']==19.68
        assert ev.EV_registrations_lakh.gt(0).all()
        evs=ev[['EV_registrations_lakh']].copy()
        evs['EV_growth_pct']=evs.EV_registrations_lakh.pct_change().mul(100)
        # Figure 4
        write_csv(evs,'04_official_ev_registrations_fy.csv')
        if 4 in numbers:
            fig,ax=init('Electric vehicle adoption in India','New EV registrations (lakh)')
            ax.bar(evs.index,evs.EV_registrations_lakh,color=EV,width=.68,edgecolor='white',linewidth=.6,zorder=3)
            axis_years(ax,evs.index,1,rotate=30,pad=.55)
            ax.set_ylim(0,23);ax.yaxis.set_major_locator(MultipleLocator(5))
            for y in [2014,2019,2020,2022,2023,2024]:
                v=evs.loc[y,'EV_registrations_lakh']
                ax.annotate(f'{v:.2f}',(y,v),textcoords='offset points',xytext=(0,6),ha='center',fontsize=10,color=EV,fontweight='bold')
            finish(fig,'fig04_ev_adoption_india.png','Sources: MHI/PIB releases 11 Mar 2025 and 10 Mar 2026 (VAHAN Portal).\nRegistration flows in lakh, at published precision; not the active EV fleet.')

        # Figure 5: indexed, logarithmic y axis clearly labelled. GDP and GNI use matched FYs.
        f5=evs[['EV_registrations_lakh']].join(w[['GDP_real_2015_USD_billion','GNI_per_capita_current_INR']],how='inner')
        assert len(f5)==11 and not f5.isna().any().any()
        f5idx=idx(f5)
        f5idx.columns=['EV_index','Real_GDP_index','GNI_per_capita_index']
        write_csv(f5.join(f5idx),'05_ev_gdp_gni_fy.csv')
        if 5 in numbers:
            fig,ax=init('EV adoption, real GDP and per-capita income','Index (FY 2014-15 = 100; log scale)')
            line(ax,f5idx.index,f5idx.EV_index,'EV registrations',EV,'o')
            line(ax,f5idx.index,f5idx.Real_GDP_index,'Real GDP',GDP,'^',ls='--')
            line(ax,f5idx.index,f5idx.GNI_per_capita_index,'GNI per capita (nominal INR)',GNI,'D')
            ax.set_yscale('log')
            ax.set_ylim(80,160000)
            ax.yaxis.set_major_locator(FixedLocator([100,1000,10000,100000]))
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_: f'{x:,.0f}'))
            axis_years(ax,f5idx.index,1,rotate=30)
            ax.legend(loc='upper left',fontsize=10)
            finish(fig,'fig05_ev_gdp_per_capita_income.png','Sources: MHI/PIB (VAHAN) and supplied World Bank WDI. GNI per capita in current INR is an income\nproxy, not official per-capita NNI. Log scale accommodates rapid EV growth; no causal inference.')

        # Figure 6: three matched and complete financial years; official updated EV observation.
        f6=eco.loc[2022:2024,['Petrol_TMT','Diesel_TMT','GDP_real_2015_USD_billion']].join(evs[['EV_registrations_lakh']])
        assert len(f6)==3 and not f6.isna().any().any()
        f6idx=idx(f6);f6idx.columns=['Petrol_index','Diesel_index','Real_GDP_index','EV_index']
        write_csv(f6.join(f6idx),'06_post_2022_energy_transition_fy.csv')
        if 6 in numbers:
            fig,ax=init('Petroleum, EV adoption and real GDP since FY 2022-23','Index (FY 2022-23 = 100)')
            for c,label,color,mark,ls in [('Petrol_index','Petrol',NAVY,'o','-'),('Diesel_index','Diesel',ORANGE,'s','--'),('EV_index','EV registrations',EV,'D','-'),('Real_GDP_index','Real GDP',GDP,'^','-.')]:
                line(ax,f6idx.index,f6idx[c],label,color,mark,ls,ms=7)
            axis_years(ax,f6idx.index,1,pad=.10)
            ax.set_ylim(92,180);ax.legend(loc='upper left',ncol=2)
            finish(fig,'fig06_post_2022_petrol_diesel_ev_gdp.png','Sources: supplied PPAC and World Bank WDI, MHI/PIB (VAHAN). Three complete and matched FYs.\nRelative movements are descriptive; they do not establish the impact of EV adoption on GDP or fuel use.')

        # Figure 7: transparent constant annual growth scenarios; base = latest complete official FY.
        base_year=int(evs.index.max());base=float(evs.EV_registrations_lakh.iloc[-1])
        years=np.arange(base_year,2036)
        rates={'Low_5pct':.05,'Moderate_10pct':.10,'High_15pct':.15}
        sc=pd.DataFrame({k:base*(1+g)**(years-base_year) for k,g in rates.items()},index=years)
        sc.insert(0,'Observed_base_lakh',np.where(years==base_year,base,np.nan))
        sc.index.name='FY_start'
        write_csv(sc,'07_ev_scenarios_fy.csv')
        if 7 in numbers:
            fig,ax=init('Illustrative EV adoption scenarios','Annual EV registrations (lakh)')
            for c,label,color,mark,ls in [('Low_5pct','Low: 5% growth',NAVY,'o','--'),('Moderate_10pct','Moderate: 10%',ORANGE,'s','--'),('High_15pct','High: 15%',EV,'^','--')]:
                line(ax,sc.index,sc[c],label,color,mark,ls,ms=4)
            ax.plot([base_year],[base],marker='o',color=DARK,lw=0,ms=8,label='Observed FY 2024-25',zorder=5)
            axis_years(ax,sc.index,every=2,rotate=30,pad=.3)
            ax.set_ylim(0,sc.High_15pct.iloc[-1]*1.14)
            ax.legend(loc='upper left',ncol=2,fontsize=10)
            for c,color in [('Low_5pct',NAVY),('Moderate_10pct',ORANGE),('High_15pct',EV)]:
                v=sc[c].iloc[-1];ax.annotate(f'{v:.1f}',(2035,v),xytext=(-7,8),textcoords='offset points',ha='right',color=color,fontweight='bold')
            finish(fig,'fig07_ev_adoption_scenarios.png','Observed base: 19.68 lakh registrations in FY 2024-25 (MHI/PIB). Growth rates are assumptions.\nFuture lines are arithmetic scenarios, not forecasts, policy targets or confidence intervals.')

        # Recalculate descriptive correlations on the same financial years. Output explicit scope/samples.
        def corr_row(label,x,y):
            v=pd.concat([x.rename('x'),y.rename('y')],axis=1).dropna()
            rr,pv=pearsonr(v.x,v.y)
            return {'relationship':label,'first_FY':fy_label(v.index[0]),'last_FY':fy_label(v.index[-1]),'n':len(v),'Pearson_r':rr,'p_value_unadjusted':pv}
        records=[]
        for fuel in ['Petrol','Diesel']:
            records.append(corr_row(f'{fuel} consumption vs real GDP (levels)',eco[fuel+'_TMT'],eco.GDP_real_2015_USD_billion))
            records.append(corr_row(f'{fuel} growth vs real GDP growth',eco[fuel+'_growth_pct'],eco.GDP_real_growth_pct))
            mask=~eco.index.isin([2020,2021])
            records.append(corr_row(f'{fuel} growth vs real GDP growth (exclude FY 2020-21 & 2021-22)',eco.loc[mask,fuel+'_growth_pct'],eco.loc[mask,'GDP_real_growth_pct']))
        for econ in ['GDP_real_2015_USD_billion','GNI_per_capita_current_INR']:
            records.append(corr_row(f'Official EV registrations vs {econ} (levels)',f5.EV_registrations_lakh,f5[econ]))
            records.append(corr_row(f'Official EV registrations vs {econ} (first differences)',f5.EV_registrations_lakh.diff(),f5[econ].diff()))
            records.append(corr_row(f'Official EV registrations growth vs {econ} growth',f5.EV_registrations_lakh.pct_change(),f5[econ].pct_change()))
        pd.DataFrame(records).to_csv(OUT/'aligned_descriptive_correlations.csv',index=False,float_format='%.9g')


        if 1 in numbers:
            tab=pet.reset_index()
            tab.insert(1,'Financial_year',tab.FY_start.map(fy_label))
            tab['diesel_to_petrol_ratio']=tab.Diesel_TMT/tab.Petrol_TMT
            folder=ROOT/'Output/objective_01/01_petrol_diesel'
            tab.to_csv(folder/'05_petrol_diesel_comparison.csv',index=False)
            tab.to_excel(folder/'05_petrol_diesel_comparison.xlsx',index=False)
        if 4 in numbers:
            shutil.copyfile(OUT/'04_official_ev_registrations_fy.csv',ROOT/'Output/objective_03/01_ev_adoption/01_national_ev_registrations.csv')
        if 7 in numbers:
            shutil.copyfile(OUT/'07_ev_scenarios_fy.csv',ROOT/'Output/objective_03/04_ev_scenarios/18_19_20_ev_adoption_scenarios.csv')
        return {n: {'image': FIG/FIGURE_MAP[n][0], 'original_image':ROOT/'Output'/FIGURE_MAP[n][1],
                    'table':OUT/FIGURE_MAP[n][2]} for n in sorted(numbers)}

def show_paper_graph(number):
    """Generate exactly one plot and display its table and image in Jupyter."""
    from IPython.display import display, Image
    result=build_paper_graphs([number])[number]
    print(f"Figure {number}: corrected financial-year data")
    display(pd.read_csv(result['table']))
    display(Image(filename=str(result['image'])))
    print("Saved figure:",result['image'])
    print("Original graph updated:",result['original_image'])
    return result

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('figures',nargs='*',type=int,help='Figure numbers; default all 7')
    for number, paths in build_paper_graphs(parser.parse_args().figures or None).items():
        print(f"Figure {number}: {paths['image']}")
