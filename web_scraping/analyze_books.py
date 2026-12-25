
import pandas as pd

# Read scraped dataset
df = pd.read_csv("books_dataset.csv")

print("BOOK DATASET ANALYSIS")

# Total books
print("\nTotal Books:", len(df))

# Clean price column
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
    .astype(float)
)

# Average price
print("\nAverage Book Price:")
print(round(df["Price"].mean(), 2))

# Highest priced book
print("\nHighest Priced Book:")
print(df.loc[df["Price"].idxmax()])

# Lowest priced book
print("\nLowest Priced Book:")
print(df.loc[df["Price"].idxmin()])

# Average rating
print("\nAverage Rating:")
print(round(df["Rating"].mean(), 2))

# Rating distribution
print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

# Availability analysis
print("\nAvailability:")
print(df["Availability"].value_counts())

print("\nANALYSIS COMPLETED SUCCESSFULLY!")
