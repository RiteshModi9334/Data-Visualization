import pandas as pd
import matplotlib.pyplot as plt

# CSV load karo
df = pd.read_csv("books.csv")

# Price me se number nikalo
df["Price"] = df["Price"].astype(str).str.extract(r'(\d+\.\d+)')

# Number me convert karo
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# NaN rows hata do
df = df.dropna(subset=["Price"])

# Top 10 books
top10 = df.head(10)

# Graph
plt.figure(figsize=(12, 6))
plt.bar(top10["Book Name"], top10["Price"])

plt.title("Top 10 Book Prices")
plt.xlabel("Book Name")
plt.ylabel("Price")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("book_prices.png")
plt.show()
