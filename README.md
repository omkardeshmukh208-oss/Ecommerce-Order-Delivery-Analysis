# E-Commerce Order & Delivery Performance Analysis

## Project Overview

This project analyzes the Brazilian E-Commerce Public Dataset by Olist to understand order performance, delivery efficiency, customer satisfaction, product categories, and seller performance.

The project uses Python for data cleaning and exploratory data analysis, MySQL for database storage and SQL analysis, and Power BI for interactive dashboard visualization.

## Objectives

- Analyze overall order and payment performance.
- Evaluate delivery time and on-time delivery rates.
- Identify top-performing product categories and sellers.
- Understand customer review scores and satisfaction.
- Compare order volumes and delivery performance across Brazilian states.
- Build an interactive Power BI dashboard.

## Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **Database:** MySQL
- **Query Language:** SQL
- **Visualization:** Power BI
- **Development Environment:** VS Code, Jupyter Notebook
- **Version Control:** Git and GitHub

## Dataset

Source: [Brazilian E-Commerce Public Dataset by Olist – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about customers, orders, order items, payments, reviews, products, sellers, geolocation, and product category translations.

## Project Structure

```text
Ecommerce-Order-Delivery-Analysis/
│
├── dataset/
│   ├── cleaned/
│   └── raw CSV files
│
├── python/
│   ├── inspect_dataset.py
│   ├── data_cleaning.py
│   ├── verify_cleaned_data.py
│   ├── eda_analysis.py
│   ├── category_seller_analysis.py
│   ├── regional_analysis.py
│   ├── visualizations.py
│   └── load_to_mysql.py
│
├── sql/
│   └── ecommerce_analysis.sql
│
├── powerbi/
│   └── Ecommerce_Order_Delivery_Dashboard.pbix
│
├── images/
│   ├── monthly_orders.png
│   ├── top_categories.png
│   ├── delivery_status.png
│   ├── review_scores.png
│   └── top_states.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Cleaning & Analysis

The project includes:

1. Dataset inspection and data quality checking.
2. Removal of duplicate records.
3. Handling of missing values.
4. Date and timestamp conversion.
5. Exploratory data analysis using Python.
6. Category-wise, seller-wise, and regional analysis.
7. Importing cleaned datasets into MySQL.
8. SQL queries to extract meaningful business insights.

## Key Business Insights

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Total Payment Value | R$16,008,872.12 |
| Total Order Items | 112,650 |
| Unique Customers | 96,096 |
| Average Order Value | R$160.99 |
| Average Delivery Time | 12.56 days |
| On-Time Delivery Rate | 91.89% |
| Average Review Score | 4.09 / 5 |

### Additional Findings

- São Paulo recorded the highest order volume, with 41,746 orders.
- Health & Beauty was the highest-revenue product category, generating approximately R$1.26 million in item sales.
- The average delivery time in São Paulo was 8.76 days.
- Some lower-volume states recorded considerably longer average delivery times.
- The overall average customer review score was 4.09 out of 5.

## Power BI Dashboard

![Power BI Dashboard](images/dashboard.png)

The Power BI dashboard includes five visualizations:

1. Monthly Orders Trend
2. Top 10 Product Categories
3. Delivery Status Distribution
4. Review Score Distribution
5. Top 10 Customer States

The dashboard helps understand order trends, product performance, delivery efficiency, and customer feedback.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/omkardeshmukh208-oss/Ecommerce-Order-Delivery-Analysis.git
```

### 2. Navigate to the project folder

```bash
cd Ecommerce-Order-Delivery-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Python scripts

```bash
python python/inspect_dataset.py
python python/data_cleaning.py
python python/eda_analysis.py
python python/category_seller_analysis.py
python python/regional_analysis.py
python python/visualizations.py
```

### 7. Database Setup

- Create a MySQL database named `ecommerce_analysis`.
- Configure your MySQL credentials in a local `.env` file.
- Run the MySQL import script after preparing the cleaned datasets.

```bash
python python/load_to_mysql.py
```

- Execute the SQL queries available in `sql/ecommerce_analysis.sql` using MySQL Workbench.

### 8. Open the Power BI Dashboard

Open `powerbi/Ecommerce_Order_Delivery_Dashboard.pbix` using Power BI Desktop.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, starting from raw dataset inspection and cleaning to exploratory analysis, SQL querying, and interactive dashboard development.

It helped develop practical skills in Python, SQL, MySQL, data visualization, and business analysis.

---

**Project Type:** Data Analytics

**Author:** [Omkar Deshmukh](https://github.com/omkardeshmukh208-oss)
