**1.**
\<p>Generate 3,000 fictional UPI-style transactions in a notebook named 'upi_dates.ipynb' with seed 42: txn_id, txn_time as text 'DD/MM/YYYY HH:MM' between 01/01/2025 and 30/06/2025, amount_inr 10 to 5000, and category (Grocery, Fuel, Recharge, Food, Bills). Save 'upi_raw\.csv', reload it and convert txn_time with \`pd.to_datetime(format='%d/%m/%Y %H:%M')\`, printing \`dtypes\`. Hint: Build times as a start date plus \`pd.to_timedelta(minutes, unit='m')\`, then \`.dt.strftime\`.\</p>
# 1. Import libraries
import pandas as pd
import numpy as np

# 2. Set random seed
np.random.seed(42)

# 3. Generate 3000 transactions
n = 3000

# Transaction ID
txn_id = range(1001, 1001 + n)

# 4. Generate random transaction dates
start_date = pd.Timestamp('2025-01-01')
end_date = pd.Timestamp('2025-06-30')

total_minutes = int((end_date - start_date).total_seconds() / 60)

random_minutes = np.random.randint(0, total_minutes + 1, n)

txn_time = start_date + pd.to_timedelta(random_minutes, unit='m')

# Convert dates into text format
txn_time = txn_time.strftime('%d/%m/%Y %H:%M')

# 5. Generate random amounts
amount_inr = np.random.randint(10, 5001, n)

# 6. Generate random categories
category = np.random.choice(
    ['Grocery', 'Fuel', 'Recharge', 'Food', 'Bills'],
    n
)

# 7. Create DataFrame
df = pd.DataFrame({
    'txn_id': txn_id,
    'txn_time': txn_time,
    'amount_inr': amount_inr,
    'category': category
})

# 8. Display data
print(df.head())

print("\nDataset Shape:", df.shape)

# 9. Save CSV file
df.to_csv('upi_raw.csv', index=False)

print("\nCSV saved successfully!")

# 10. Reload CSV file
df = pd.read_csv('upi_raw.csv')

# 11. Convert txn_time into datetime
df['txn_time'] = pd.to_datetime(
    df['txn_time'],
    format='%d/%m/%Y %H:%M'
)

# 12. Print data types
print("\nData Types:")
print(df.dtypes)

# 13. Display final data
print("\nFinal Dataset:")
print(df.head())

print("\nFinal Shape:", df.shape)
