from pathlib import Path
import streamlit as st
from config import APP_TITLE, APP_SUBTITLE
from utils.data_loader import load_uploaded_file

BASE_DIR = Path(__file__).resolve().parent
st.set_page_config(page_title=APP_TITLE, page_icon='🌿', layout='wide', initial_sidebar_state='expanded')
css_path = BASE_DIR / 'assets' / 'style.css'
if css_path.exists():
    st.markdown(f'<style>{css_path.read_text(encoding="utf-8")}</style>', unsafe_allow_html=True)

# Reference-style persistent sidebar: uploader and cleaning options above navigation.
with st.sidebar:
    st.markdown(f'### 🌿 {APP_TITLE.title()}')
    st.file_uploader('Upload survey dataset', type=['csv','xlsx','xls'], key='sidebar_dataset_upload')
    uploaded = st.session_state.get('sidebar_dataset_upload')
    if uploaded is not None:
        try:
            df = load_uploaded_file(uploaded)
            if not df.empty and len(df.columns):
                if st.session_state.get('source_name') != uploaded.name or 'raw_df' not in st.session_state:
                    st.session_state.raw_df = df.copy()
                    st.session_state.source_name = uploaded.name
                    st.session_state.pop('clean_df', None)
                    st.session_state.pop('clean_summary', None)
                st.success(f'{uploaded.name}\n{len(df):,} rows × {len(df.columns):,} columns')
            else:
                st.error('File contains no records or columns.')
        except Exception as e:
            st.error(f'Could not read file: {e}')
    with st.expander('CSV and cleaning settings'):
        st.caption('Upload CSV, Excel, or XLS files. Cleaning and column selection are handled in the analysis pages.')
    st.checkbox('Assume complete recording calendar', value=False, key='complete_calendar')
    st.markdown('### Analysis')

pages = [
    st.Page('pages/1_Dashboard_Overview.py', title='Dashboard Overview', icon='📊', default=True),
    st.Page('pages/3_Demographic_and_Conservation_Assessment.py', title='Demographic and Conservation Assessment', icon='👥'),
    st.Page('pages/4_KMeans_Behavioral_Clustering.py', title='K-Means Behavioral Clustering', icon='🔎'),
    st.Page('pages/5_Predictive_Classification.py', title='Predictive Classification', icon='🤖'),
    st.Page('pages/6_Statistical_and_Feature_Analysis.py', title='Statistical and Feature Analysis', icon='📈'),
    st.Page('pages/7_Conservation_Analytics.py', title='Conservation Analytics', icon='🌿'),
    st.Page('pages/8_Reports_and_Recommendations.py', title='Reports and Recommendations', icon='📑'),
]
nav = st.navigation(pages)
nav.run()
