import streamlit as st, numpy as np, pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_score,f1_score,confusion_matrix
st.set_page_config(page_title="Churn Prediction",page_icon="📉",layout="wide")
st.title("📉 Customer Churn Prediction")
st.warning("Generated synthetic data only. Results are not business forecasts.")
@st.cache_data
def data():
 r=np.random.default_rng(17); n=1600
 tenure=r.integers(1,73,n); charge=r.normal(72,24,n).clip(18,180); tickets=r.poisson(2,n)
 contract=r.choice(["Month-to-month","One year","Two year"],n,p=[.58,.25,.17])
 internet=r.choice(["Fiber","DSL","None"],n)
 logit=-2+(contract=="Month-to-month")*1.35-(contract=="Two year")+(tenure<12)*.85+(charge>95)*.45+tickets*.22
 y=r.binomial(1,1/(1+np.exp(-logit)))
 return pd.DataFrame({"tenure":tenure,"monthly_charge":charge,"tickets":tickets,"contract":contract,"internet":internet,"churn":y})
df=data(); X=df.drop(columns="churn"); y=df.churn
num=["tenure","monthly_charge","tickets"]; cat=["contract","internet"]
pre=ColumnTransformer([("n",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),num),("c",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("onehot",OneHotEncoder(handle_unknown="ignore"))]),cat)])
model=Pipeline([("prep",pre),("rf",RandomForestClassifier(n_estimators=180,max_depth=8,random_state=17))])
test=st.slider("Test proportion",.15,.35,.25,.05)
xt,xv,yt,yv=train_test_split(X,y,test_size=test,random_state=17,stratify=y); model.fit(xt,yt); pred=model.predict(xv)
a,b,c=st.columns(3); a.metric("Accuracy",f"{accuracy_score(yv,pred):.3f}"); b.metric("Precision",f"{precision_score(yv,pred,zero_division=0):.3f}"); c.metric("F1",f"{f1_score(yv,pred,zero_division=0):.3f}")
st.plotly_chart(px.imshow(confusion_matrix(yv,pred),text_auto=True,title="Confusion matrix"),use_container_width=True)
st.dataframe(df.head(20),use_container_width=True)
