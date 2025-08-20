import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/mrr_2024.csv")
INDUSTRY_TARGET = 15.0

average = df["MRR_Growth"].mean()
print("Average MRR Growth:", f"{average:.2f}")  # prints 7.34

plt.figure(figsize=(8, 5))
plt.plot(df["Quarter"], df["MRR_Growth"], marker="o", label="Company MRR Growth")
plt.axhline(y=INDUSTRY_TARGET, linestyle="--", label="Industry Target (15)")
plt.title("Quarterly MRR Growth vs Industry Target (2024)")
plt.xlabel("Quarter")
plt.ylabel("MRR Growth (%)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("mrr_growth.png", dpi=300)
