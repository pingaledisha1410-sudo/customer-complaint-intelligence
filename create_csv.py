
import pandas as pd

data = [
    [101, "Aarav Sharma", "Delivery", "My order is delayed by two days. I have not received any update.", "Negative", "Open", 1499, 0],
    [102, "Neha Patil", "Refund", "I returned my headphones but my refund is still pending.", "Negative", "In Progress", 2499, 2499],
    [103, "Rohan Kulkarni", "Product", "The water bottle I received is broken and leaking.", "Negative", "Open", 599, 599],
    [104, "Priya Deshmukh", "Payment", "Money was deducted from my bank account but my order was not placed.", "Negative", "In Progress", 899, 899],
    [105, "Ishita Joshi", "Service", "Customer support resolved my issue quickly. Very helpful service.", "Positive", "Closed", 1200, 0],
    [106, "Omkar Jadhav", "Delivery", "My parcel was delivered to the wrong address.", "Negative", "Open", 1799, 0],
    [107, "Sneha More", "Product", "The phone case is excellent quality. I am happy with it.", "Positive", "Closed", 399, 0],
    [108, "Aditya Pawar", "Refund", "I returned the wrong size product but have not received my refund.", "Negative", "In Progress", 1599, 1599],
    [109, "Kavya Nair", "Delivery", "My order shows delivered but I have not received the parcel.", "Negative", "Open", 2200, 0],
    [110, "Sahil Mehta", "Payment", "I was charged twice for the same order. Please refund the extra amount.", "Negative", "In Progress", 999, 999],
    [111, "Mira Shah", "Service", "I contacted support twice but my problem is still unresolved.", "Negative", "Open", 750, 0],
    [112, "Vedant Chavan", "Delivery", "My order arrived on time and the packaging was excellent.", "Positive", "Closed", 1350, 0],
    [113, "Ananya Rao", "Product", "My mixer grinder makes unusual noise and stops working.", "Negative", "In Progress", 3299, 3299],
    [114, "Kunal Bhosale", "Refund", "I received my refund today. Thank you for the quick response.", "Positive", "Closed", 1899, 0],
    [115, "Tanvi Kulkarni", "Other", "I received an order confirmation for an order I did not place.", "Neutral", "Open", 0, 0],
    [116, "Nikhil Sane", "Delivery", "My food delivery was very late and the food was cold.", "Negative", "In Progress", 649, 200],
    [117, "Riya Desai", "Payment", "Payment was successful and I received confirmation immediately.", "Positive", "Closed", 2100, 0],
    [118, "Atharva Patil", "Product", "One item is missing from my package.", "Negative", "Open", 2750, 550],
    [119, "Pooja Gawde", "Service", "The support team was polite but I am waiting for an update.", "Neutral", "In Progress", 1450, 0],
    [120, "Manav Desai", "Delivery", "My parcel arrived safely and on time. Great experience.", "Positive", "Closed", 999, 0]
]

columns = [
    "Complaint_ID",
    "Customer_Name",
    "Category",
    "Complaint",
    "Sentiment",
    "Status",
    "Order_Amount",
    "Refund_Amount"
]

df = pd.DataFrame(data, columns=columns)

df["Email"] = [
    name.lower().replace(" ", ".") + "@example.com"
    for name in df["Customer_Name"]
]

df["Created_At"] = pd.date_range(
    start="2026-11-20",
    periods=len(df),
    freq="12h"
).strftime("%Y-%m-%d %H:%M")

df = df[
    [
        "Complaint_ID", "Customer_Name", "Email",
        "Category", "Complaint", "Sentiment", "Status",
        "Order_Amount", "Refund_Amount", "Created_At"
    ]
]

df.to_csv("customer_complaints.csv", index=False)

print("CSV file created successfully!")
print("Total complaints:", len(df))
print(df.head())
