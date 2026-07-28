# ==========================================
# Restaurant Sales Analytics Project
# Author: Rashi Dewangan
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import os
# ------------------------------------------
# Load Dataset
# ------------------------------------------
df = pd.read_csv("../data/restaurant_sales.csv")

# ------------------------------------------
# Display Dataset
# ------------------------------------------
print("\n========== RESTAURANT SALES DATA ==========\n")
print(df.head())

# ------------------------------------------
# Dataset Information
# ------------------------------------------
print("\n========== DATASET INFORMATION ==========\n")
print(df.info())

print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())

# ------------------------------------------
# Create Total Amount Column
# ------------------------------------------
df["Total_Amount"] = df["Quantity"] * df["Price"]

# ------------------------------------------
# Basic Statistics
# ------------------------------------------
print("\n========== BASIC STATISTICS ==========\n")

print("Total Orders :", len(df))
print("Total Revenue : ₹", df["Total_Amount"].sum())
print("Average Order Value : ₹", round(df["Total_Amount"].mean(),2))
print("Maximum Order Value : ₹", df["Total_Amount"].max())
print("Minimum Order Value : ₹", df["Total_Amount"].min())

# ------------------------------------------
# Best Selling Food Item
# ------------------------------------------
print("\n========== BEST SELLING FOOD ITEMS ==========\n")

best_food = df.groupby("Food_Item")["Quantity"].sum().sort_values(ascending=False)

print(best_food)

# ------------------------------------------
# Revenue by Food Item
# ------------------------------------------
print("\n========== REVENUE BY FOOD ==========\n")

food_revenue = df.groupby("Food_Item")["Total_Amount"].sum().sort_values(ascending=False)

print(food_revenue)

# ------------------------------------------
# Revenue by Category
# ------------------------------------------
print("\n========== CATEGORY WISE REVENUE ==========\n")

category_revenue = df.groupby("Category")["Total_Amount"].sum().sort_values(ascending=False)

print(category_revenue)

# ------------------------------------------
# Payment Method Analysis
# ------------------------------------------
print("\n========== PAYMENT METHOD ==========\n")

payment = df["Payment_Method"].value_counts()

print(payment)

# ------------------------------------------
# Daily Revenue
# ------------------------------------------
print("\n========== DAILY REVENUE ==========\n")

daily_sales = df.groupby("Date")["Total_Amount"].sum()

print(daily_sales)

# ------------------------------------------
# Top Customers
# ------------------------------------------
print("\n========== TOP CUSTOMERS ==========\n")

top_customer = df.groupby("Customer_Name")["Total_Amount"].sum().sort_values(ascending=False)

print(top_customer)

# ------------------------------------------
# Most Ordered Category
# ------------------------------------------
print("\n========== MOST POPULAR CATEGORY ==========\n")

popular_category = df.groupby("Category")["Quantity"].sum().sort_values(ascending=False)

print(popular_category)

# ------------------------------------------
# Peak Order Time
# ------------------------------------------
df["Hour"] = pd.to_datetime(df["Time"]).dt.hour

peak_hour = df.groupby("Hour")["Order_ID"].count()

print("\n========== PEAK ORDER HOURS ==========\n")
print(peak_hour)

# ------------------------------------------
# Create Charts Folder
# ------------------------------------------
if not os.path.exists("../charts"):
    os.makedirs("../charts")

# ------------------------------------------
# Chart 1 - Best Selling Food
# ------------------------------------------
plt.figure(figsize=(8,5))

best_food.plot(kind="bar")

plt.title("Best Selling Food Items")

plt.xlabel("Food Item")

plt.ylabel("Quantity Sold")

plt.tight_layout()

plt.savefig("../charts/best_selling_food.png")

plt.show()

# ------------------------------------------
# Chart 2 - Category Revenue
# ------------------------------------------
plt.figure(figsize=(8,5))

category_revenue.plot(kind="bar", color="orange")

plt.title("Revenue by Category")

plt.xlabel("Category")

plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("../charts/category_revenue.png")

plt.show()

# ------------------------------------------
# Chart 3 - Payment Methods
# ------------------------------------------
plt.figure(figsize=(6,6))

payment.plot(kind="pie", autopct="%1.1f%%", startangle=90)

plt.ylabel("")

plt.title("Payment Method Distribution")

plt.tight_layout()

plt.savefig("../charts/payment_method.png")

plt.show()

plt.figure(figsize=(8,5))

daily_sales.plot(marker='o')

plt.title("Daily Revenue")

plt.xlabel("Date")

plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("../charts/daily_revenue.png")

plt.show()

# ------------------------------------------
# Chart 5 - Peak Order Hours
# ------------------------------------------
plt.figure(figsize=(8,5))

peak_hour.plot(kind="line", marker='o')

plt.title("Peak Order Hours")

plt.xlabel("Hour")

plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig("../charts/peak_hours.png")

plt.show()

# ------------------------------------------
# Export Summary Report
# ------------------------------------------
summary = pd.DataFrame({
    "Metric":[
        "Total Orders",
        "Total Revenue",
        "Average Order Value"
    ],
    "Value":[
        len(df),
        df["Total_Amount"].sum(),
        round(df["Total_Amount"].mean(),2)
    ]
})

summary.to_csv("../report_summary.csv", index=False)

# ------------------------------------------
# End
# ------------------------------------------
print("\n===================================")
print("Restaurant Sales Analytics Completed")
print("===================================")

print("\nCharts Saved Successfully!")

print("Summary Report Saved!")

print("Project Executed Successfully.")