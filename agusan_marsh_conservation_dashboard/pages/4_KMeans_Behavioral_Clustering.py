import streamlit as st, pandas as pd
from utils.page_common import require_df,download_df
from utils.clustering import evaluate_k,fit_clusters
from utils.visualization import bar
st.title('K-Means Behavioral Clustering'); df=require_df()
cols=st.multiselect('Select clustering variables',list(df.columns),default=[c for c in df.select_dtypes(include='number').columns][:6])
if len(cols)<1: st.info('Select at least one survey variable to continue.')
else:
 data=df[cols].copy(); st.caption(f'{len(data)} records supplied; missing values are imputed inside the clustering pipeline.')
 if st.button('Evaluate candidate cluster counts (k=2–8)',type='primary'):
  try: st.session_state.k_eval=evaluate_k(data)
  except Exception as e: st.error(str(e))
 if 'k_eval' in st.session_state:
  ev=st.session_state.k_eval; st.dataframe(ev,use_container_width=True); st.plotly_chart(bar(ev,'k','inertia','Elbow method'),use_container_width=True); st.plotly_chart(bar(ev,'k','silhouette','Silhouette score by k'),use_container_width=True)
 k=st.slider('Number of clusters',2,8,3)
 if st.button('Run K-Means clustering'):
  try:
   labels,score,model=fit_clusters(data,k); out=df.copy(); out['Cluster_ID']=labels+1; st.session_state.cluster_result=out; st.session_state.cluster_score=score; st.session_state.cluster_k=k
  except Exception as e: st.error(str(e))
 if 'cluster_result' in st.session_state:
  out=st.session_state.cluster_result; st.metric('Silhouette score',f"{st.session_state.cluster_score:.4f}" if pd.notna(st.session_state.cluster_score) else 'Not available'); st.write('Cluster distribution'); dist=out['Cluster_ID'].value_counts().sort_index().rename_axis('Cluster_ID').reset_index(name='Respondents'); st.dataframe(dist); st.plotly_chart(bar(dist,'Cluster_ID','Respondents','Uploaded dataset cluster distribution'),use_container_width=True); st.write('Cluster profiles'); st.dataframe(out.groupby('Cluster_ID')[cols].mean(numeric_only=True),use_container_width=True); download_df(out,'Download cluster assignments','survey_with_clusters.csv')
st.divider(); st.subheader('Manuscript-reported primary three-cluster benchmark')
st.dataframe(pd.DataFrame([{'Cluster':'Active Conservationists','Respondents':37,'Percentage':23.27},{'Cluster':'Emerging Participants','Respondents':35,'Percentage':22.01},{'Cluster':'Passive Bystanders','Respondents':87,'Percentage':54.72}]),use_container_width=True)
st.caption('Reported silhouette score: 0.1149. Reference values are not imposed on uploaded data. The manuscript also mentions a separate four-cluster analysis; this benchmark table is the three-cluster solution specified in the build requirements.')
