from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# ==========================
# Load Files
# ==========================

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
label_encoders = joblib.load("label_encoders.pkl")

# ==========================
# Food Recommendations
# ==========================

food_recommendations = {
    "Iron": ["Spinach", "Beans", "Dates", "Pomegranate"],
    "Vitamin D": ["Milk", "Egg", "Mushroom", "Morning Sunlight"],
    "Calcium": ["Milk", "Paneer", "Curd", "Almond"],
    "Vitamin B12": ["Milk", "Cheese", "Curd", "Egg"],
    "Protein": ["Soyabean", "Paneer", "Dal", "Peanuts"]
}

def safe_encode_categorical_columns(df, encoders):
    encoded_df = df.copy()

    for column in encoded_df.columns:
        if column in encoders:
            encoder = encoders[column]
            classes = list(encoder.classes_)

            normalized_values = []

            for value in encoded_df[column]:
                if value is None or pd.isna(value):
                    value = ""

                text_value = str(value).strip()

                if text_value in {"", "None", "none", "N/A", "nan", "NaN", "null", "NULL"}:
                    for fallback in ["No", "None", "Unknown", "Other"]:
                        if fallback in classes:
                            normalized_values.append(fallback)
                            break
                    else:
                        normalized_values.append(classes[0] if classes else value)
                    continue

                for cls in classes:
                    if cls == value:
                        normalized_values.append(cls)
                        break
                else:
                    for cls in classes:
                        if str(cls).lower() == text_value.lower():
                            normalized_values.append(cls)
                            break
                    else:
                        normalized_values.append(classes[0] if classes else value)

            encoded_df[column] = encoder.transform(normalized_values)

    return encoded_df

# ==========================
# Home Page
# ==========================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

# ==========================
# Prediction
# ==========================

@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "Age": int(request.form["Age"]),
        "Gender": request.form["Gender"],
        "Height_cm": float(request.form["Height_cm"]),
        "Weight_kg": float(request.form["Weight_kg"]),
        "BMI": float(request.form["BMI"]),
        "Daily_Water_Intake_L": float(request.form["Daily_Water_Intake_L"]),
        "Diet_Type": request.form["Diet_Type"],
        "Fruits_Intake": request.form["Fruits_Intake"],
        "Vegetable_Intake": request.form["Vegetable_Intake"],
        "Dairy_Intake": request.form["Dairy_Intake"],
        "Physical_Activity": request.form["Physical_Activity"],
        "Sleep_Hours": float(request.form["Sleep_Hours"]),
        "Sunlight_Exposure": request.form["Sunlight_Exposure"],
        "Existing_Diseases": request.form["Existing_Diseases"],
        "Fatigue": request.form["Fatigue"],
        "Hair_Loss": request.form["Hair_Loss"],
        "Weakness": request.form["Weakness"],
        "Pale_Skin": request.form["Pale_Skin"],
        "Bone_Pain": request.form["Bone_Pain"],
        "Muscle_Cramps": request.form["Muscle_Cramps"],
        "Appetite": request.form["Appetite"],
        "Smoking": request.form["Smoking"],
        "Alcohol_Consumption": request.form["Alcohol_Consumption"]
    }

    df = pd.DataFrame([data])

    # Encode categorical columns safely
    df = safe_encode_categorical_columns(df, label_encoders)

    # Scale
    df = scaler.transform(df)

    # Prediction
    prediction = model.predict(df)

    # Convert numeric prediction to label
    result = label_encoders["Deficiency"].inverse_transform(prediction)[0]

    # Food Recommendation
    foods = food_recommendations.get(result, [])

    return render_template(
        "result.html",
        result=result,
        foods=foods
    )

if __name__ == "__main__":
    app.run(debug=True)