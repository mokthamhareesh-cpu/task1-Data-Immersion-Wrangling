# ===============================
# COMPLETE WORKING SCRIPT (NO FILE ERROR)
# ===============================

import pandas as pd
import os

# -------------------------------
# STEP 1: CREATE SAMPLE DATASET
# -------------------------------

data = {
    "Date": ["2024-01-01", "2024-01-02", "2024-01-03", None, "2024-01-05"],
    "Sales": [1200, 800, 1500, 2000, None],
    "Region": ["East", "West", "North", "East", None]
}

df = pd.DataFrame(data)

# Save dataset locally
file_path = "sales_data.csv"
df.to_csv(file_path, index=False)

print("✅ Sample dataset created!")

# -------------------------------
# STEP 2: LOAD DATA (NO ERROR)
# -------------------------------

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
    print("✅ File loaded successfully!\n")
else:
    print("❌ File not found!")
    exit()

# -------------------------------
# STEP 3: DATA IMMERSION
# -------------------------------

print("🔍 FIRST 5 ROWS:")
print(df.head())

print("\n📏 SHAPE:")
print(df.shape)

print("\n📌 INFO:")
print(df.info())

print("\n📊 SUMMARY:")
print(df.describe())

print("\n❗ MISSING VALUES:")
print(df.isnull().sum())

# -------------------------------
# STEP 4: DATA WRANGLING
# -------------------------------

print("\n🧹 CLEANING DATA...\n")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing numeric values with mean
for col in df.select_dtypes(include=['float64', 'int64']).columns:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing categorical values with mode
for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert date column
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Remove outliers using IQR
Q1 = df['sales'].quantile(0.25)
Q3 = df['sales'].quantile(0.75)
IQR = Q3 - Q1

df = df[(df['sales'] >= Q1 - 1.5 * IQR) & (df['sales'] <= Q3 + 1.5 * IQR)]

# Filter data
df = df[df['sales'] > 1000]

# Feature engineering
df['sales_with_tax'] = df['sales'] * 1.18

# Sort data
df = df.sort_values(by='date')

# -------------------------------
# STEP 5: FINAL OUTPUT
# -------------------------------

print("\n✅ CLEANED DATA:")
print(df)

print("\n📊 FINAL SHAPE:")
print(df.shape)

# Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\n🎉 DONE! No errors, fully working code.")