
import streamlit as st
import pandas as pd
import altair as alt
from ai_assistant import ask_business_question

st.markdown("""
<style>

/* Main website background */
.stApp {
    background-color: #f4f7fb;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Main headings */
h1, h2, h3 {
    color: #17365d;
    font-weight: 700;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #e3eaf3;
    padding: 22px 20px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(23, 54, 93, 0.06);
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #64748b;
    font-size: 15px;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #17365d;
    font-size: 26px;
    font-weight: 700;
}

/* Chart containers */
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"] {
    background-color: white;
    border: 1px solid #e3eaf3;
    border-radius: 14px;
    padding: 12px;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #e3eaf3;
    border-radius: 12px;
    overflow: hidden;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    border: 1px dashed #2563eb;
    border-radius: 14px;
    padding: 18px;
}

/* Buttons */
.stButton > button {
    background-color: #2563eb;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover {
    background-color: #17365d;
    color: white;
    border: none;
}

/* Section divider */
hr {
    border-color: #dbe4f0;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="AI Business Analytics",
    page_icon="📊",
    layout="wide"

)
st.html("""
<div style="
    background: linear-gradient(135deg, #17365d, #2563eb);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
">
    <h1 style="
        color: white;
        margin: 0 0 8px 0;
        font-size: 32px;
    ">
        📊 AI Business Analytics
    </h1>

    <p style="
        color: #dbeafe;
        font-size: 16px;
        margin: 0;
    ">
        Business Intelligence | Performance Monitoring | AI-Powered Insights
    </p>
</div>
""")

st.write(
    "Upload your business data to analyze it "
    "and generate useful business insights."
)


uploaded_file = st.file_uploader(
    "Upload your business CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.subheader("Business Data")
    st.dataframe(data)

    st.subheader("Basic Statistics")
    st.write(data.describe())

    # Business KPI calculations
    required_columns = [
        "OrderID",
        "Price",
        "Cost",
        "Quantity"
    ]

    if all(column in data.columns for column in required_columns):

        # Convert columns into numeric values
        for column in ["Price", "Cost", "Quantity"]:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            ).fillna(0)

        # Calculate business metrics
        data["Revenue"] = data["Price"] * data["Quantity"]
        data["Profit"] = (
            (data["Price"] - data["Cost"]) * data["Quantity"]
        )
        data["TotalCost"] = data["Cost"] * data["Quantity"]

        total_revenue = data["Revenue"].sum()
        total_cost = data["TotalCost"].sum()
        total_profit = data["Profit"].sum()

        total_orders = data["OrderID"].nunique()
        total_quantity = data["Quantity"].sum()

        profit_margin = (
            (total_profit / total_revenue) * 100
            if total_revenue != 0 else 0
        )

        average_order_value = (
            total_revenue / total_orders
            if total_orders > 0 else 0
        )

        revenue_per_unit = (
            total_revenue / total_quantity
            if total_quantity > 0 else 0
        )

        profit_per_order = (
            total_profit / total_orders
            if total_orders > 0 else 0
        )

        # Best performing region
        if "Region" in data.columns:
            profit_by_region = data.groupby("Region")["Profit"].sum()
            best_region = (
                profit_by_region.idxmax()
                if not profit_by_region.empty else "N/A"
            )
        else:
            best_region = "N/A"

        # Business Performance
        st.subheader("📈 Business Performance")

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.metric("💰 Total Revenue", f"₹{total_revenue:,.2f}")

        with col2:
            st.metric("💸 Total Cost", f"₹{total_cost:,.2f}")

        with col3:
            st.metric("📊 Total Profit", f"₹{total_profit:,.2f}")

        with col4:
            st.metric("📦 Total Orders", f"{total_orders:,}")

        with col5:
            st.metric("📈 Profit Margin", f"{profit_margin:.2f}%")

        # Advanced Business Insights
        st.subheader("🚀 Advanced Business Insights")

        col6, col7, col8, col9 = st.columns(4)

        with col6:
            st.metric(
                "Average Order Value",
                f"₹{average_order_value:,.2f}"
            )

        with col7:
            st.metric(
                "Revenue per Unit",
                f"₹{revenue_per_unit:,.2f}"
            )

        with col8:
            st.metric(
                "Profit per Order",
                f"₹{profit_per_order:,.2f}"
            )

        with col9:
            st.metric("Best Performing Region", str(best_region))

    else:
        st.warning(
            "Your CSV file must contain OrderID, Price, Cost, "
            "and Quantity columns."
        )


        # ADD THE CHART CODE HERE
        
        # Business Data Visualization
    st.subheader("📊 Business Data Visualization")

    # Create two columns for charts
    chart_col1, chart_col2 = st.columns(2)

    # Revenue by Product
    if "Product" in data.columns:

        product_revenue = (
            data.groupby("Product", as_index=False)["Price"]
            .sum()
            .rename(columns={"Price": "Revenue"})
            .sort_values("Revenue", ascending=False)
        )

        product_chart = alt.Chart(product_revenue).mark_bar(
            color="#2563eb",
            cornerRadiusEnd=5
        ).encode(
            x=alt.X("Revenue:Q", title="Revenue"),
            y=alt.Y("Product:N", sort="-x", title="Product"),
            tooltip=["Product", "Revenue"]
        ).properties(
            title="Revenue by Product",
            height=300
        )

        chart_col1.altair_chart(
            product_chart,
            use_container_width=True
        )


    # Revenue by Region
    if "Region" in data.columns:

        region_revenue = (
            data.groupby("Region", as_index=False)["Price"]
            .sum()
            .rename(columns={"Price": "Revenue"})
            .sort_values("Revenue", ascending=False)
        )

        region_chart = alt.Chart(region_revenue).mark_bar(
            color="#14b8a6",
            cornerRadiusEnd=5
        ).encode(
            x=alt.X("Revenue:Q", title="Revenue"),
            y=alt.Y("Region:N", sort="-x", title="Region"),
            tooltip=["Region", "Revenue"]
        ).properties(
            title="Revenue by Region",
            height=300
        )

        chart_col2.altair_chart(
            region_chart,
            use_container_width=True
        )


    # Revenue by Sales Channel
    if "SalesChannel" in data.columns:

        channel_revenue = (
            data.groupby("SalesChannel", as_index=False)["Price"]
            .sum()
            .rename(columns={"Price": "Revenue"})
            .sort_values("Revenue", ascending=False)
        )

        channel_chart = alt.Chart(channel_revenue).mark_bar(
            color="#8b5cf6",
            cornerRadiusEnd=5
        ).encode(
            x=alt.X("Revenue:Q", title="Revenue"),
            y=alt.Y(
                "SalesChannel:N",
                sort="-x",
                title="Sales Channel"
            ),
            tooltip=["SalesChannel", "Revenue"]
        ).properties(
            title="Revenue by Sales Channel",
            height=300
        )

        chart_col1.altair_chart(
            channel_chart,
            use_container_width=True
        )


    # Profit by Region
    if "Region" in data.columns:

        data["Profit"] = data["Price"] - data["Cost"]

        region_profit = (
            data.groupby("Region", as_index=False)["Profit"]
            .sum()
            .sort_values("Profit", ascending=False)
        )

        profit_chart = alt.Chart(region_profit).mark_bar(
            color="#f59e0b",
            cornerRadiusEnd=5
        ).encode(
            x=alt.X("Profit:Q", title="Profit"),
            y=alt.Y("Region:N", sort="-x", title="Region"),
            tooltip=["Region", "Profit"]
        ).properties(
            title="Profit by Region",
            height=300
        )

        chart_col2.altair_chart(
            profit_chart,
            use_container_width=True
        )
        # Business Insights
                # Download Business Report

        st.subheader("📥 Download Business Report")

        report_data = data.copy()

        report_data["Profit"] = (
            report_data["Price"] - report_data["Cost"]
        )

        csv_report = report_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Business Report",
            data=csv_report,
            file_name="business_analytics_report.csv",
            mime="text/csv"
        )
        st.subheader("Business Insights")

        # Calculate profit
        data["Profit"] = data["Price"] - data["Cost"]

        # Most Profitable Region
        if "Region" in data.columns:

            profit_by_region = data.groupby("Region")["Profit"].sum()

            best_region = profit_by_region.idxmax()
            highest_profit = profit_by_region.max()

            st.write("**Most Profitable Region:**", best_region)
            st.write("**Profit from this Region:**", f"{highest_profit:,.2f}")

        # Best Sales Channel
        if "SalesChannel" in data.columns:

            revenue_by_channel = data.groupby("SalesChannel")["Price"].sum()

            best_channel = revenue_by_channel.idxmax()
            highest_revenue = revenue_by_channel.max()

            st.write("**Best Sales Channel:**", best_channel)
            st.write("**Revenue from this Channel:**", f"{highest_revenue:,.2f}")
        
        # AI Business Recommendations
        st.subheader("AI Business Recommendations")

        if "Region" in data.columns and "Profit" in data.columns:

            region_profit = data.groupby("Region")["Profit"].sum()

            best_region = region_profit.idxmax()
            worst_region = region_profit.idxmin()

            st.write(
                f"Your highest profit comes from the {best_region} region."
            )

            st.write(
                f"The {worst_region} region has the lowest profit."
            )

            st.info(
                "Recommendation: Analyze the sales and costs in the "
                f"{worst_region} region to identify opportunities "
                "to improve profitability."
            )

        if "SalesChannel" in data.columns and "Price" in data.columns:

            channel_revenue = data.groupby("SalesChannel")["Price"].sum()

            best_channel = channel_revenue.idxmax()

            st.success(
                f"Recommendation: Focus on the {best_channel} "
                "sales channel because it generates the highest revenue."
            )


    else:
        st.warning(
            "Your CSV file must contain OrderID, Price, and Cost columns."
        )
    

    # ==========================================
    # AI BUSINESS ASSISTANT
    # ==========================================

    st.subheader("🤖 AI Business Assistant")

    with st.container(border=True):

        st.markdown("### Ask your business data")

        st.caption(
            "Get answers and insights from your uploaded dataset using AI."
        )

        # Prepare business data summary
        business_summary = data.describe(
            include="all"
        ).to_string()

        # Revenue by Region
        if "Region" in data.columns:

            revenue_by_region = (
                data.groupby("Region")["Revenue"]
                .sum()
                .to_string()
            )

            business_summary += (
                "\n\nRevenue by Region:\n"
                + revenue_by_region
            )

        # Profit by Region
        if "Region" in data.columns:

            profit_by_region = (
                data.groupby("Region")["Profit"]
                .sum()
                .to_string()
            )

            business_summary += (
                "\n\nProfit by Region:\n"
                + profit_by_region
            )

        # Chat history
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        # Display previous messages
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Ask question
        question = st.chat_input(
            "Ask something about your business..."
        )

        if question:

            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Analyzing your business data..."):

                    try:
                        answer = ask_business_question(
                            question,
                            business_summary
                        )

                        st.markdown(answer)

                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": answer
                        })

                    except Exception as e:

                        st.error(
                            "Unable to get an AI response. "
                            "Please check your Groq API connection."
                        )

                        st.caption(str(e))



        
