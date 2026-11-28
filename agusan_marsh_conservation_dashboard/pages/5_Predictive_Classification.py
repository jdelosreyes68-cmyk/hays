import streamlit as st, pandas as pd, numpy as np, joblib, io
from utils.page_common import require_df,download_df
from utils.classification import train_models
from utils.visualization import bar
from config import MANUSCRIPT_MODELS
st.title('Predictive Classification'); df=require_df()
st.caption('Target should represent the manuscript’s Section F, Item 31 future conservation participation likelihood. Choose the matching column in your upload.')
target=st.selectbox('Target variable',list(df.columns)); features=st.multiselect('Predictor variables',[c for c in df.columns if c!=target],default=[c for c in df.columns if c!=target and not any(x in c.lower() for x in ['name','phone','address','email','respondent id'])][:12])
leak=st.multiselect('Exclude potential target-derived/leakage variables (optional)',features,default=[c for c in features if 'participation_score' in c.lower() or 'future' in c.lower()])
features=[c for c in features if c not in leak]
if st.button('Train and compare all three models',type='primary'):
 try: st.session_state.model_results=train_models(df,target,features,.2); st.session_state.model_target=target
 except Exception as e: st.error(str(e))
if 'model_results' in st.session_state:
 results=st.session_state.model_results; metrics=pd.DataFrame([{k:r[k] for k in ['Model','Accuracy','Precision','Recall','F1-score','ROC-AUC']} for r in results]); st.dataframe(metrics,use_container_width=True); st.plotly_chart(bar(metrics,'Model','Accuracy','Test-set accuracy comparison'),use_container_width=True)
 chosen=st.selectbox('Inspect model', [r['Model'] for r in results]); r=next(x for x in results if x['Model']==chosen); st.write('Confusion matrix'); st.dataframe(pd.DataFrame(r['Confusion Matrix'])); st.write('Classification report'); st.dataframe(pd.DataFrame(r['Report']).T)
 pred=pd.DataFrame({'Actual':r['y_test'],'Predicted':r['predictions']}); download_df(pred,'Download test predictions','test_predictions.csv'); download_df(metrics,'Download model metrics','model_metrics.csv')
 if st.button('Save selected model to models folder'):
  joblib.dump(r['pipeline'],f"models/{chosen.lower().replace(' ','_')}_model.joblib"); st.success('Model saved in the project models folder.')
st.divider(); st.subheader('Manuscript-reported benchmark (not live evaluation)'); st.dataframe(pd.DataFrame(MANUSCRIPT_MODELS),use_container_width=True)
st.caption('Reported test metrics are historical manuscript values. Live evaluation uses a stratified 80/20 split where class counts permit, random_state=42, and weighted precision/recall/F1.')
