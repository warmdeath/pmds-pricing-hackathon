import pandas as pd
import matplotlib.pyplot as plt

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "AER/Journals.csv")

n_journals = len(df)
mean_price = df["price"].mean()
median_price = df["price"].median()

max_price = df["price"].max()
n_expensive = len(df[df["price"] > 1000])

df["cite_price"] = df["price"] / df["citations"]
median_cite_price = df["cite_price"].median()

society_price = df[df["society"] == "yes"]["price"].median()
other_price = df[df["society"] == "no"]["price"].median()

plt.hist(df["price"], bins=20)
plt.xlabel("Library price per year")
plt.ylabel("Number of journals")
plt.savefig("prices.png")
plt.close()

# Most journals cost a few hundred dollars; a few cost above a thousand.
# The median society journal costs less than a third of the median of the others.
# The groups differ in more than their publisher: age, field, size and readership.
# So the gap alone doesn't show that commercial publishers overcharge.
