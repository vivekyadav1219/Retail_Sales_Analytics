import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from analytics import ROOT, DIMENSIONS, load_data, metrics, summarize, quality


def main():
    df = load_data(); reports=ROOT/'reports'; charts=ROOT/'charts'
    reports.mkdir(exist_ok=True); charts.mkdir(exist_ok=True)
    for dim in DIMENSIONS:
        table=summarize(df,dim)
        name='monthly_sales' if dim=='Month' else 'sales_by_'+dim.lower().replace(' ','_')
        table.to_csv(reports/f'{name}.csv',index=False)
        plot=table.head(10) if dim!='Month' else table
        fig,ax=plt.subplots(figsize=(10,5))
        if dim=='Month': ax.plot(plot[dim],plot.Sales,marker='o',color='#0f766e')
        else: ax.bar(plot[dim],plot.Sales,color='#0f766e')
        ax.set(title=f'Recorded sales by {dim}',ylabel='Sales (source units)'); ax.tick_params(axis='x',rotation=35); ax.ticklabel_format(axis='y',style='plain'); fig.tight_layout(); fig.savefig(charts/f'{name}.png',dpi=160); plt.close(fig)
    summary={'metrics':metrics(df),'quality':quality(df),'date_range':[str(df['Order Date'].min().date()),str(df['Order Date'].max().date())]}
    (reports/'summary.json').write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
    # Optional Excel export, generated from the same validated data.
    import pandas as pd
    with pd.ExcelWriter(reports/'retail_analysis.xlsx',engine='openpyxl') as writer:
        pd.DataFrame(list(metrics(df).items()),columns=['Metric','Value']).to_excel(writer,sheet_name='KPIs',index=False)
        df.to_excel(writer,sheet_name='Orders',index=False)
        for dim in DIMENSIONS: summarize(df,dim).to_excel(writer,sheet_name=dim,index=False)
        for ws in writer.book.worksheets:
            ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
            for cells in ws.columns:
                ws.column_dimensions[cells[0].column_letter].width=min(32,max(14,max(len(str(c.value or '')) for c in cells)+2))
if __name__=='__main__': main()
