import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Data Visualizer", layout="wide")
st.title("📊 Sales Data Visualizer")

# Sidebar: File uploader
uploaded_file = st.sidebar.file_uploader("📁 Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    # Read uploaded CSV
    try:
        df = pd.read_csv(uploaded_file, parse_dates=["Date"])
    except Exception as e:
        st.error(f"Error reading CSV file: {e}")
    else:
        # Process weekly aggregation
        df["Week"] = df["Date"].dt.to_period("W").dt.start_time

        # Sidebar: Visualization type
        graph_type = st.sidebar.radio("Select Chart Type", ["Line Graph", "Bar Graph", "Histogram"])

        # Optional: Store filter if 'Store' column exists
        if "Store" in df.columns:
            stores = ["All"] + sorted(df["Store"].unique().tolist())
            selected_store = st.sidebar.selectbox("Select Store", stores)
            if selected_store != "All":
                df = df[df["Store"] == selected_store]

        # Group by week and sum sales
        if "Weekly_Sales" not in df.columns:
            st.warning("The dataset must have a 'Weekly_Sales' column.")
        else:
            weekly_sales = df.groupby("Week")["Weekly_Sales"].sum().reset_index()

            # Create chart
            fig = None
            if graph_type == "Line Graph":
                fig = px.line(weekly_sales, x="Week", y="Weekly_Sales", title="📈 Weekly Sales (Line Chart)")
            elif graph_type == "Bar Graph":
                fig = px.bar(weekly_sales, x="Week", y="Weekly_Sales", title="📊 Weekly Sales (Bar Chart)")
                fig.update_layout(bargap=0.3)
            elif graph_type == "Histogram":
                fig = px.histogram(weekly_sales, x="Week", y="Weekly_Sales", title="📉 Weekly Sales (Histogram)")
                fig.update_layout(bargap=0.3)

            # Show chart
            st.plotly_chart(fig, use_container_width=True)

else:
    st.info("📌 Please upload a CSV file to get started.")

