import streamlit as st, pandas as pd
from utils.page_common import require_df,download_df
from utils.preprocessing import infer_columns,convert_likert
from utils.visualization import bar,pie
from config import DEMOGRAPHICS,CONSTRUCTS
st.title('Demographic and Conservation Assessment'); df=require_df()
st.subheader('Demographic distributions')
cols=st.columns(2)
for i,label in enumerate(DEMOGRAPHICS):
 default=infer_columns(df.columns,[label.lower().split()[0]])
 with cols[i%2]:
  c=st.selectbox(label,['—']+list(df.columns),index=(list(df.columns).index(default[0])+1 if default else 0),key='demo_'+str(i))
  if c!='—':
   freq=df[c].fillna('Missing').astype(str).value_counts().rename_axis(label).reset_index(name='Count'); freq['Percentage']=freq.Count/freq.Count.sum()*100
   st.dataframe(freq,use_container_width=True); st.plotly_chart(bar(freq,label,'Count',label+' distribution'),use_container_width=True)
st.divider(); st.subheader('Conservation construct assessment')
for construct,terms in CONSTRUCTS.items():
 found=infer_columns(df.columns,terms)
 with st.expander(construct+' variables',expanded=bool(found)):
  selected=st.multiselect('Choose items for '+construct,list(df.columns),default=found,key='construct_'+construct)
  if selected:
   converted={}
   for c in selected:
    s=convert_likert(df[c]);
    if s is not None: converted[c]=s
   if converted:
    scores=pd.DataFrame(converted); summary=pd.DataFrame({'Variable':scores.columns,'Mean':[scores[c].mean() for c in scores],'SD':[scores[c].std() for c in scores],'Valid n':[scores[c].count() for c in scores]})
    st.dataframe(summary,use_container_width=True); st.plotly_chart(bar(summary,'Variable','Mean',construct+' mean scores'),use_container_width=True)
   else: st.warning('No selected columns could be safely mapped to the supported Likert scale. Verify response labels or use numeric coding.')
