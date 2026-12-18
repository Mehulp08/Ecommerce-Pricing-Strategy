# Ecommerce-Pricing-Strategy
E-commerce Pricing Strategy &amp; Customer Demand Analysis using Python, Oracle SQL and Power BI
# E-Commerce Pricing Strategy & Customer Demand Analysis

## Project Overview

This project analyzes e-commerce product pricing, discount strategies, product ratings, and customer engagement using Python, Oracle SQL, and Microsoft Power BI.

The objective is to understand whether higher discounts are associated with greater customer engagement, identify category-wise pricing patterns, and generate insights that can support better pricing decisions.

## Business Problem

E-commerce businesses frequently offer discounts to attract customers. However, higher discounts do not necessarily result in higher customer engagement.

This project investigates:

- Which product categories offer the highest discounts?
- Does a higher discount correspond to more customer ratings?
- Which discount ranges have higher average demand proxies?
- Which products receive the highest number of ratings?
- How does rating performance vary across product segments?

## Tools & Technologies

- Python – Data cleaning, preprocessing and exploratory data analysis
- Pandas & NumPy – Data manipulation
- Matplotlib & Seaborn – Data visualization
- Oracle SQL – Data storage, querying and analysis
- Microsoft Power BI – Interactive dashboard development
- Excel/CSV – Dataset handling

## Dataset

The project uses an Amazon India e-commerce product dataset.

Initial dataset: 551,585 records  
Cleaned pricing dataset: 490,422 records  
Demand-analysis dataset: 334,963 records

Important fields include:

- Product name
- Main category
- Subcategory
- Ratings
- Number of ratings
- Discount price
- Actual price

## Project Workflow

1. Data collection and understanding
2. Data cleaning and preprocessing using Python
3. Exploratory Data Analysis (EDA)
4. Data storage and analysis using Oracle SQL
5. SQL views for pricing, discount and rating analysis
6. Interactive dashboard development using Power BI
7. Business insights and interpretation

## Key Findings

- Higher discounts do not necessarily correspond to higher customer engagement.
- Women's clothing showed a median discount of approximately 62.22%.
- Accessories showed a median discount of approximately 56.77%.
- Stores showed a median discount of approximately 54.60%.
- Bags & luggage showed a median discount of approximately 50.91%.
- Home & kitchen and sports & fitness both showed median discounts of approximately 50.06%.

## Power BI Dashboard

The interactive dashboard includes:

- Total products
- Average actual price
- Average discount percentage
- Average discount price
- Average product rating
- Total demand proxy
- Category-wise average discount
- Discount band analysis
- Discount versus demand proxy
- Top 10 products by customer engagement
- Rating segment analysis

## Important Analytical Limitation

The dataset does not contain actual units sold or transaction-level sales data.

Therefore, the number of product ratings (`NO_OF_RATINGS`) is used as a customer engagement and demand proxy.

It should not be interpreted as actual sales volume or revenue.

## Project Structure

```text
Ecommerce-Pricing-Strategy/
│
├── data/
├── Python/
├── Sql/
├── Power BI/
├── reports/
├── README.md
├── requirements.txt
└── .gitignore
```

## Conclusion

This project demonstrates an end-to-end data analytics workflow, combining Python, SQL, and Power BI to explore e-commerce pricing strategies and customer engagement patterns.

It highlights how data analysis can help businesses evaluate discount strategies and understand category-level pricing behaviour.
