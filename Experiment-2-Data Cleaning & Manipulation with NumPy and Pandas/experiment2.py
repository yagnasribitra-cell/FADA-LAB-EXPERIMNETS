# EXPERIMENT NO: 2
# Data Cleaning and Manipulation with NumPy and Pandas

import pandas as pd
import numpy as np
import time

# 1. Load the dataset
df = pd.read_csv("titanic.csv")

print("\n========== ORIGINAL DATASET ==========")
print(df.head())

# 2. Inspect dataset structure
print("\n========== DATASET INFORMATION ==========")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Shape:", df.shape)

# 3. Handle missing values
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["deck"] = df["deck"].fillna("Unknown")
df["embark_town"] = df["embark_town"].fillna(
    df["embark_town"].mode()[0]
)

print("\n========== AFTER HANDLING MISSING VALUES ==========")
print(df.isnull().sum())

# 4. Remove duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# 5. Correct data types
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["survived"] = df["survived"].astype(int)
df["pclass"] = df["pclass"].astype(int)

print("\n========== DATA TYPES ==========")
print(df.dtypes)

# 6. Filter and sort data
print("\n========== PASSENGERS ABOVE AGE 30 ==========")
print(df[df["age"] > 30][["sex", "age", "fare"]].head())

print("\n========== SORTED BY FARE ==========")
print(df.sort_values(by="fare", ascending=False)[
    ["sex", "age", "fare"]
].head())

# 7. Group and aggregate data
print("\n========== SURVIVAL BY PASSENGER CLASS ==========")

grouped_data = df.groupby("pclass").agg(
    Total_Passengers=("survived", "count"),
    Survived=("survived", "sum"),
    Average_Age=("age", "mean"),
    Average_Fare=("fare", "mean")
)

print(grouped_data)

# 8. NumPy vectorised calculation vs Python loop

print("\n========== NUMPY VS PYTHON LOOP ==========")

numbers = np.arange(1, 100001)

# NumPy vectorised calculation
start = time.time()
numpy_result = numbers * 2
numpy_time = time.time() - start

# Python loop calculation
start = time.time()
loop_result = [x * 2 for x in numbers]
loop_time = time.time() - start

print("NumPy Time:", numpy_time)
print("Python Loop Time:", loop_time)

print("\nFirst 10 NumPy Results:")
print(numpy_result[:10])

print("\nFirst 10 Python Loop Results:")
print(loop_result[:10])

print("\nResults are equal:",
      np.array_equal(numpy_result, loop_result))

print("\n========== EXPERIMENT COMPLETED SUCCESSFULLY ==========")