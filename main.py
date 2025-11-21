import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression

df = pd.read_csv(r"loan_data.csv")

#Fix malformed values
df['loan_id'] = df['loan_id'].astype(str).str.replace(r'\D', '', regex=True).astype(int)

# Fix data types
df['loan_start_date'] = pd.to_datetime(df['loan_start_date'])
df['age'] = df['age'].astype('Int64')
df['phone'] = df['phone'].astype(str)

# Standardize categorical values
df['loan_status'] = df['loan_status'].str.lower().str.strip()

# Detect duplicates
df.duplicated().sum()
df = df.drop_duplicates()

# Remove outliers
Q1 = df['loan_amount'].quantile(0.25)
Q3 = df['loan_amount'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['loan_amount'] >= Q1 - 1.5*IQR) & (df['loan_amount'] <= Q3 + 1.5*IQR)]

# Fix inconsistent phone numbers
df['phone'] = df['phone'].str.replace(r'\D', '', regex=True)
df = df[df['phone'].str.len() == 10]

# Create new features
df['emi'] = (df['loan_amount'] / df['loan_duration_months']).round()

#============================================================================================

#repayment rate per customer
status_map = {
    'closed': 1,
    'active': 0.8,
    'overdue': 0.2,
    'defaulted': 0,
    'rejected': 0
}
df['repayment'] = df['loan_status'].map(status_map).fillna(0.5)
repayment_per_customer = df.groupby('customer_id')[['repayment', 'loan_amount']].agg(
    avg_repayment=('repayment', 'mean'),
    total_loans=('repayment', 'count'),
    total_amount=('loan_amount', 'sum')
)
print("repayment rate per customer\n")
print(repayment_per_customer)

#=============================================================================================

#Correlation Between Loan Amount, Customer Segment, and Defaults
df['is_default'] = (df['loan_status'].str.lower() == 'defaulted').astype(int)
segment_map = {
    'salaried': 2,   # medium income
    'business': 3,   # higher income / higher risk
    'retired': 1     # lower income
}
df['income_level'] = df['segment'].map(segment_map)

# Compute correlation matrix
corr = df[['loan_amount', 'income_level', 'is_default']].corr()
print("Correlation Matrix:\n")
print(corr)

#=============================================================================================

#customer risk segmentation
risk = df.groupby(['customer_id','customer_name'])['is_default'].mean().reset_index()
risk.rename(columns={'is_default':'default_rate'}, inplace=True)

risk['risk_profile'] = risk['default_rate'].apply(
    lambda x: 'High Risk' if x > 0.5 else ('Medium Risk' if x > 0 else 'Low Risk')
)
print("Customer risk segmentation\n")
print(risk)

#=============================================================================================

#predict default probability

# Features
X = df[['loan_amount','loan_duration_months','age','segment']].copy()
num = ['loan_amount','loan_duration_months','age']

# Clean numeric features
X[num] = X[num].apply(pd.to_numeric, errors='coerce')
X[num] = X[num].fillna(X[num].median())

# Encode + scale
X['segment'] = LabelEncoder().fit_transform(X['segment'].astype(str))
X[num] = StandardScaler().fit_transform(X[num])

# Train model
y = df['is_default']
model = LogisticRegression(max_iter=2000)
model.fit(X, y)

# Predict default probability
df['default_probability'] = model.predict_proba(X)[:,1]

# ----------- Visualization -------------
plt.figure(figsize=(8,5))
plt.hist(df['default_probability'], bins=20, edgecolor='black')
plt.xlabel("Default Probability")
plt.ylabel("Count")
plt.title("Distribution of Predicted Default Probabilities")
plt.show()

#=============================================================================================

df['loan_start_date'] = pd.to_datetime(df['loan_start_date'], errors='coerce')
df['year'] = df['loan_start_date'].dt.year
# approval flag (case-insensitive)
df['approved'] = df['approved_status'].astype(str).str.lower().eq('approved').astype(int)

# approval rate by year
plt.figure(figsize=(8,4))
plt.plot(df['year'], df['approved'], marker='o')
plt.ylim(0,1.05)
plt.xlabel('Year')
plt.ylabel('Approval rate')
plt.title('Loan Approval Rate by Year')
plt.grid(True)
plt.tight_layout()
plt.show()

# approval rate by loan type
plt.figure(figsize=(8,5))
plt.bar(df['loan_type'], df['approved'])
plt.ylim(0,1.05)
plt.xlabel('Loan Type')
plt.ylabel('Approval rate')
plt.title('Loan Approval Rate by Loan Type')
plt.grid(axis='y')
plt.show()

#=============================================================================================

# branches by repayment performance
df['repaid'] = df['loan_status'].isin(['active', 'closed']).astype(int)
branch_perf = df.groupby('branch_name')['repaid'].mean().reset_index()
top = branch_perf.sort_values('repaid', ascending=False)
plt.figure(figsize=(10,5))
plt.bar(top['branch_name'], top['repaid'])
plt.xlabel("Branch")
plt.ylabel("Repayment Rate")
plt.title("Branches by Repayment Performance")
plt.show()

#save cleaned file
df.to_csv("cleaned_loan_data.csv")