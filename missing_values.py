import pandas as pd

df=pd.read_csv("missing_values.csv")

print("===== Original Data =====")
print(df)

print("===== Check Missing Values =====")
print(df.isnull())

print("===== Count Missing Values =====")
print(df.isnull().sum())

age_mean = df["Age"].mean()

df["Age"] = df["Age"].fillna(age_mean)

salary_mean = df["Salary"].mean()
df["Salary"]=df["Salary"].fillna(salary_mean)

df["Department"] = df["Department"].fillna("Unknown")
print("===== Cleaned Data =====")
print(df)
 
print("===== Data Statistics =====")
print(df.describe())

df.to_csv("output.csv", index=False)