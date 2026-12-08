import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="Dehradun Geospatial Analysis",
    page_icon="📍",
    layout="wide"
)
# Professional Dashboard Styling

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080b20, #15143b, #090d22);
    color: #f8fafc;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10132d, #25205c, #10132d);
    border-right: 1px solid #633bba;
}

[data-testid="stSidebar"] * {
    color: #f8fafc;
}

h1 {
    color: #e0b5ff !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #d8b4fe !important;
}

p, label, .stMarkdown {
    color: #e5e7eb;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #20265b, #30205c);
    border: 1px solid #493c88;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 18px #00000050;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #d8b4fe !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #7138e8, #a855f7);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(90deg, #a855f7, #ec4899);
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #5945a5;
    border-radius: 14px;
}

[data-testid="stSelectbox"] {
    background: #1c2048;
    border-radius: 12px;
}

hr {
    border-color: #a855f7;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("📍 Dehradun Retail Hotspot Analysis")
st.write(
    "Density-Based Geospatial Hotspot "
    "and Store Cannibalization Analysis"
)

# Load datasets
store_file = "data/processed/store_clusters.csv"
cannibal_file = "data/processed/cannibalization_results.csv"
map_file = "data/processed/dehradun_hotspot_map.html"

if not os.path.exists(store_file):
    st.error("Store cluster file not found!")
    st.stop()

if not os.path.exists(cannibal_file):
    st.error("Cannibalization results file not found!")
    st.stop()

stores = pd.read_csv(store_file)
nearby = pd.read_csv(cannibal_file)
# Risk Classification
# Risk-wise Store Pair Classification

nearby["Risk Level"] = nearby["distance_meters"].apply(
    lambda x: "High Risk" if x <= 200
    else "Medium Risk" if x <= 500
    else "Low Risk"
)
st.subheader("🔎 Explore Store Risk Details")
# Premium Risk Details Section

st.markdown("## 🚨 Explore Store Risk Details")

st.markdown(
    "Analyze store pairs according to their distance-based risk category."
)

selected_risk = st.selectbox(
    "🎯 Select Risk Category",
    ["All", "High Risk", "Medium Risk", "Low Risk"]
)

if selected_risk == "All":
    risk_data = nearby.copy()
else:
    risk_data = nearby[
        nearby["Risk Level"] == selected_risk
    ].copy()

st.markdown(
    f"### 📌 Total Store Pairs: {len(risk_data)}"
)

# Table Styling
def risk_color(value):
    if value == "High Risk":
        return "background-color: #991b1b; color: white; font-weight: bold;"
    elif value == "Medium Risk":
        return "background-color: #92400e; color: white; font-weight: bold;"
    elif value == "Low Risk":
        return "background-color: #065f46; color: white; font-weight: bold;"
    return "color: white;"

styled_data = (
    risk_data.style
    .set_properties(**{
        "background-color": "#15143b",
        "color": "#f8fafc",
        "border-color": "#493c88"
    })
    .map(risk_color, subset=["Risk Level"])
)

st.dataframe(
    styled_data,
    use_container_width=True,
    height=400
)

st.download_button(
    "📥 Download Risk Analysis CSV",
    data=risk_data.to_csv(index=False),
    file_name="risk_analysis.csv",
    mime="text/csv"
)
# ==========================================
# STEP 7: KEY INSIGHTS & BUSINESS RECOMMENDATIONS
# ==========================================

st.divider()

st.subheader("💡 Key Insights & Business Recommendations")

# Convert distance column into numeric format
distance_data = pd.to_numeric(
    nearby["distance_meters"],
    errors="coerce"
)

total_pairs_insights = distance_data.notna().sum()

insight_high = (distance_data <= 200).sum()

insight_medium = (
    (distance_data > 200) &
    (distance_data <= 500)
).sum()

insight_low = (distance_data > 500).sum()

# Calculate percentages
if total_pairs_insights > 0:
    high_percentage = (insight_high / total_pairs_insights) * 100
    medium_percentage = (insight_medium / total_pairs_insights) * 100
    low_percentage = (insight_low / total_pairs_insights) * 100
else:
    high_percentage = 0
    medium_percentage = 0
    low_percentage = 0

# Key Insight Cards
i1, i2, i3 = st.columns(3)

i1.metric(
    "🔴 High Risk Share",
    f"{high_percentage:.1f}%"
)

i2.metric(
    "🟡 Medium Risk Share",
    f"{medium_percentage:.1f}%"
)

i3.metric(
    "🟢 Low Risk Share",
    f"{low_percentage:.1f}%"
)

# Business Insights
st.markdown("### 📌 Major Findings")

st.info(
    f"🔴 {insight_high} store pairs are within 200 meters. "
    "These locations have a high potential for catchment overlap."
)

st.info(
    f"🟡 {insight_medium} store pairs are between 200 and 500 meters. "
    "These locations require moderate-level monitoring."
)

st.info(
    f"🟢 {insight_low} store pairs are beyond 500 meters. "
    "These locations have comparatively lower proximity risk."
)

# Business Recommendations
st.markdown("### 🏢 Business Recommendations")

st.markdown("""
- **High Risk:** Review nearby store locations and evaluate
  possible customer catchment overlap.

- **Medium Risk:** Monitor store performance and customer reach.

- **Low Risk:** Consider these locations for further expansion analysis.

- **Expansion Planning:** Use DBSCAN clusters to identify
  concentrated retail areas.

- **Strategic Decision:** Combine distance analysis with actual
  sales and customer data before making relocation decisions.
""")

st.caption(
    "Note: Distance-based risk indicates potential overlap, "
    "not confirmed sales cannibalization."
)

def classify_risk(distance):
    if distance <= 200:
        return "High Risk"
    elif distance <= 500:
        return "Medium Risk"
    else:
        return "Low Risk"

nearby["Risk Level"] = nearby["distance_meters"].apply(classify_risk)
# Calculate potential cannibalization risk

nearby["distance_meters"] = pd.to_numeric(
    nearby["distance_meters"],
    errors="coerce"
)

def classify_risk(distance):
    if pd.isna(distance):
        return "Unknown"
    elif distance <= 200:
        return "High"
    elif distance <= 500:
        return "Medium"
    else:
        return "Low"

nearby["risk_level"] = nearby["distance_meters"].apply(
    classify_risk
)

# Check required column
if "cluster" not in stores.columns:
    st.error("Cluster column is missing!")
    st.stop()

# Category column detection
category_col = next(
    (c for c in ["category", "amenity", "retail_type", "shop"]
     if c in stores.columns),
    None
)

# Sidebar filters
st.sidebar.title("Dashboard Filters")

if category_col:
    stores[category_col] = (
        stores[category_col].fillna("Unknown").astype(str)
    )

    categories = sorted(stores[category_col].unique())

    selected_categories = st.sidebar.multiselect(
        "Select Store Categories",
        categories,
        default=categories
    )

    filtered_stores = stores[
        stores[category_col].isin(selected_categories)
    ]
else:
    filtered_stores = stores.copy()
    st.sidebar.info("Category column not available.")

st.sidebar.write("Total records:", len(filtered_stores))

# Calculate statistics
total_stores = len(filtered_stores)

total_clusters = filtered_stores.loc[
    filtered_stores["cluster"] != -1, "cluster"
].nunique()

noise = (filtered_stores["cluster"] == -1).sum()

nearby_pairs = len(nearby)
# Premium Dashboard KPI Cards

high_risk_kpi = (nearby["distance_meters"] <= 200).sum()

medium_risk_kpi = (
    (nearby["distance_meters"] > 200) &
    (nearby["distance_meters"] <= 500)
).sum()

st.markdown("## 📊 Dashboard Overview")

k1, k2, k3, k4 = st.columns(4)

k1.metric("🏬 Total Stores", total_stores)
k2.metric("🔵 Total Clusters", total_clusters)
k3.metric("🔴 High Risk Pairs", high_risk_kpi)
k4.metric("🟡 Medium Risk Pairs", medium_risk_kpi)

st.markdown("---")
st.subheader("Store Risk Analysis")

high_risk = (nearby["distance_meters"] <= 200).sum()

medium_risk = (
    (nearby["distance_meters"] > 200) &
    (nearby["distance_meters"] <= 500)
).sum()

low_risk = (nearby["distance_meters"] > 500).sum()

c1, c2, c3 = st.columns(3)

c1.metric("🔴 High Risk", high_risk)
c2.metric("🟡 Medium Risk", medium_risk)
c3.metric("🟢 Low Risk", low_risk)
# Risk Distribution Pie Chart

# Premium Dark Risk Distribution Chart

st.subheader("📊 Risk Distribution")

risk_labels = ["High Risk", "Medium Risk", "Low Risk"]
risk_values = [high_risk, medium_risk, low_risk]

fig, ax = plt.subplots(figsize=(7, 5))

fig.patch.set_facecolor("#15143b")
ax.set_facecolor("#15143b")

colors = ["#ff4567", "#ffae35", "#35d07f"]

ax.pie(
    risk_values,
    labels=risk_labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={
        "width": 0.45,
        "edgecolor": "#15143b",
        "linewidth": 3
    },
    textprops={
        "fontsize": 11,
        "color": "white",
        "fontweight": "bold"
    }
)

ax.set_title(
    "Store Risk Distribution",
    fontsize=16,
    fontweight="bold",
    color="#d8b4fe",
    pad=20
)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

# Project overview
st.subheader("📊 Project Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Locations", total_stores)
c2.metric("DBSCAN Clusters", total_clusters)
c3.metric("Noise Locations", noise)
c4.metric("Nearby Store Pairs", nearby_pairs)

st.divider()

# Map
# Premium Map + Risk + Insights Layout

st.markdown("## 🗺️ Geospatial Analytics")

map_col, risk_col, insight_col = st.columns([2.2, 1.3, 1.2])

# LEFT: Hotspot Map
with map_col:
    st.markdown("### 📍 Retail Hotspot Map")
# Map - Risk Highlighting
st.subheader("🗺️ Dehradun Retail Hotspot Map")

import folium
import streamlit.components.v1 as components

# Store coordinates
map_data = stores.dropna(subset=["latitude", "longitude"]).copy()

# Risk category for each store
store_risk = {}

# Identify store pairs and risk level
for _, row in nearby.iterrows():
    risk = str(row.get("risk_level", row.get("Risk Level", "Low"))).lower()

    if "high" in risk:
        color = "red"
    elif "medium" in risk:
        color = "orange"
    else:
        color = "green"

    for col in ["store_1", "store_2"]:
        store_name = row.get(col)

        if pd.notna(store_name):
            old_color = store_risk.get(store_name)

            if old_color is None:
                store_risk[store_name] = color
            elif color == "red":
                store_risk[store_name] = "red"
            elif color == "orange" and old_color != "red":
                store_risk[store_name] = "orange"

# Create map
center_lat = map_data["latitude"].mean()
center_lon = map_data["longitude"].mean()

risk_map = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=12,
    tiles="CartoDB dark_matter"
)

# Add store markers
for _, row in map_data.iterrows():
    name = row["store_name"]

    color = store_risk.get(name, "blue")

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=7,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.85,
        popup=f"Store: {name}<br>Risk: {color.title()}"
    ).add_to(risk_map)

# Display map
components.html(
    risk_map.get_root().render(),
    height=600,
    scrolling=True
)

st.markdown("""
🔴 High Risk &nbsp;&nbsp;
🟠 Medium Risk &nbsp;&nbsp;
🟢 Low Risk &nbsp;&nbsp;
🔵 Other Stores
""")
if os.path.exists(map_file):
    with open(map_file, "r", encoding="utf-8") as f:
        map_html = f.read()

    components.html(
        map_html,
        height=500,
        scrolling=True
    )
else:
    st.warning("Map HTML file not found.")

# MIDDLE: Risk Distribution
with risk_col:
    st.markdown("### 📊 Risk Distribution")

    risk_labels = ["High Risk", "Medium Risk", "Low Risk"]
    risk_values = [high_risk, medium_risk, low_risk]

    fig, ax = plt.subplots(figsize=(5, 5))

    fig.patch.set_facecolor("#15143b")
    ax.set_facecolor("#15143b")

    colors = ["#ff4567", "#ffae35", "#35d07f"]

    ax.pie(
        risk_values,
        labels=None,
        colors=colors,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={
            "width": 0.42,
            "edgecolor": "#15143b"
        },
        textprops={
            "color": "white",
            "fontsize": 10
        }
    )

    ax.text(
        0, 0,
        f"{nearby_pairs}\nTotal Pairs",
        ha="center",
        va="center",
        color="white",
        fontsize=14,
        fontweight="bold"
    )

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("🔴 High Risk: ≤ 200 m")
    st.markdown("🟠 Medium Risk: 200–500 m")
    st.markdown("🟢 Low Risk: > 500 m")

# RIGHT: Key Insights
# RIGHT: Premium Key Insights

with insight_col:
    st.markdown("### 💡 Key Insights")

    insights = [
        ("🏬", "Total Stores", total_stores, "#4338ca"),
        ("🔵", "Total Clusters", total_clusters, "#6d28d9"),
        ("🔴", "High Risk Pairs", high_risk, "#9f1239"),
        ("🟢", "Low Risk Pairs", low_risk, "#047857")
    ]

    for icon, title, value, color in insights:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #242052, #30205c);
                border: 1px solid #5945a5;
                border-left: 5px solid {color};
                border-radius: 15px;
                padding: 16px;
                margin-bottom: 12px;
                box-shadow: 0 4px 15px #00000040;
            ">
                <div style="font-size:14px;color:#c4b5fd;">
                    {icon} {title}
                </div>
                <div style="
                    font-size:28px;
                    font-weight:bold;
                    color:white;
                    margin-top:5px;
                ">
                    {value}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Distance-based potential overlap screening; "
        "not proof of actual sales cannibalization."
    )

st.divider()


# Cluster analysis
st.subheader("📈 Cluster-wise Store Distribution")

cluster_data = (
    filtered_stores[filtered_stores["cluster"] != -1]
    ["cluster"]
    .value_counts()
    .sort_index()
)

if not cluster_data.empty:
    st.bar_chart(cluster_data)
else:
    st.info("No clusters available for selected categories.")

# Category analysis
st.subheader("🏬 Category-wise Store Distribution")

if category_col:
    category_data = (
        filtered_stores[category_col]
        .value_counts()
    )

    if not category_data.empty:
        st.bar_chart(category_data)
    else:
        st.info("No category data available.")

# Noise analysis
st.subheader("📍 Noise Location Analysis")

st.write(
    "Noise locations are stores that DBSCAN "
    "could not assign to any cluster."
)

st.metric("Unclustered Locations", noise)

# Cannibalization analysis
st.subheader("⚠️ Potential Store Catchment Overlap")

st.caption(
    "Nearby pairs are distance-based screening results, "
    "not proof of actual sales cannibalization."
)

if nearby.empty:
    st.info("No nearby store pairs were found.")
else:
    st.dataframe(
        nearby,
        use_container_width=True
    )
# ==========================================
# STEP 8: INTERACTIVE STORE SEARCH
# ==========================================

st.divider()

st.subheader("🔍 Interactive Store Search")

st.write(
    "Search any retail store in Dehradun "
    "to explore its details and DBSCAN cluster."
)

# Detect store name column
store_name_col = next(
    (
        c for c in [
            "name",
            "store_name",
            "shop_name",
            "retail_name",
            "store"
        ]
        if c in filtered_stores.columns
    ),
    None
)

if store_name_col:

    search_name = st.text_input(
        "🏬 Enter Store Name",
        placeholder="Example: Ahuja Dairy"
    )

    if search_name:

        search_results = filtered_stores[
            filtered_stores[store_name_col]
            .astype(str)
            .str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

        st.metric(
            "🔎 Matching Stores",
            len(search_results)
        )

        if not search_results.empty:

            st.success("Store details found!")

            st.dataframe(
                search_results,
                use_container_width=True
            )

            if "cluster" in search_results.columns:

                st.subheader("📍 Cluster Information")

                st.write(
                    "DBSCAN Cluster Numbers:",
                    search_results["cluster"]
                    .unique()
                    .tolist()
                )

        else:
            st.warning(
                "No store found. Try another store name."
            )

    else:
        st.info(
            "Enter a store name above to search."
        )

else:
    st.warning(
        "Store name column was not found in the dataset."
    )
    # ==========================================
# STEP 9: STORE DETAILS
# ==========================================

st.divider()

st.subheader("📍 Detailed Store Information")

if store_name_col:

    store_options = sorted(
        filtered_stores[store_name_col]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_store = st.selectbox(
        "Select a Store",
        store_options,
        key="store_details_select"
    )

    store_details = filtered_stores[
        filtered_stores[store_name_col].astype(str)
        == selected_store
    ]

    if not store_details.empty:

        st.markdown("### 🏬 Selected Store")

        st.dataframe(
            store_details,
            use_container_width=True
        )

        # Cluster Information
        if "cluster" in store_details.columns:

            cluster_number = store_details[
                "cluster"
            ].iloc[0]

            st.metric(
                "🔵 DBSCAN Cluster",
                cluster_number
            )

        # Coordinate Detection
        lat_col = next(
            (c for c in ["latitude", "lat"]
             if c in store_details.columns),
            None
        )

        lon_col = next(
            (c for c in ["longitude", "lon", "lng"]
             if c in store_details.columns),
            None
        )

        if lat_col and lon_col:

            d1, d2 = st.columns(2)

            d1.metric(
                "🌍 Latitude",
                round(float(store_details[lat_col].iloc[0]), 6)
            )

            d2.metric(
                "🌍 Longitude",
                round(float(store_details[lon_col].iloc[0]), 6)
            )

        # Nearby Risk Information
        if "store_1" in nearby.columns and "store_2" in nearby.columns:

            store_pairs = nearby[
                (nearby["store_1"].astype(str) == selected_store)
                |
                (nearby["store_2"].astype(str) == selected_store)
            ].copy()

            st.markdown("### ⚠️ Nearby Store Risk")

            st.metric(
                "Nearby Store Pairs",
                len(store_pairs)
            )

            if not store_pairs.empty:

                store_pairs["Risk Level"] = (
                    store_pairs["distance_meters"].apply(
                        lambda x: "High Risk" if x <= 200
                        else "Medium Risk" if x <= 500
                        else "Low Risk"
                    )
                )

                st.dataframe(
                    store_pairs,
                    use_container_width=True
                )

            else:
                st.info(
                    "No nearby store pairs found for this store."
                )

else:
    st.warning("Store name column is not available.")
# Store dataset
st.subheader("📋 Store Dataset")

st.dataframe(
    filtered_stores,
    use_container_width=True
)

# Download section
st.subheader("📥 Download Analysis")

st.download_button(
    "Download Complete Store Cluster CSV",
    data=stores.to_csv(index=False),
    file_name="store_clusters.csv",
    mime="text/csv"
)

st.download_button(
    "Download Filtered Store CSV",
    data=filtered_stores.to_csv(index=False),
    file_name="filtered_stores.csv",
    mime="text/csv"
)

st.download_button(
    "Download Nearby Store Pairs",
    data=nearby.to_csv(index=False),
    file_name="cannibalization_results.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")