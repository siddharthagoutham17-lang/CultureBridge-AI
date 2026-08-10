import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ---------------------------------------------------------
# Load evaluation dataset
# ---------------------------------------------------------

df = pd.read_csv("risk_dataset.csv")


# ---------------------------------------------------------
# Check required columns
# ---------------------------------------------------------

required_columns = [
    "id",
    "text",
    "country",
    "relationship",
    "communication_type",
    "formality",
    "expected_risk",
    "predicted_risk"
]

missing = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing:
    print("Missing columns:")
    print(missing)
    print()
    print("Add a 'predicted_risk' column containing")
    print("LOW, MEDIUM, or HIGH predictions.")
    exit()


# ---------------------------------------------------------
# Check for missing predictions
# ---------------------------------------------------------

if df["predicted_risk"].isna().any() or (
    df["predicted_risk"].astype(str).str.strip() == ""
).any():

    print("Some predicted_risk values are missing.")
    print("This is expected at this stage.")
    print("We need to obtain the actual model predictions first.")
    exit()


# ---------------------------------------------------------
# Clean labels
# ---------------------------------------------------------

y_true = (
    df["expected_risk"]
    .astype(str)
    .str.upper()
    .str.strip()
)

y_pred = (
    df["predicted_risk"]
    .astype(str)
    .str.upper()
    .str.strip()
)


# ---------------------------------------------------------
# Validate labels
# ---------------------------------------------------------

valid_labels = {"LOW", "MEDIUM", "HIGH"}

invalid_true = set(y_true) - valid_labels
invalid_pred = set(y_pred) - valid_labels

if invalid_true:
    print("Invalid expected labels:", invalid_true)
    exit()

if invalid_pred:
    print("Invalid predicted labels:", invalid_pred)
    exit()


# ---------------------------------------------------------
# Calculate metrics
# ---------------------------------------------------------

accuracy = accuracy_score(y_true, y_pred)

precision = precision_score(
    y_true,
    y_pred,
    labels=["LOW", "MEDIUM", "HIGH"],
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_true,
    y_pred,
    labels=["LOW", "MEDIUM", "HIGH"],
    average="macro",
    zero_division=0
)

f1 = f1_score(
    y_true,
    y_pred,
    labels=["LOW", "MEDIUM", "HIGH"],
    average="macro",
    zero_division=0
)


# ---------------------------------------------------------
# Display results
# ---------------------------------------------------------

print("\n======================================")
print("   CULTUREBRIDGE AI MODEL EVALUATION")
print("======================================\n")

print(f"Test Cases : {len(df)}")
print(f"Accuracy   : {accuracy * 100:.2f}%")
print(f"Precision  : {precision * 100:.2f}%")
print(f"Recall     : {recall * 100:.2f}%")
print(f"F1-Score   : {f1 * 100:.2f}%")

print("\n======================================")
print("CLASSIFICATION REPORT")
print("======================================\n")

print(
    classification_report(
        y_true,
        y_pred,
        labels=["LOW", "MEDIUM", "HIGH"],
        zero_division=0
    )
)


# ---------------------------------------------------------
# Confusion matrix
# ---------------------------------------------------------

matrix = confusion_matrix(
    y_true,
    y_pred,
    labels=["LOW", "MEDIUM", "HIGH"]
)

print("======================================")
print("CONFUSION MATRIX")
print("======================================\n")

print("             Predicted")
print("             LOW  MED  HIGH")
print(
    f"Actual LOW   {matrix[0][0]:3d}  "
    f"{matrix[0][1]:3d}  "
    f"{matrix[0][2]:3d}"
)

print(
    f"Actual MED   {matrix[1][0]:3d}  "
    f"{matrix[1][1]:3d}  "
    f"{matrix[1][2]:3d}"
)

print(
    f"Actual HIGH  {matrix[2][0]:3d}  "
    f"{matrix[2][1]:3d}  "
    f"{matrix[2][2]:3d}"
)

print()