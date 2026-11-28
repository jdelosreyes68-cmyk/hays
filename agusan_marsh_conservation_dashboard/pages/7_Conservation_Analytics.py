import streamlit as st, pandas as pd
from utils.page_common import require_df
from utils.recommendations import recommendations
from utils.visualization import bar
st.title('Conservation Analytics'); df=require_df()
st.metric('Uploaded survey respondents',len(df)); st.write('This integrated page summarizes analyses performed on the current session dataset. Run clustering and classification on their respective pages to make those outputs available here.')
if 'cluster_result' in st.session_state:
 out=st.session_state.cluster_result; st.subheader('Behavioral cluster distribution'); dist=out['Cluster_ID'].value_counts().sort_index().rename_axis('Cluster').reset_index(name='Respondents'); st.plotly_chart(bar(dist,'Cluster','Respondents','Current uploaded-data clusters'),use_container_width=True); st.dataframe(out.groupby('Cluster_ID').mean(numeric_only=True),use_container_width=True)
if 'model_results' in st.session_state:
 m=pd.DataFrame([{k:r[k] for k in ['Model','Accuracy','Precision','Recall','F1-score','ROC-AUC']} for r in st.session_state.model_results]); st.subheader('Predictive model performance'); st.dataframe(m,use_container_width=True)
st.subheader('Cluster-specific community conservation program ideas')
for name,items in recommendations().items():
 with st.expander(name):
  for item in items: st.write('• '+item)
st.info('These are manuscript-aligned program proposals. They are not claims that an intervention has been tested or proven by the uploaded survey.')
