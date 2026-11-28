import streamlit as st
import pandas as pd

from config import (
    MANUSCRIPT_CLUSTERS,
    MANUSCRIPT_MODELS,
    MANUSCRIPT_ANOVA,
    MANUSCRIPT_CORR,
    MANUSCRIPT_FEATURES,
)
from utils.page_common import get_df
from utils.data_cleaning import quality_report
from utils.visualization import bar, pie

st.title("Dashboard Overview")
st.caption(
    "Agusan Marsh Wildlife Sanctuary | Survey-Based Data Mining, "
    "Behavioral Clustering, and Predictive Analysis"
)

# Current uploaded dataset: live descriptive information, kept separate from
# the manuscript's published/reported analytical results below.
df = get_df()
st.subheader("Current Dataset Status")
if df is None:
    st.info(
        "No survey dataset has been uploaded in this session. Select **Upload Dataset** "
        "from the navigation menu to load the survey records. Manuscript reference "
        "findings below remain available for review."
    )
else:
    source_name = st.session_state.get("source_name", "Uploaded survey dataset")
    quality = quality_report(df)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Survey Records", f"{len(df):,}")
    c2.metric("Variables", f"{len(df.columns):,}")
    c3.metric("Missing Cells", f"{int(df.isna().sum().sum()):,}")
    c4.metric("Duplicate Rows", f"{int(df.duplicated().sum()):,}")
    st.caption(f"Active data source: **{source_name}**. These figures describe the currently uploaded file.")
    with st.expander("View uploaded dataset preview and data-quality summary"):
        st.dataframe(df.head(10), use_container_width=True)
        st.dataframe(quality, use_container_width=True)

st.divider()
st.header("Research Findings — Manuscript Reference Results")
st.write(
    "The following indicators reproduce the results reported in the supplied manuscript. "
    "They are presented as fixed study-reference values and are not recalculated from "
    "the currently uploaded dataset."
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Study Sample", "159 respondents")
k2.metric("Primary K-Means Solution", "3 clusters")
k3.metric("Best Classifier Accuracy", "62.50%")
k4.metric("Best Classifier ROC-AUC", "0.660")

st.subheader("Behavioral Cluster Distribution")
cluster_df = pd.DataFrame(MANUSCRIPT_CLUSTERS)
left, right = st.columns([1.05, 1])
with left:
    st.plotly_chart(
        pie(cluster_df, "Cluster", "Respondents", "Primary Three-Cluster Solution"),
        use_container_width=True,
    )
with right:
    display_clusters = cluster_df.rename(
        columns={"Cluster": "Behavioral Segment", "Respondents": "Respondents", "Percentage": "Share (%)"}
    )
    st.dataframe(display_clusters, hide_index=True, use_container_width=True)
    st.metric("Silhouette Score", "0.1149", help="Reported for the primary k = 3 solution.")

st.caption(
    "The manuscript also discusses a separate four-cluster analysis. It is a distinct, "
    "more granular solution and should not be conflated with the primary three-cluster result."
)

st.subheader("Predictive Classification Performance")
model_df = pd.DataFrame(MANUSCRIPT_MODELS)
model_display = model_df[["Model", "Accuracy", "ROC-AUC"]].copy()
model_display["Accuracy"] = (model_display["Accuracy"] * 100).map(lambda x: f"{x:.2f}%")
model_display["ROC-AUC"] = model_display["ROC-AUC"].map(lambda x: f"{x:.3f}")
st.dataframe(model_display, hide_index=True, use_container_width=True)
chart_left, chart_right = st.columns(2)
with chart_left:
    st.plotly_chart(
        bar(pd.DataFrame(MANUSCRIPT_MODELS), "Model", "Accuracy", "Classification Accuracy"),
        use_container_width=True,
    )
with chart_right:
    auc_df = pd.DataFrame(MANUSCRIPT_MODELS)[["Model", "ROC-AUC"]]
    st.plotly_chart(
        bar(auc_df, "Model", "ROC-AUC", "Area Under the ROC Curve"),
        use_container_width=True,
    )
st.info(
    "The Decision Tree achieved the highest reported accuracy (62.50%) and ROC-AUC "
    "(0.6599, approximately 0.660) among the three evaluated classifiers. Its reported "
    "precision, recall, and F1-score were each 0.6842."
)

with st.expander("Additional manuscript-reported statistical findings"):
    st.markdown("**One-way ANOVA — demographic factors**")
    anova_df = pd.DataFrame(MANUSCRIPT_ANOVA).copy()
    anova_df["p-value"] = anova_df["p-value"].map(lambda x: f"{x:.4f}")
    st.dataframe(anova_df, hide_index=True, use_container_width=True)
    st.caption("Occupation (p = 0.0076) and distance from the sanctuary (p = 0.0005) were reported as statistically significant.")

    st.markdown("**Spearman correlation — behavioral constructs**")
    st.dataframe(pd.DataFrame(MANUSCRIPT_CORR), hide_index=True, use_container_width=True)

    st.markdown("**Random Forest feature importance**")
    st.dataframe(pd.DataFrame(MANUSCRIPT_FEATURES), hide_index=True, use_container_width=True)

st.divider()
st.subheader("Interpretation for Conservation Planning")
st.write(
    "The manuscript identifies Passive Bystanders as the largest segment (54.72%). "
    "This finding indicates an opportunity to strengthen participation through accessible, "
    "community-based conservation activities. Emerging Participants may benefit from "
    "capacity-building and leadership opportunities, while Active Conservationists can "
    "be engaged as community partners and advocates."
)
st.caption(
    "Research integrity note: manuscript-reported values are shown for reference. "
    "New analyses must be interpreted from the uploaded dataset and may differ from the manuscript results."
)
