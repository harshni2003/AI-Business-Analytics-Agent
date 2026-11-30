
import streamlit as st
import pandas as pd
import altair as alt
from ai_assistant import ask_business_question

st.title("AI Business Analytics & Decision Support Agent")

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
    st.subheader("Business KPIs")

    required_columns = [
        "OrderID",
        "Price",
        "Cost"
    ]

    if all(column in data.columns for column in required_columns):

        data["Price"] = pd.to_numeric(
            data["Price"], errors="coerce"
        )

        data["Cost"] = pd.to_numeric(
            data["Cost"], errors="coerce"
        )

        total_revenue = data["Price"].sum()
        total_cost = data["Cost"].sum()

        total_profit = total_revenue - total_cost

        total_orders = data["OrderID"].nunique()

        profit_margin = (
            (total_profit / total_revenue) * 100
            if total_revenue != 0
            else 0
        )

        # Display KPI cards
        col1, col2 = st.columns(2)

        col1.metric(
            "Total Revenue",
            f"{total_revenue:,.2f}"
        )

        col2.metric(
            "Total Cost",
            f"{total_cost:,.2f}"
        )

        col3, col4 = st.columns(2)

        col3.metric(
            "Total Profit",
            f"{total_profit:,.2f}"
        )

        col4.metric(
            "Total Orders",
            f"{total_orders:,}"
        )

        st.metric(
            "Profit Margin",
            f"{profit_margin:.2f}%"
        )

        # ADD THE CHART CODE HERE
        
        # Business Data Visualization
        st.subheader("Business Data Visualization")

        # Revenue by Product
        if "Product" in data.columns:

            product_revenue = (
                data.groupby("Product", as_index=False)["Price"]
                .sum()
                .rename(columns={"Price": "Revenue"})
                .sort_values("Revenue", ascending=False)
            )

            st.write("Revenue by Product")

            product_chart = alt.Chart(product_revenue).mark_bar().encode(
                x=alt.X("Revenue:Q", title="Revenue"),
                y=alt.Y("Product:N", sort="-x", title="Product"),
                tooltip=["Product", "Revenue"]
            )

            st.altair_chart(product_chart, use_container_width=True)

        # Revenue by Region
        if "Region" in data.columns:

            region_revenue = (
                data.groupby("Region", as_index=False)["Price"]
                .sum()
                .rename(columns={"Price": "Revenue"})
                .sort_values("Revenue", ascending=False)
            )

            st.write("Revenue by Region")

            region_chart = alt.Chart(region_revenue).mark_bar().encode(
                x=alt.X("Revenue:Q", title="Revenue"),
                y=alt.Y("Region:N", sort="-x", title="Region"),
                tooltip=["Region", "Revenue"]
            )

            st.altair_chart(region_chart, use_container_width=True)

        # Revenue by Sales Channel
        if "SalesChannel" in data.columns:

            channel_revenue = (
                data.groupby("SalesChannel", as_index=False)["Price"]
                .sum()
                .rename(columns={"Price": "Revenue"})
                .sort_values("Revenue", ascending=False)
            )

            st.write("Revenue by Sales Channel")

            channel_chart = alt.Chart(channel_revenue).mark_bar().encode(
                x=alt.X("Revenue:Q", title="Revenue"),
                y=alt.Y("SalesChannel:N", sort="-x", title="Sales Channel"),
                tooltip=["SalesChannel", "Revenue"]
            )

            st.altair_chart(channel_chart, use_container_width=True)

        # Profit by Region
        if "Region" in data.columns:

            data["Profit"] = data["Price"] - data["Cost"]

            region_profit = (
                data.groupby("Region", as_index=False)["Profit"]
                .sum()
                .sort_values("Profit", ascending=False)
            )

            st.subheader("Profit Analysis")
            st.write("Profit by Region")

            profit_chart = alt.Chart(region_profit).mark_bar().encode(
                x=alt.X("Profit:Q", title="Profit"),
                y=alt.Y("Region:N", sort="-x", title="Region"),
                tooltip=["Region", "Profit"]
            )

            st.altair_chart(profit_chart, use_container_width=True)

        # Business Insights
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
    # AI Business Assistant

    st.subheader("🤖 AI Business Assistant")

    st.write(
        "Ask questions about your uploaded business data."
    )

    question = st.text_input(
        "Enter your business question:"
    )

    if st.button("Ask AI"):

        if question:

            # Prepare business data summary
            business_summary = data.describe().to_string()

            # Add revenue by region
            revenue_by_region = (
                data.groupby("Region")["Price"]
                .sum()
                .to_string()
            )

            business_summary += (
                "\n\nRevenue by Region:\n"
                + revenue_by_region
            )

            # Ask the AI
            answer = ask_business_question(
                question,
                business_summary
            )

            # Display AI response
            st.subheader("AI Answer")
            st.write(answer)

        else:
            st.warning("Please enter a question.")
