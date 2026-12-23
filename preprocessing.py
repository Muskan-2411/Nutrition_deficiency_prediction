import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
import joblib

# ===============================
# Step 1 : Load Dataset
# ===============================

df = pd.read_excel("datasets/Nutrition_Deficiency_Project_Dataset_5000.xlsx")

print("Dataset Loaded Successfully")
print(df.head())

# ===============================
# Step 2 : Check Missing Values
# ===============================

print("\nMissing Values")

print(df.isnull().sum())

# ===============================
# Step 3 : Fill Missing Values
# ===============================

for column in df.columns:

    if df[column].dtype == "object":

        df[column] = df[column].fillna(df[column].mode()[0])

    else:
        # Only compute mean for numeric columns
        try:
            df[column] = df[column].fillna(df[column].mean())
        except (TypeError, ValueError):
            # If mean fails, use mode or a default value
            if len(df[column].mode()) > 0:
                df[column] = df[column].fillna(df[column].mode()[0])
            else:
                df[column] = df[column].fillna(0)

print("\nMissing Values Removed")

# ===============================
# Step 4 : Remove Duplicate Records
# ===============================

before = len(df)

df.drop_duplicates(inplace=True)

after = len(df)

print(f"\nDuplicate Rows Removed : {before-after}")

# ===============================
# Step 5 : Encode Categorical Data
# ===============================

label_encoders = {}

for column in df.select_dtypes(include="object"):

    encoder = LabelEncoder()

    df[column] = encoder.fit_transform(df[column])

    label_encoders[column] = encoder

print("\nCategorical Data Converted into Numbers")

# Save Label Encoders

joblib.dump(label_encoders,"label_encoders.pkl")

# ===============================
# Step 6 : Split Features & Target
# ===============================

X = df.drop("Deficiency",axis=1)

y = df["Deficiency"]

# ===============================
# Step 7 : Feature Scaling
# ===============================

scaler = StandardScaler()

X = scaler.fit_transform(X)

joblib.dump(scaler,"scaler.pkl")

print("\nScaler Saved")

# ===============================
# Step 8 : Save Clean Dataset
# ===============================

clean_df = pd.DataFrame(X,columns=df.drop("Deficiency",axis=1).columns)

clean_df["Deficiency"] = y

clean_df.to_csv("clean_dataset.csv",index=False)

print("\nClean Dataset Saved")

print("\nData Preprocessing Completed Successfully")