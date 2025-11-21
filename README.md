# Loan Data Analytics Project

## Overview
This project includes:
- Loan data cleaning and preprocessing (Python) 
- SQL schemas and synthetic datasets for branches, customers, and loans 
- SQL analytics queries for insights (defaults, branch ranking, exposures)

## Files Included
- **main.py** → Data cleaning, feature engineering, ML model, visualizations.
- **loan_data.csv** → Raw dataset.
- **cleaned_loan_data.csv** → Output of cleaning script.
- **loan_combined.sql / operations.sql** → Schema + synthetic data + analytical SQL.

## Key Steps

### 1. Data Preprocessing
- Fix malformed values  
- Handle duplicates & outliers  
- Normalize phones  
- Create derived features (EMI, repayment score)  
- Build logistic regression model to predict default probability  

### 2. SQL Schema
- Tables: `branches`, `customers`, `loans`
- 1200+ synthetic customer records
- Loan distribution across 5 branches

### 3. Analytics Performed
- Branch-wise loan count
- Overdue/default customer detection
- Default count by customer segment
- Branch ranking by defaulters
- Approved vs Rejected loan stats
- High-risk customer identification

## Visualizations
- Default probability distribution  
- Approval trend by year  
- Approval rate by loan type  
- Branch repayment performance  

## Output
Cleaned dataset saved as:
```
cleaned_loan_data.csv
```

## How to Run
```
python main.py
```

## Requirements
- pandas  
- matplotlib  
- sklearn  


## Power BI Dashboard
- **BankLoanDA.pbix** → Complete interactive loan analytics dashboard (Power BI).
