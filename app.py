import streamlit as st
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Customer Complaint Intelligence",
    page_icon="📋",
    layout="wide"
)

CSV_FILE = "customer_complaints.csv"

# ---------------- LIGHT THEME ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #F0FDFA 0%, #FFFFFF 55%, #F0FDFA 100%);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #115E59 !important;
}

p, label {
    color: #334155;
}

.stButton > button {
    background-color: #0F766E;
    color: white !important;
    border-radius: 10px;
    border: none;
    min-height: 45px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #14B8A6;
    color: white !important;
}

.stTextInput input, .stTextArea textarea {
    border-radius: 9px;
}

[data-testid="stSidebar"] {
    background-color: #CCFBF1;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 18px !important;
    font-weight: 600 !important;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #D1FAE5;
    padding: 16px;
    border-radius: 14px;
}

div[data-testid="stForm"] {
    background-color: white;
    border: 1px solid #D1FAE5;
    border-radius: 15px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATA ----------------
columns = [
    "Complaint_ID", "Customer_Name", "Email", "Category",
    "Complaint", "Sentiment", "Status", "Order_Amount",
    "Refund_Amount", "Created_At"
]


def load_data():
    if os.path.exists(CSV_FILE):
        try:
            df = pd.read_csv(CSV_FILE)

            for col in columns:
                if col not in df.columns:
                    df[col] = 0 if col in [
                        "Order_Amount", "Refund_Amount"
                    ] else ""

            df = df[columns]
            df["Complaint_ID"] = pd.to_numeric(
                df["Complaint_ID"], errors="coerce"
            )
            df = df.dropna(subset=["Complaint_ID"])
            df["Complaint_ID"] = df["Complaint_ID"].astype(int)

            return df

        except Exception:
            return pd.DataFrame(columns=columns)

    return pd.DataFrame(columns=columns)


def save_data(df):
    df.to_csv(CSV_FILE, index=False)


# ---------------- SENTIMENT ----------------
def detect_sentiment(message):
    text = str(message).lower()

    negative_words = [
        "bad", "worst", "late", "delay", "damaged", "broken",
        "refund", "wrong", "not received", "unhappy", "poor",
        "disappointed", "issue", "problem", "missing", "cancel",
        "complaint", "never", "fraud", "lost", "defective"
    ]

    positive_words = [
        "good", "great", "excellent", "happy", "thank",
        "awesome", "love", "satisfied", "helpful", "nice",
        "resolved", "perfect"
    ]

    neg = sum(word in text for word in negative_words)
    pos = sum(word in text for word in positive_words)

    if neg > pos:
        return "Negative"
    elif pos > neg:
        return "Positive"
    else:
        return "Neutral"


# ---------------- HEADER ----------------
st.markdown("""
<div style="
background:linear-gradient(120deg,#CCFBF1,#FFFFFF);
border:1px solid #99F6E4;
border-radius:18px;
padding:24px 28px;
margin-bottom:20px;
">
<h1 style="margin:0;color:#0F766E !important;">
Customer Complaint Intelligence System
</h1>
<p style="margin:8px 0 0 0;color:#475569;">
Customer Support and Complaint Analytics Portal
</p>
</div>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------
st.sidebar.markdown("""
<div style="
background:#FFFFFF;
border-radius:15px;
padding:16px;
text-align:center;
border:1px solid #99F6E4;
margin-bottom:15px;
">
<h3 style="margin:0;color:#0F766E !important;">
Customer Support Portal
</h3>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    [
        "📝 Submit Complaint",
        "🔎 Track Complaint",
        "📊 Admin Analytics Dashboard"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Customer Complaint Intelligence System")

df = load_data()


# =====================================================
# SUBMIT COMPLAINT
# =====================================================
if page == "📝 Submit Complaint":

    st.markdown("## 📝 Submit Your Complaint")
    st.write("Please fill in the details below to submit your complaint.")

    with st.form("complaint_form", clear_on_submit=True):

        customer_name = st.text_input("Full Name")
        email = st.text_input("Email Address")

        category = st.selectbox(
            "Complaint Category",
            ["Delivery", "Product", "Payment", "Refund", "Support", "Other"]
        )

        complaint = st.text_area(
            "Describe Your Complaint",
            placeholder="Please explain your issue...",
            height=150
        )

        order_amount = st.number_input(
            "Order Amount (₹)",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

        submitted = st.form_submit_button(
            "📩 Submit Complaint",
            use_container_width=True
        )

    if submitted:

        if not customer_name.strip():
            st.error("Please enter your name.")

        elif not email.strip() or "@" not in email or "." not in email:
            st.error("Please enter a valid email address.")

        elif not complaint.strip():
            st.error("Please describe your complaint.")

        else:

            complaint_id = (
                101 if df.empty
                else int(df["Complaint_ID"].max()) + 1
            )

            sentiment = detect_sentiment(complaint)

            new_record = {
                "Complaint_ID": complaint_id,
                "Customer_Name": customer_name.strip(),
                "Email": email.strip(),
                "Category": category,
                "Complaint": complaint.strip(),
                "Sentiment": sentiment,
                "Status": "Open",
                "Order_Amount": order_amount,
                "Refund_Amount": 0,
                "Created_At": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }

            df = pd.concat(
                [df, pd.DataFrame([new_record])],
                ignore_index=True
            )

            save_data(df)

            st.success("Your complaint has been submitted successfully!")

            st.markdown(
                f"""
                <div style="
                background:#CCFBF1;
                border:1px solid #5EEAD4;
                border-radius:15px;
                padding:22px;
                text-align:center;
                ">
                <h3 style="color:#0F766E !important;">
                Your Complaint ID
                </h3>
                <h1 style="color:#0F766E !important;">
                {complaint_id}
                </h1>
                <p>Please save this ID to track your complaint.</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.info(f"Detected Sentiment: {sentiment}")


# =====================================================
# TRACK COMPLAINT
# =====================================================
elif page == "🔎 Track Complaint":

    st.markdown("## 🔎 Track Your Complaint")
    st.write("Enter your Complaint ID to check the current status.")

    complaint_id_input = st.number_input(
        "Complaint ID",
        min_value=1,
        step=1,
        value=101
    )

    if st.button("🔍 Search Complaint", use_container_width=True):

        if not df.empty:

            result = df[df["Complaint_ID"] == complaint_id_input]

            if not result.empty:

                record = result.iloc[0]

                st.success("Complaint found!")

                st.markdown("### 📄 Complaint Details")

                st.write(f"**Complaint ID:** {record['Complaint_ID']}")
                st.write(f"**Customer Name:** {record['Customer_Name']}")
                st.write(f"**Category:** {record['Category']}")
                st.write(f"**Status:** {record['Status']}")
                st.write(f"**Sentiment:** {record['Sentiment']}")
                st.write(f"**Complaint:** {record['Complaint']}")
                st.write(f"**Date:** {record['Created_At']}")

                if record["Status"] == "Closed":
                    st.success("Your complaint has been resolved/closed.")
                else:
                    st.info("Your complaint is currently being reviewed.")

            else:
                st.error("Complaint ID not found.")

        else:
            st.warning("No complaints are available yet.")


# =====================================================
# ADMIN ANALYTICS DASHBOARD
# =====================================================
elif page == "📊 Admin Analytics Dashboard":

    st.markdown("## Admin Analytics Dashboard")

    if df.empty:

        st.warning("No complaint data available.")

    else:

        # -------- FILTERS --------
        st.markdown("### 🔍 Filters")

        f1, f2, f3 = st.columns(3)

        categories = sorted(df["Category"].dropna().unique().tolist())
        statuses = sorted(df["Status"].dropna().unique().tolist())
        sentiments = sorted(df["Sentiment"].dropna().unique().tolist())

        with f1:
            selected_categories = st.multiselect(
                "Category",
                categories,
                default=categories
            )

        with f2:
            selected_statuses = st.multiselect(
                "Status",
                statuses,
                default=statuses
            )

        with f3:
            selected_sentiments = st.multiselect(
                "Sentiment",
                sentiments,
                default=sentiments
            )

        filtered = df[
            df["Category"].isin(selected_categories) &
            df["Status"].isin(selected_statuses) &
            df["Sentiment"].isin(selected_sentiments)
        ].copy()

        # -------- KPI CARDS --------
        st.markdown("### 📈 Overview")

        total = len(filtered)
        open_count = (filtered["Status"] == "Open").sum()
        closed_count = (filtered["Status"] == "Closed").sum()
        negative_count = (filtered["Sentiment"] == "Negative").sum()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Complaints", total)
        c2.metric("Open Complaints", int(open_count))
        c3.metric("Closed Complaints", int(closed_count))
        c4.metric("Negative Complaints", int(negative_count))

        st.markdown("---")

        # -------- CATEGORY ANALYSIS --------
        st.markdown("### 📊 Category-wise Complaint Analysis")

        if not filtered.empty:

            category_status = (
                filtered.groupby(["Category", "Status"])
                .size()
                .reset_index(name="Count")
            )

            pastel_status = {
                "Open": "#99F6E4",
                "Closed": "#A7C7F7"
            }

            fig_category = px.bar(
                category_status,
                x="Category",
                y="Count",
                color="Status",
                barmode="group",
                color_discrete_map=pastel_status,
                text="Count"
            )

            fig_category.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font_color="#475569",
                legend_title_text="Complaint Status",
                height=400
            )

            fig_category.update_xaxes(showgrid=False)
            fig_category.update_yaxes(gridcolor="#E2E8F0")

            st.plotly_chart(
                fig_category,
                use_container_width=True
            )

        # -------- DONUT CHART --------
        st.markdown("### 🍩 Complaint Status Distribution")

        status_counts = filtered["Status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]

        status_colors = {
            "Open": "#99F6E4",
            "Closed": "#A7C7F7",
            "Pending": "#FDE68A",
            "In Progress": "#C7D2FE"
        }

        donut_colors = [
            status_colors.get(s, "#D1FAE5")
            for s in status_counts["Status"]
        ]

        fig_donut = go.Figure(
            data=[
                go.Pie(
                    labels=status_counts["Status"],
                    values=status_counts["Count"],
                    hole=0.58,
                    marker=dict(
                        colors=donut_colors,
                        line=dict(color="white", width=3)
                    ),
                    textinfo="label+percent",
                    textfont=dict(color="#475569"),
                )
            ]
        )

        fig_donut.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=400,
            showlegend=True,
            font_color="#475569"
        )

        st.plotly_chart(
            fig_donut,
            use_container_width=True
        )

        # -------- SENTIMENT --------
        st.markdown("### 🙂 Sentiment Analysis")

        sentiment_counts = (
            filtered["Sentiment"]
            .value_counts()
            .reset_index()
        )

        sentiment_counts.columns = ["Sentiment", "Count"]

        sentiment_colors = {
            "Positive": "#BBF7D0",
            "Negative": "#FBCFE8",
            "Neutral": "#BFDBFE"
        }

        sentiment_palette = [
            sentiment_colors.get(s, "#D1FAE5")
            for s in sentiment_counts["Sentiment"]
        ]

        fig_sentiment = px.bar(
            sentiment_counts,
            x="Sentiment",
            y="Count",
            color="Sentiment",
            text="Count",
            color_discrete_sequence=sentiment_palette
        )

        fig_sentiment.update_layout(
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#475569",
            height=350
        )

        fig_sentiment.update_xaxes(showgrid=False)
        fig_sentiment.update_yaxes(gridcolor="#E2E8F0")

        st.plotly_chart(
            fig_sentiment,
            use_container_width=True
        )

        # -------- REFUND ANALYSIS --------
        st.markdown("### 💰 Refund & Order Amount Analysis")

        filtered["Order_Amount"] = pd.to_numeric(
            filtered["Order_Amount"], errors="coerce"
        ).fillna(0)

        filtered["Refund_Amount"] = pd.to_numeric(
            filtered["Refund_Amount"], errors="coerce"
        ).fillna(0)

        total_order_amount = filtered["Order_Amount"].sum()
        total_refund_amount = filtered["Refund_Amount"].sum()

        r1, r2 = st.columns(2)

        r1.metric("Total Order Amount", f"₹{total_order_amount:,.0f}")
        r2.metric("Total Refund Amount", f"₹{total_refund_amount:,.0f}")

        refund_category = (
            filtered.groupby("Category")["Refund_Amount"]
            .sum()
            .reset_index()
        )

        fig_refund = px.bar(
            refund_category,
            x="Category",
            y="Refund_Amount",
            text="Refund_Amount",
            color="Category",
            color_discrete_sequence=[
                "#99F6E4",
                "#BFDBFE",
                "#BBF7D0",
                "#FED7AA",
                "#DDD6FE",
                "#FBCFE8"
            ]
        )

        fig_refund.update_layout(
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#475569",
            height=350,
            yaxis_title="Refund Amount (₹)"
        )

        fig_refund.update_xaxes(showgrid=False)
        fig_refund.update_yaxes(gridcolor="#E2E8F0")

        st.plotly_chart(
            fig_refund,
            use_container_width=True
        )

        # -------- COMPLAINT RECORDS --------
        st.markdown("### 📋 Complaint Records")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        # -------- DOWNLOAD --------
        st.download_button(
            label="⬇️ Download Complaint Data CSV",
            data=filtered.to_csv(index=False).encode("utf-8"),
            file_name="complaint_analysis.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.markdown("---")

        st.caption(
            "Customer Complaint Intelligence System | "
            "Complaint analysis and customer support"
        )