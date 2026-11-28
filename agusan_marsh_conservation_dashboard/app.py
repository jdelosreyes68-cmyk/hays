from pathlib import Path
import streamlit as st

from config import APP_TITLE, APP_SUBTITLE

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Load stylesheet relative to this file for reliable local and cloud deployment.
css_path = BASE_DIR / "assets" / "style.css"
if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )

# Keep the full navigation visible at all times. Dataset upload is a normal
# navigation item; analytical pages explain when a dataset has not been loaded.
pages = [
    st.Page("pages/1_Dashboard_Overview.py", title="Dashboard Overview", icon="📊", default=True),
    st.Page("upload_data.py", title="Upload Dataset", icon="📂"),
    st.Page("pages/3_Demographic_and_Conservation_Assessment.py", title="Demographic and Conservation Assessment", icon="👥"),
    st.Page("pages/4_KMeans_Behavioral_Clustering.py", title="K-Means Behavioral Clustering", icon="🔎"),
    st.Page("pages/5_Predictive_Classification.py", title="Predictive Classification", icon="🤖"),
    st.Page("pages/6_Statistical_and_Feature_Analysis.py", title="Statistical and Feature Analysis", icon="📈"),
    st.Page("pages/7_Conservation_Analytics.py", title="Conservation Analytics", icon="🌿"),
    st.Page("pages/8_Reports_and_Recommendations.py", title="Reports and Recommendations", icon="📑"),
]

navigation = st.navigation(pages)
navigation.run()
