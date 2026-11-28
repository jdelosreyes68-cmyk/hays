import streamlit as st

from utils.data_loader import load_uploaded_file

st.title("🌿 Welcome to the Agusan Marsh Conservation Dashboard")
st.subheader("Upload your survey dataset to continue")
st.write(
    "The dashboard is locked until you upload a valid survey dataset. "
    "After the file is loaded, the analysis pages will become available."
)

st.info("Supported file formats: CSV, XLSX, and XLS. Use your actual collected survey data; this application does not include fabricated respondent records.")

uploaded = st.file_uploader(
    "Select your survey dataset",
    type=["csv", "xlsx", "xls"],
    key="initial_dataset_upload",
)

if uploaded is not None:
    try:
        dataframe = load_uploaded_file(uploaded)
        if dataframe.empty:
            st.error("The uploaded file has no data rows. Please upload a dataset containing survey records.")
        elif len(dataframe.columns) == 0:
            st.error("The uploaded file has no columns. Please check your file and try again.")
        else:
            st.session_state.raw_df = dataframe.copy()
            st.session_state.source_name = uploaded.name
            st.session_state.pop("clean_df", None)
            st.session_state.pop("clean_summary", None)
            st.success(
                f"Dataset validated: {uploaded.name} — "
                f"{len(dataframe):,} rows × {len(dataframe.columns):,} columns."
            )
            st.dataframe(dataframe.head(10), use_container_width=True)
            st.caption("Your uploaded data is stored in the current Streamlit session and shared across the dashboard pages.")
            if st.button("Continue to Dashboard", type="primary", use_container_width=True):
                st.rerun()
    except Exception as exc:
        st.error(f"Could not read this file: {exc}")

st.divider()
st.caption("You can replace the dataset later from the Upload Dataset page. Uploaded data is not permanently stored by this app.")
