import pandas as pd
import joblib

# ==============================
# Load Saved Files
# ==============================

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
label_encoders = joblib.load("label_encoders.pkl")

# ==============================
# User Input
# ==============================

data = {

    "Age": 22,
    "Gender": "Male",
    "Height_cm": 170,
    "Weight_kg": 65,
    "BMI": 22.5,
    "Daily_Water_Intake_L": 2.5,

    "Diet_Type": "Vegetarian",

    "Fruits_Intake": "High",
    "Vegetable_Intake": "High",
    "Dairy_Intake": "Medium",

    "Physical_Activity": "Moderate",

    "Sleep_Hours": 7,

    "Sunlight_Exposure": "Moderate",

    "Existing_Diseases": "Anemia",

    "Fatigue": "Yes",
    "Hair_Loss": "No",
    "Weakness": "Yes",
    "Pale_Skin": "No",
    "Bone_Pain": "No",
    "Muscle_Cramps": "No",
    "Appetite": "Normal",
    "Smoking": "No",
    "Alcohol_Consumption": "No"
}

# ==============================
# Convert Dictionary to DataFrame
# ==============================

df = pd.DataFrame([data])

# ==============================
# Debug: Check Label Encoder Classes
# ==============================

print("\n=== Label Encoder Classes ===")
for column in label_encoders:
    print(f"\nColumn: {column}")
    print("Classes:", label_encoders[column].classes_)

print("\n=== User Input ===")
print(df)

# ==============================
# Encode Categorical Columns
# ==============================

for column in df.columns:

    if column in label_encoders:
        df[column] = label_encoders[column].transform(df[column])

# ==============================
# Scale Data
# ==============================

df = scaler.transform(df)

# ==============================
# Prediction
# ==============================

prediction = model.predict(df)

# ==============================
# Decode Prediction
# ==============================

deficiency = label_encoders["Deficiency"].inverse_transform(prediction)

print("\nPredicted Nutrition Deficiency")

print(deficiency[0])