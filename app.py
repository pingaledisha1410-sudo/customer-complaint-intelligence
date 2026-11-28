
import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Customer Complaint Intelligence",
    page_icon="📊",
    layout="wide"
)

# Main Title
st.title("📊 Customer Complaint Intelligence System")
st.caption("📈 Analyze | Monitor | Manage Customer Complaints")
st.divider()

# Sidebar Navigation
st.sidebar.title("📌 Navigation")
st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "Select Page",
    ["🏠 Home", "📊 Complaint Analysis"],
    key="page_navigation"
)

# Home Page
if page == "🏠 Home":
    st.header("👋 Welcome to Customer Complaint Intelligence")
    st.write(
        "This application helps analyze customer complaints, "
        "understand customer sentiment and monitor complaint status."
    )
    st.info("📂 Go to Complaint Analysis to explore your complaint data.")

# Complaint Analysis Page
elif page == "📊 Complaint Analysis":

    st.header("📊 Complaint Analysis")

    file = st.file_uploader(
        "📁 Upload Customer Complaint CSV",
        type=["csv"],
        key="complaint_file"
    )

    if file is not None:

        df = pd.read_csv(file)

        required_columns = [
            "Complaint_ID", "Customer_Name", "Category",
            "Complaint", "Sentiment", "Status"
        ]

        if not all(col in df.columns for col in required_columns):
            st.error("⚠️ Please upload a valid complaint CSV file.")

        else:

            st.subheader("📌 Complaint Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric("📋 Total Complaints", len(df))
            col2.metric("🟠 Open Complaints", len(df[df["Status"] == "Open"]))
            col3.metric("🟢 Closed Complaints", len(df[df["Status"] == "Closed"]))

            st.divider()

            # Filters
            st.subheader("🔎 Filter Complaints")

            col1, col2, col3 = st.columns(3)

            with col1:
                category = st.selectbox(
                    "📂 Select Category",
                    ["All"] + sorted(df["Category"].dropna().unique().tolist()),
                    key="category_filter"
                )

            with col2:
                status = st.selectbox(
                    "📌 Select Status",
                    ["All"] + sorted(df["Status"].dropna().unique().tolist()),
                    key="status_filter"
                )

            with col3:
                sentiment = st.selectbox(
                    "😊 Select Sentiment",
                    ["All"] + sorted(df["Sentiment"].dropna().unique().tolist()),
                    key="sentiment_filter"
                )

            filtered_df = df.copy()

            if category != "All":
                filtered_df = filtered_df[filtered_df["Category"] == category]

            if status != "All":
                filtered_df = filtered_df[filtered_df["Status"] == status]

            if sentiment != "All":
                filtered_df = filtered_df[filtered_df["Sentiment"] == sentiment]

            st.subheader("📄 Filtered Complaint Data")
            st.dataframe(filtered_df, use_container_width=True)

            # Download
            csv_data = filtered_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Filtered CSV",
                data=csv_data,
                file_name="filtered_complaints.csv",
                mime="text/csv"
            )

            st.divider()

            # Search
            st.subheader("🔍 Search Complaint by ID")

            complaint_id = st.number_input(
                "Enter Complaint ID",
                min_value=101,
                step=1,
                key="search_complaint_id"
            )

            if st.button("🔎 Search Complaint"):
                result = df[df["Complaint_ID"] == complaint_id]

                if not result.empty:
                    st.success("✅ Complaint Found!")
                    st.dataframe(result, use_container_width=True)
                else:
                    st.warning("⚠️ Complaint Not Found.")

            st.divider()

            # Charts
            st.header("📈 Complaint Analysis Dashboard")

            chart1, chart2, chart3 = st.columns(3)

            with chart1:
                st.subheader("📌 Status Distribution")
                status_counts = df["Status"].value_counts()
                st.bar_chart(status_counts)

            with chart2:
                st.subheader("📂 Category Analysis")
                category_counts = df["Category"].value_counts()
                st.bar_chart(category_counts)

            with chart3:
                st.subheader("😊 Sentiment Distribution")
                sentiment_counts = df["Sentiment"].value_counts()
                st.bar_chart(sentiment_counts)

            st.divider()

            # Insights
            st.header("💡 Key Insights")

            top_category = df["Category"].value_counts().idxmax()
            top_sentiment = df["Sentiment"].value_counts().idxmax()

            negative_count = len(df[df["Sentiment"] == "Negative"])

            negative_percentage = (
                negative_count / len(df) * 100 if len(df) > 0 else 0
            )

            insight1, insight2, insight3 = st.columns(3)

            insight1.info(f"📂 Top Category: {top_category}")
            insight2.info(f"😊 Most Common Sentiment: {top_sentiment}")
            insight3.metric("🔴 Negative Complaints", f"{negative_percentage:.1f}%")

    else:
        st.info("📁 Please upload your customer complaint CSV file to continue.")
