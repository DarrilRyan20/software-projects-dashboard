import pandas as pd
import streamlit as st

# ---- Page configuration: wide layout (must be first Streamlit call) ----
st.set_page_config(
    page_title="Software Projects Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Software Projects Dashboard")
st.caption("A quick view of our software projects portfolio.")

# ---- Dummy data: 6 rows x 4 columns ----
data = {
    "Project Name": [
        "Apollo API",
        "Hermes Mobile",
        "Atlas Web Portal",
        "Orion Data Pipeline",
        "Zeus Analytics",
        "Nova CLI Tool",
    ],
    "Main Language": [
        "Python",
        "Kotlin",
        "TypeScript",
        "Python",
        "Python",
        "Rust",
    ],
    "Status": [
        "Active",
        "Active",
        "Beta",
        "Active",
        "Planned",
        "Completed",
    ],
    "Stars": [128, 76, 203, 54, 12, 89],
}

df = pd.DataFrame(data)

# ---- Sidebar interactive filter ----
st.sidebar.header("🔎 Filters")

languages = ["All"] + sorted(df["Main Language"].unique().tolist())
selected_language = st.sidebar.selectbox(
    "Filter by Main Language",
    options=languages,
    index=0,
)

# Apply filter
if selected_language == "All":
    filtered_df = df
else:
    filtered_df = df[df["Main Language"] == selected_language]

# ---- Display the dataframe ----
st.subheader("Projects")

if filtered_df.empty:
    st.warning("No projects match the selected filter.")
else:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    st.caption(f"Showing {len(filtered_df)} of {len(df)} projects.")
