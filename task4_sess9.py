4.
<p>Treat txn_time as UTC server time: apply `dt.tz_localize('UTC')` then `dt.tz_convert('Asia/Kolkata')` to make `txn_time_ist`. Print the first row before and after (the shift must be 5 hours 30 minutes), compare the busiest hour before and after conversion, and save 'upi_clean.csv'. Run Restart & Run All and push to 's09_upi_dates' in your GitHub repo 'ds_analysis_portfolio'.</p>

# 1. Convert UTC to IST
df['txn_time_ist'] = df.index.tz_localize('UTC').tz_convert('Asia/Kolkata')

# 2. Print first row before and after
print("Before (UTC):", df.index[0])
print("After (IST):", df['txn_time_ist'].iloc[0])

# 3. Check time difference
print("Time Difference:",
      df['txn_time_ist'].iloc[0] - df.index[0].tz_localize('UTC'))

# 4. Find busiest hour before conversion
print("\nBusiest Hour Before (UTC):")
print(df.index.hour.value_counts().head(1))

# 5. Find busiest hour after conversion
print("\nBusiest Hour After (IST):")
print(df['txn_time_ist'].dt.hour.value_counts().head(1))

# 6. Save final CSV
df.to_csv('upi_clean.csv')

print("\nFile saved successfully!")
