import streamlit as st, pandas as pd
from utils.page_common import require_df,download_df
from utils.statistical_analysis import run_anova,run_spearman
from utils.feature_selection import rf_importance
from utils.visualization import bar
from config import MANUSCRIPT_ANOVA,MANUSCRIPT_CORR,MANUSCRIPT_FEATURES
st.title('Statistical and Feature Analysis'); df=require_df()
st.subheader('One-way ANOVA'); a,b=st.columns(2); group=a.selectbox('Grouping variable',list(df.columns),key='anova_group'); numeric=list(df.select_dtypes(include='number').columns); value=b.selectbox('Numeric outcome',numeric if numeric else list(df.columns),key='anova_value')
if st.button('Run one-way ANOVA'):
 try: st.session_state.anova_result=run_anova(df,group,value)
 except Exception as e: st.error(str(e))
if 'anova_result' in st.session_state: st.json(st.session_state.anova_result); st.caption('Interpret at α = 0.05. Check independence, approximate normality within groups, and variance homogeneity before drawing substantive conclusions.')
st.caption('Manuscript-reported p-values'); st.dataframe(pd.DataFrame(MANUSCRIPT_ANOVA),use_container_width=True)
st.divider(); st.subheader('Spearman rank correlation'); cols=st.multiselect('Select numeric survey variables',numeric,default=numeric[:8])
if len(cols)>=2 and st.button('Calculate Spearman correlation'):
 try:
  corr,p=run_spearman(df,cols); st.session_state.spear_corr=corr; st.session_state.spear_p=p
 except Exception as e: st.error(str(e))
if 'spear_corr' in st.session_state: st.dataframe(st.session_state.spear_corr); st.write('p-values'); st.dataframe(st.session_state.spear_p)
st.caption('Manuscript-reported correlations with Participation:'); st.dataframe(pd.DataFrame(MANUSCRIPT_CORR),use_container_width=True)
st.divider(); st.subheader('Random Forest feature importance'); target=st.selectbox('Feature-analysis target',list(df.columns),key='fi_target'); features=st.multiselect('Predictors', [c for c in df.columns if c!=target],key='fi_features')
if st.button('Calculate feature importance'):
 try: st.session_state.fi_result=rf_importance(df,target,features)[0]
 except Exception as e: st.error(str(e))
if 'fi_result' in st.session_state: st.dataframe(st.session_state.fi_result); st.plotly_chart(bar(st.session_state.fi_result.head(20),'Importance','Feature','Random Forest feature importance'),use_container_width=True); download_df(st.session_state.fi_result,'Download feature importance','feature_importance.csv')
st.caption('Caution: manuscript Participation_Score importance may be target-derived. Exclude predictors that directly encode or are calculated from the selected target.')
st.caption('Manuscript-reported feature importance'); st.dataframe(pd.DataFrame(MANUSCRIPT_FEATURES),use_container_width=True)
