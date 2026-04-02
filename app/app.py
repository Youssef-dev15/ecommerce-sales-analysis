import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 E-commerce Sales Dashboard")
st.markdown("This dashboard provides insights into sales performance, customer behavior, and product trends.")


df = pd.read_csv("../data/clean_data.csv")

total_revenue = df['TotalPrice'].sum()
total_orders = df['InvoiceNo'].nunique()
total_customers = df['CustomerID'].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"{total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Total Customers", total_customers)

st.divider()


country_sales = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10)
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)


col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10,6))
    sns.barplot(x=country_sales.values, y=country_sales.index, ax=ax)
    ax.set_title("Revenue by Country")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10,6))
    sns.barplot(x=top_products.values, y=top_products.index, ax=ax)
    ax.set_title("Top Products")
    ax.set_xlabel("Quantity")
    ax.set_ylabel("Product")
    st.pyplot(fig)

st.divider()

col3, col4 = st.columns(2)

with col3:
    st.subheader("Sales by Month")
    monthly_sales = df.groupby('Month')['TotalPrice'].sum().sort_index()
    st.line_chart(monthly_sales)

with col4:
    st.subheader("Sales by Hour")
    hourly_sales = df.groupby('hour')['TotalPrice'].sum().sort_index()
    st.line_chart(hourly_sales)