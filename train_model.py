import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import accuracy_score

# ==========================================
# Step 1: Load Clean Dataset
# ==========================================

df = pd.read_csv("clean_dataset.csv")

print("Clean Dataset Loaded Successfully")

# ==========================================
# Step 2: Separate Features and Target
# ==========================================

X = df.drop("Deficiency", axis=1)
y = df["Deficiency"]

# ==========================================
# Step 3: Split Dataset
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("Dataset Split Completed")

# ==========================================
# Step 4: Create Models
# ==========================================

models = {

    "Logistic Regression": LogisticRegression(max_iter=1000),

    "Decision Tree": DecisionTreeClassifier(random_state=42),

    "Random Forest": RandomForestClassifier(random_state=42),

    "KNN": KNeighborsClassifier()

}

best_accuracy = 0
best_model = None
best_model_name = ""

# ==========================================
# Step 5: Train Models
# ==========================================

print("\nModel Accuracy")

for name, model in models.items():

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    accuracy = accuracy_score(y_test, prediction)

    print(f"{name}: {accuracy*100:.2f}%")

    if accuracy > best_accuracy:

        best_accuracy = accuracy
        best_model = model
        best_model_name = name

# ==========================================
# Step 6: Save Best Model
# ==========================================

joblib.dump(best_model, "model.pkl")

print("\nBest Model Saved Successfully")

print(f"Best Model : {best_model_name}")

print(f"Accuracy : {best_accuracy*100:.2f}%")