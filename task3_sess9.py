3.
<p>Set txn_time as a sorted index, then use `resample` to build `daily_total` ('D'), `weekly_total` ('W') and `monthly_total` (month-end) sums of amount_inr. Assert the three grand totals are equal and save them as 'upi_daily.csv', 'upi_weekly.csv' and 'upi_monthly.csv'. Hint: Month-end is 'ME' in recent pandas and 'M' in older versions.</p>


# 1. Set txn_time as index and sort
df = df.set_index('txn_time').sort_index()

# 2. Daily total
daily_total = df['amount_inr'].resample('D').sum()

# 3. Weekly total
weekly_total = df['amount_inr'].resample('W').sum()

# 4. Monthly total
monthly_total = df['amount_inr'].resample('ME').sum()

# 5. Check grand totals
print("Daily Grand Total:", daily_total.sum())

print("Weekly Grand Total:", weekly_total.sum())

print("Monthly Grand Total:", monthly_total.sum())

# 6. Assert all totals are equal
assert daily_total.sum() == weekly_total.sum()
assert weekly_total.sum() == monthly_total.sum()

print("\nAll Grand Totals Are Equal!")

# 7. Save CSV files
daily_total.to_csv('upi_daily.csv')

weekly_total.to_csv('upi_weekly.csv')

monthly_total.to_csv('upi_monthly.csv')

print("\nAll CSV Files Saved Successfully!")

# 8. Display results
print("\nDaily Total:")
print(daily_total.head())

print("\nWeekly Total:")
print(weekly_total.head())

print("\nMonthly Total:")
print(monthly_total)
