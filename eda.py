import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# Load Dataset
# ===============================

df = pd.read_excel("datasets/Nutrition_Deficiency_Project_Dataset_5000.xlsx")

print(df.head())

print(df.info())

print(df.describe())

# ===============================
# Graph 1
# Deficiency Count
# ===============================

plt.figure(figsize=(8,5))

df["Deficiency"].value_counts().plot(kind="bar")

plt.title("Nutrition Deficiency Count")

plt.xlabel("Deficiency")

plt.ylabel("Number of Patients")

plt.show()

# ===============================
# Graph 2
# Gender Distribution
# ===============================

plt.figure(figsize=(5,5))

df["Gender"].value_counts().plot(kind="pie",autopct="%1.1f%%")

plt.title("Gender Distribution")

plt.ylabel("")

plt.show()

# ===============================
# Graph 3
# Age Distribution
# ===============================

plt.figure(figsize=(7,5))

plt.hist(df["Age"],bins=10)

plt.title("Age Distribution")

plt.xlabel("Age")

plt.ylabel("Count")

plt.show()

print("\nEDA Completed Successfully")