import pandas as pd

# Load dataset
df = pd.read_csv("datasets/fake_job_postings.csv")

# Check dataset dimensions
print("Original dataset:", df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Select important text columns
text_columns = [
    "title",
    "company_profile",
    "description",
    "requirements",
    "benefits"
]

# Fill missing text with empty strings
df[text_columns] = df[text_columns].fillna("")

# Combine all job information into one column
df["combined_text"] = df[text_columns].agg(" ".join, axis=1)

# Check the result
print("\nMissing values after cleaning:")
print(df[text_columns].isnull().sum())

print("\nExample of cleaned job posting:")
print(df["combined_text"].iloc[0])

# Save cleaned dataset
df.to_csv("datasets/cleaned_jobs.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Check genuine and fraudulent job postings

print("\nJob posting distribution:")
print(df["fraudulent"].value_counts())

print("\nPercentage distribution:")
print(df["fraudulent"].value_counts(normalize=True) * 100)

# Check genuine and fraudulent job postings

print("\nJob posting distribution:")
print(df["fraudulent"].value_counts())

print("\nPercentage distribution:")
print(df["fraudulent"].value_counts(normalize=True) * 100)

# Check genuine vs fraudulent jobs

print("\nJob posting distribution:")
print(df["fraudulent"].value_counts())

print("\nPercentage distribution:")
print(df["fraudulent"].value_counts(normalize=True) * 100)

