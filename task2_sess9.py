2.
<p>Extract `year`, `month`, `day`, `weekday` (day name), `quarter` and `hour` from txn_time with the `.dt` accessor. Create `is_weekend`, `is_month_end` and `time_slot` (Morning 5 to 11, Afternoon 12 to 16, Evening 17 to 21, Night otherwise) as new time-based features, and print the transaction count per `time_slot`. Constraint: Build `time_slot` with `.loc` masks, not `pd.cut`.</p>



# 1. Extract date and time features

df['year'] = df['txn_time'].dt.year

df['month'] = df['txn_time'].dt.month

df['day'] = df['txn_time'].dt.day

df['weekday'] = df['txn_time'].dt.day_name()

df['quarter'] = df['txn_time'].dt.quarter

df['hour'] = df['txn_time'].dt.hour


# 2. Check weekend
df['is_weekend'] = df['txn_time'].dt.dayofweek >= 5


# 3. Check month end
df['is_month_end'] = df['txn_time'].dt.is_month_end


# 4. Create time_slot column
df['time_slot'] = 'Night'

df.loc[(df['hour'] >= 5) & (df['hour'] <= 11), 'time_slot'] = 'Morning'

df.loc[(df['hour'] >= 12) & (df['hour'] <= 16), 'time_slot'] = 'Afternoon'

df.loc[(df['hour'] >= 17) & (df['hour'] <= 21), 'time_slot'] = 'Evening'


# 5. Print transaction count per time slot
print("Transaction Count Per Time Slot:")

print(df['time_slot'].value_counts())


# 6. Display final dataset
print("\nFinal Dataset:")
print(df.head())

# 7. Check columns
print("\nAll Columns:")
print(df.columns)
