# 📊 E-commerce Sales Analysis & Dashboard

## 📌 Project Overview

This project focuses on analyzing an e-commerce dataset to uncover key business insights and build an interactive dashboard.

The goal is to transform raw transactional data into meaningful insights related to sales performance, customer behavior, and product trends.

---

## 🎯 Objectives

* Clean and preprocess raw data
* Perform exploratory data analysis (EDA)
* Identify key patterns and insights
* Build an interactive dashboard using Streamlit

---

## 🧹 Data Cleaning

The dataset was cleaned by:

* Removing missing values in key columns (`CustomerID`, `Description`)
* Removing duplicate records
* Filtering invalid values (negative quantity or price)
* Converting date columns to datetime format

---

## ⚙️ Feature Engineering

New features were created to enhance analysis:

* **TotalPrice** = Quantity × UnitPrice
* **Month** from transaction date
* **Hour** from transaction time
* **DayOfWeek**
* **CustomerTotal** (total spent per customer)
* **BasketTotal** (total value per order)
* **IsWeekend** indicator

---

## 📊 Key Insights

* A small number of products generate a large portion of total sales
* Revenue is highly concentrated in a few countries, especially the United Kingdom
* Sales show strong seasonality, with peaks in the last quarter of the year
* Customer activity is highest during late morning and early afternoon
* A small group of customers contributes significantly to total revenue

---

## 📈 Dashboard Features

The interactive dashboard includes:

* Key metrics (Total Revenue, Orders, Customers)
* Revenue by country
* Top selling products
* Sales trends by month
* Sales distribution by hour

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib & Seaborn
* Streamlit

---

## ▶️ How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/your-username/ecommerce-sales-analysis.git
cd ecommerce-sales-analysis
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the dashboard:

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
ecommerce-sales-analysis/
│
├── data/
│   ├── OnlineRetail.csv
│   └── clean_data.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🚀 Future Improvements

* Add interactive filters (date, country, product)
* Deploy the dashboard online
* Integrate advanced analytics (customer segmentation, forecasting)

---

## 👤 Author

Youssef Ben Othmen 
LinkedIn: https://www.linkedin.com/in/youssef-ben-othmen-463b99331/
GitHub:https://github.com/Youssef-dev15
Email : youssefbenothmen285@gmail.com
