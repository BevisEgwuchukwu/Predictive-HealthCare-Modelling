import numpy as numpy
import pandas as pd
import os

# Load datasets
df_admission = pd.read_csv("/Users/macintosh/Desktop/Predictive-HCM/admissions.csv")
df_daily_metrics = pd.read_csv(
    "/Users/macintosh/Desktop/Predictive-HCM/daily_metrics.csv"
)
df_hospitals = pd.read_csv("/Users/macintosh/Desktop/Predictive-HCM/hospitals.csv")
df_wards = pd.read_csv("/Users/macintosh/Desktop/Predictive-HCM/wards.csv")

# Merge datasets
data = (
    df_wards.merge(df_hospitals, on="hospital_id", how="left")
    .merge(df_admission, on=("hospital_id", "ward_code"), how="left")
    .merge(
        df_daily_metrics,
        on=("date", "hospital_id", "ward_code", "base_beds"),
        how="left",
    )
)

# Explore data
data.describe()

data.info()

# check for missing values
data.isnull().sum()

# Fill missing values with group-based imputation
mode_value = data["triage_level"].mode()[0]
data["triage_level"] = data["triage_level"].fillna(mode_value)

# Check for missing values again
data.isnull().sum()

# check for data shape
data.shape

# Save cleaned data to CSV
data.to_csv("/Users/macintosh/Desktop/Predictive-HCM/cleaned_data.csv", index=False)
