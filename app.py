import streamlit as st
import plotly.express as px
from analytics import load_data, metrics, summarize, quality, filter_data

st.set_page_config(page_title='Retail Sales Intelligence',page_icon='📊',layout='wide')
@st.cache_data
def get_data(): return load_data()
try: df=get_data()
except (ValueError, OSError) as exc:
    st.error(f'Data could not be loaded: {exc}'); st.stop()
st.title('Retail Sales Intelligence')
st.caption('2025 retail order analysis • Recorded sales in source units • Interactive portfolio dashboard')
st.sidebar.header('Explore the data')
dates=st.sidebar.date_input('Order date range',value=(df['Order Date'].min().date(),df['Order Date'].max().date()),min_value=df['Order Date'].min().date(),max_value=df['Order Date'].max().date())
if len(dates)!=2: st.info('Select both start and end dates.'); st.stop()
selections={c:st.sidebar.multiselect(c,sorted(df[c].unique()),placeholder='All') for c in ['Region','City','Category','Product','Payment Mode']}
view=filter_data(df,*dates,selections)
if view.empty: st.warning('No matching orders. Change your filters.'); st.stop()
m=metrics(view)
for col,(label,val) in zip(st.columns(4),m.items()): col.metric(label,f'{val:,.2f}' if label in ['Sales','Average order value'] else f'{val:,}')

def bar(dim,limit=None):
    t=summarize(view,dim)
    if limit: t=t.head(limit)
    fig=px.bar(t,x='Sales',y=dim,orientation='h',color_discrete_sequence=['#0f766e'],hover_data={'Sales Share %':':.2f'})
    fig.update_yaxes(autorange='reversed'); fig.update_layout(height=390,margin=dict(l=10,r=10,t=15,b=10)); st.plotly_chart(fig,use_container_width=True)

a,b,c,d=st.tabs(['Overview','Products & geography','Payments & orders','Data quality'])
with a:
    st.subheader('Monthly sales trend'); t=summarize(view,'Month')
    st.plotly_chart(px.line(t,x='Month',y='Sales',markers=True),use_container_width=True)
    l,r=st.columns(2)
    with l: st.subheader('Category performance'); bar('Category')
    with r: st.subheader('Regional performance'); bar('Region')
    top=summarize(view,'Category').iloc[0]; peak=t.loc[t.Sales.idxmax()]
    st.info(f"In this selection, {top['Category']} contributes {top['Sales Share %']:.2f}% of recorded sales. Peak observed month: {peak['Month']} ({peak.Sales:,.0f}). Partial months may be included.")
with b:
    l,r=st.columns(2)
    with l: st.subheader('Top 10 products'); bar('Product',10)
    with r: st.subheader('Top 10 cities'); bar('City',10)
    st.dataframe(summarize(view,'Product'),use_container_width=True,hide_index=True)
with c:
    st.subheader('Payment method contribution'); bar('Payment Mode')
    st.subheader('Order records'); st.dataframe(view,use_container_width=True,hide_index=True)
    st.download_button('Download filtered orders',view.to_csv(index=False).encode('utf-8'),'filtered_orders.csv','text/csv')
with d:
    st.subheader('Full dataset validation'); st.json(quality(df))
    st.caption('Sales are preserved as recorded. Reconciliation allows rounding differences up to 0.50. Currency, provenance and cost data are not documented; profit is not calculated.')
