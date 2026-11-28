import streamlit as st, pandas as pd
from utils.visualization import bar

def get_df():
    return st.session_state.get('clean_df',st.session_state.get('raw_df'))
def require_df():
    df=get_df()
    if df is None: st.warning('No survey dataset loaded. Open **Upload Dataset** and upload a file.'); st.stop()
    return df

def choose_columns(df,label='Select columns',default=None):
    return st.multiselect(label,list(df.columns),default=default or [])

def download_df(df,label='Download CSV',filename='analysis.csv'):
    st.download_button(label,df.to_csv(index=False).encode('utf-8-sig'),file_name=filename,mime='text/csv')
