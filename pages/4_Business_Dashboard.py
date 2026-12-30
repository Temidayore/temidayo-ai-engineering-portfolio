import streamlit as st, numpy as np, pandas as pd, plotly.express as px
st.set_page_config(page_title="Business Dashboard",page_icon="📊",layout="wide")
st.title("📊 Business Intelligence Dashboard")
st.warning("All records are generated sample data.")
@st.cache_data
def make():
 r=np.random.default_rng(41); n=900
 sales=r.integers(1,12,n)*r.choice([18,25,42,65,90,130,210],n)*r.uniform(.8,1.25,n)
 return pd.DataFrame({"date":pd.date_range("2025-01-01","2025-12-31",periods=n),"region":r.choice(["North","South","East","West"],n),"segment":r.choice(["Consumer","Corporate","Small Business"],n),"sales":sales.round(2),"profit":(sales*r.uniform(.1,.45,n)).round(2)})
df=make(); regions=st.multiselect("Region",df.region.unique(),default=list(df.region.unique())); segments=st.multiselect("Segment",df.segment.unique(),default=list(df.segment.unique()))
f=df[df.region.isin(regions)&df.segment.isin(segments)]
if f.empty: st.warning("No records match these filters."); st.stop()
a,b,c=st.columns(3); a.metric("Sales","$"+format(f.sales.sum(),",.0f")); b.metric("Profit","$"+format(f.profit.sum(),",.0f")); c.metric("Transactions",len(f))
monthly=f.assign(month=f.date.dt.to_period("M").astype(str)).groupby("month",as_index=False).sales.sum()
st.plotly_chart(px.line(monthly,x="month",y="sales",markers=True,title="Monthly sales"),use_container_width=True)
st.plotly_chart(px.bar(f.groupby("region",as_index=False).sales.sum(),x="region",y="sales",title="Sales by region"),use_container_width=True)
st.dataframe(f,use_container_width=True)
st.download_button("Download CSV",f.to_csv(index=False).encode(),"sample_sales.csv","text/csv")
