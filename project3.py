# ==========================================
# Project 3: Correlation Heatmap Analysis
# Internship Data Visualization Project
# ==========================================

# Install libraries if missing
import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import pandas as pd
except ImportError:
    install("pandas")
    import pandas as pd

try:
    import numpy as np
except ImportError:
    install("numpy")
    import numpy as np

try:
    import seaborn as sns
except ImportError:
    install("seaborn")
    import seaborn as sns

try:
    import matplotlib.pyplot as plt
except ImportError:
    install("matplotlib")
    import matplotlib.pyplot as plt


# ------------------------------------------
# Load Dataset
# ------------------------------------------

data = {
    'Sales':[200,500,300,450,700,650,400],
    'Profit':[50,120,80,100,200,180,90],
    'Discount':[0.10,0.05,0.20,0.07,0.03,0.04,0.15],
    'Quantity':[2,5,3,4,6,5,3],
    'Shipping_Cost':[15,20,18,19,25,22,17]
}

df = pd.DataFrame(data)

print("\nDataset Preview:")
print(df.head())


# ------------------------------------------
# Correlation Calculation
# ------------------------------------------

corr_matrix = df.corr()

print("\nCorrelation Matrix:")
print(corr_matrix)


# ------------------------------------------
# Correlation Heatmap
# ------------------------------------------

mask = np.triu(np.ones_like(corr_matrix, dtype=bool))

plt.figure(figsize=(8,6))

sns.heatmap(
    corr_matrix,
    mask=mask,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()


# ------------------------------------------
# Pairplot Visualization
# ------------------------------------------

sns.pairplot(df)

plt.savefig("pairplot.png")
plt.show()


# ------------------------------------------
# Analysis Output
# ------------------------------------------

print("\nAnalysis:")
print("Strong positive correlation between Sales and Profit.")
print("Discount tends to negatively impact Profit.")
print("Quantity shows moderate relationship with Sales.")