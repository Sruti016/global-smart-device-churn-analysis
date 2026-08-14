# 📱 Global Smart Device Sales & Customer Churn Analysis
`🔗 **Live Demo:** [smart-device-churn-analysis.streamlit.app](https://smart-device-churn-analysis.streamlit.app)`

## 📌 Overview
This project analyzes customer purchase behavior for MTN's smart device offerings (routers, MiFi, SIM cards) to identify the key factors driving customer churn. The goal is to help understand *why* customers stop buying/using specific tech products.

## 🎯 Problem Statement
Customer acquisition is more expensive than retention. This project investigates purchase patterns, satisfaction data, and regional trends to answer: **What drives customers to churn, and how can it be reduced?**

## 📂 Dataset
- **Source:** [MTN Nigeria Customer Churn (Kaggle)](https://www.kaggle.com/datasets/oluwademiladeadeniyi/mtn-nigeria-customer-churn)
- **Records:** 974 customer transactions (Jan–Mar 2025)
- **Features:** Device type, purchase date, price, revenue, tenure, satisfaction rating, churn status, churn reason, state

## 🔑 Key Insights
1. **Pricing is the #1 churn driver** — "High Call Tariffs" was the most common churn reason, ahead of network or service quality issues.
2. **Regional disparity in churn** — Adamawa state has the highest churn rate (~61%), significantly above the ~29% overall average.
3. **Satisfaction ≠ retention** — Churned customers actually reported slightly *higher* average satisfaction (3.05) than retained customers (2.91), suggesting price sensitivity outweighs service satisfaction as a churn driver.

## 🛠️ Tech Stack
- **Data Cleaning & EDA:** Python, Pandas, Matplotlib, Seaborn (Jupyter Notebook)
- **Dashboard:** Streamlit, Plotly

## 📊 Dashboard Preview


![Dashboard Overview](screenshots/overview.png)

![Device Analysis](screenshots/device_analysis.png)

## 🚀 How to Run Locally
```bash
# Clone the repository
git clone https://github.com/Sruti016/global-smart-device-churn-analysis.git
cd global-smart-device-churn-analysis

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
cd dashboard
streamlit run app.py
```

## 📁 Project Structure
```
global-smart-device-churn-analysis/
├── data/
│   ├── raw/                       # Original dataset
│   └── processed/                 # Cleaned dataset
├── notebooks/
│   └── 01_data_cleaning_eda.ipynb # Data cleaning & EDA
├── dashboard/
│   ├── .streamlit/
│   │   └── config.toml            # Dark theme config
│   └── app.py                     # Streamlit dashboard
├── screenshots/                   # Dashboard preview images
├── requirements.txt
└── README.md
```
