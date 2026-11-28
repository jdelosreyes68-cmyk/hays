import streamlit as st, pandas as pd
from utils.page_common import get_df
from utils.data_cleaning import quality_report
from utils.reporting import excel_report,pdf_report
from utils.recommendations import recommendations
from config import MANUSCRIPT_CLUSTERS,MANUSCRIPT_MODELS,MANUSCRIPT_ANOVA,MANUSCRIPT_CORR,MANUSCRIPT_FEATURES
st.title('Reports and Recommendations'); df=get_df()
if df is None: st.warning('Upload a dataset before generating an uploaded-data report.')
else:
 st.subheader('Current dataset summary'); st.write(f'{len(df)} respondents and {len(df.columns)} variables. Missing cells: {int(df.isna().sum().sum())}. Duplicate rows: {int(df.duplicated().sum())}.')
 sheets={'Data Quality':quality_report(df),'Dataset Summary':pd.DataFrame({'Metric':['Rows','Columns','Missing cells','Duplicate rows'],'Value':[len(df),len(df.columns),int(df.isna().sum().sum()),int(df.duplicated().sum())]})}
 for key,title in [('cluster_result','Clustered data'),('model_results','Model metrics')]:
  if key in st.session_state:
   if key=='cluster_result': sheets[title]=st.session_state[key]
   else: sheets[title]=pd.DataFrame([{k:r[k] for k in ['Model','Accuracy','Precision','Recall','F1-score','ROC-AUC']} for r in st.session_state[key]])
 st.download_button('Download Excel research report',excel_report(sheets),file_name='agusan_marsh_analytics_report.xlsx',mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
 paragraphs=[f'Dataset: {len(df)} records and {len(df.columns)} variables.',f'Missing cells: {int(df.isna().sum().sum())}. Duplicate rows: {int(df.duplicated().sum())}.','Only analyses actually performed on the uploaded dataset should be interpreted as current results.']
 st.download_button('Download PDF summary',pdf_report('Agusan Marsh Conservation Analytics',paragraphs),file_name='agusan_marsh_summary.pdf',mime='application/pdf')
st.divider(); st.subheader('Manuscript-reported reference tables (not live results)')
for title,data in [('Three-cluster distribution',MANUSCRIPT_CLUSTERS),('Predictive benchmarks',MANUSCRIPT_MODELS),('ANOVA benchmarks',MANUSCRIPT_ANOVA),('Spearman benchmarks',MANUSCRIPT_CORR),('Feature importance benchmarks',MANUSCRIPT_FEATURES)]:
 with st.expander(title): st.dataframe(pd.DataFrame(data),use_container_width=True)
st.subheader('Community Conservation Program recommendations')
for cluster,items in recommendations().items():
 st.markdown('**'+cluster+'**')
 for item in items: st.write('• '+item)
st.markdown('**Community concerns reflected in the manuscript:** illegal fishing, waste management, pollution, lack of community support, dirty water, wildlife and habitat protection, and stronger LGU/DENR enforcement.')
