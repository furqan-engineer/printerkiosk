# PAI FINAL LAB | Muhammad Furqan Ali | CT-24295

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# from sklearn.preprocessing import StandardScaler
# from sklearn.decomposition import PCA

sns.set_theme(style="whitegrid")

# 1. LOAD DATA

df = pd.read_csv("data.csv")
# df = pd.read_excel("data.xlsx")

# data = {"Name": ["Ali", "Sara"], "Age": [20, 21], "Score": [80, 90]}
# df = pd.DataFrame(data)

# 2. INSPECT DATA

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.dtypes)
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.nunique())

# print(df["Age"])
# print(df[["Name", "Age"]])

# 3. DATA CLEANING

print(df.isnull().sum())
# df = df.dropna()
# df = df.dropna(axis=1)
# df["Age"] = df["Age"].fillna(df["Age"].mean())
# df["Age"] = df["Age"].fillna(df["Age"].median())
# df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])
# df = df.drop_duplicates()
# df["Age"] = df["Age"].astype(int)
# df["Date"] = pd.to_datetime(df["Date"])
# df = df.rename(columns={"old_name": "new_name"})
# df = df.drop(columns=["ColumnName"])
# df["Gender"] = df["Gender"].replace("M", "Male")

# 4. DATA WRANGLING

# adults = df[df["Age"] >= 18]
# result = df[(df["Age"] >= 18) & (df["Score"] > 70)]
# sorted_df = df.sort_values(by="Score", ascending=False)
# df["Total"] = df["Math"] + df["Science"]
# average_by_gender = df.groupby("Gender")["Score"].mean()
# print(average_by_gender)
# print(df["Gender"].value_counts())
# numeric_df = df.select_dtypes(include="number")
# categorical_df = df.select_dtypes(include="object")

# 5. DESCRIPTIVE STATISTICS

# print(df["Score"].mean())
# print(df["Score"].median())
# print(df["Score"].mode())
# print(df["Score"].min())
# print(df["Score"].max())
# print(df["Score"].std())
# print(df["Score"].var())
# print(df["Score"].skew())
# print(df["Score"].kurt())

# 6. UNIVARIATE EDA

# sns.histplot(data=df, x="Score", bins=10, kde=True)
# plt.title("Distribution of Scores")
# plt.xlabel("Score")
# plt.ylabel("Frequency")
# plt.show()

# sns.boxplot(data=df, x="Score")
# plt.title("Boxplot of Scores")
# plt.show()

# sns.countplot(data=df, x="Gender")
# plt.title("Count of Each Gender")
# plt.show()

# 7. BIVARIATE EDA

# sns.scatterplot(data=df, x="Math", y="Writing")
# plt.title("Math vs Writing")
# plt.show()

# sns.barplot(data=df, x="Gender", y="Score")
# plt.title("Average Score by Gender")
# plt.show()

# sns.boxplot(data=df, x="Gender", y="Score")
# plt.title("Score Distribution by Gender")
# plt.show()

# sns.regplot(data=df, x="Math", y="Writing")
# plt.title("Relationship between Math and Writing")
# plt.show()

# 8. CORRELATION AND HEATMAP

numeric_df = df.select_dtypes(include="number")
correlation = numeric_df.corr()
print(correlation)

# sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
# plt.title("Correlation Heatmap")
# plt.show()

# 9. OUTLIERS: IQR

# Q1 = df["Score"].quantile(0.25)
# Q3 = df["Score"].quantile(0.75)
# IQR = Q3 - Q1
# lower_limit = Q1 - 1.5 * IQR
# upper_limit = Q3 + 1.5 * IQR
# outliers = df[(df["Score"] < lower_limit) | (df["Score"] > upper_limit)]
# print(outliers)

# 10. PCA: MANUAL NUMPY

# features = ["Study_Hours", "Attendance", "GPA", "Assignment_Score"]
# X = df[features].dropna().to_numpy(dtype=float)
# mean = np.mean(X, axis=0)
# X_centered = X - mean
# cov_matrix = np.cov(X_centered, rowvar=False)
# eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)
# order = np.argsort(eigenvalues)[::-1]
# eigenvalues = eigenvalues[order]
# eigenvectors = eigenvectors[:, order]
# components = eigenvectors[:, :2]
# X_pca = X_centered @ components
# explained_variance_ratio = eigenvalues / eigenvalues.sum()
# print("Reduced data shape:", X_pca.shape)
# print("Variance retained:", explained_variance_ratio[:2].sum() * 100, "%")
# plt.scatter(X_pca[:, 0], X_pca[:, 1])
# plt.xlabel("PC1")
# plt.ylabel("PC2")
# plt.show()

# 11. PCA: SCIKIT-LEARN

# scaler = StandardScaler()
# X_scaled = scaler.fit_transform(X)
# pca = PCA(n_components=2)
# X_reduced = pca.fit_transform(X_scaled)
# print(X_reduced.shape)
# print(pca.explained_variance_ratio_)
# print(pca.explained_variance_ratio_.sum() * 100)

# 12. QUICK TASK LOOKUP
# Load CSV                 -> pd.read_csv("data.csv")
# First five rows          -> df.head()
# Rows and columns         -> df.shape
# Data types               -> df.info()
# Summary statistics       -> df.describe()
# Missing values           -> df.isnull().sum()
# Remove missing rows      -> df.dropna()
# Fill missing values      -> df["col"].fillna(...)
# Duplicates                -> df.duplicated() / df.drop_duplicates()
# Category counts          -> df["col"].value_counts()
# Group averages           -> df.groupby("group")["value"].mean()
# Distribution             -> sns.histplot(...)
# Outliers                 -> IQR / sns.boxplot(...)
# Relationship             -> sns.scatterplot(...)
# Correlation              -> df.corr() / sns.heatmap(...)
# Reduce dimensions        -> PCA
