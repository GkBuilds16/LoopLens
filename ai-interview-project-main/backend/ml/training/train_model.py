import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

print("TRAIN MODEL STARTED")

# =============================
# LOAD DATASET
# =============================

DATASET_PATH = "dataset/processed/google_dataset.csv"

df = pd.read_csv(DATASET_PATH)

print("\nORIGINAL DATASET:")
print(df.head())

# =============================
# CLEAN DATASET
# =============================

df = df[
    (df["topic"] != "unknown")
    &
    (df["pattern"] != "unknown")
]

df = df.drop_duplicates()

print("\nCLEANED DATASET:")
print(df.head())

# =============================
# FEATURES
# =============================

X = df[
    [
        "company",
        "role",
        "level"
    ]
]

y = df["topic"]

# =============================
# LABEL ENCODERS
# =============================

company_encoder = LabelEncoder()
role_encoder = LabelEncoder()
level_encoder = LabelEncoder()
topic_encoder = LabelEncoder()

X["company"] = company_encoder.fit_transform(
    X["company"]
)

X["role"] = role_encoder.fit_transform(
    X["role"]
)

X["level"] = level_encoder.fit_transform(
    X["level"]
)

y = topic_encoder.fit_transform(y)

# =============================
# TRAIN TEST SPLIT
# =============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# =============================
# MODEL
# =============================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)

# =============================
# EVALUATION
# =============================

predictions = model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(
    f"\nModel Accuracy: {accuracy * 100:.2f}%"
)

# =============================
# SAVE MODELS
# =============================

os.makedirs(
    "saved_models",
    exist_ok=True
)

joblib.dump(
    model,
    "saved_models/topic_predictor.pkl"
)

joblib.dump(
    company_encoder,
    "saved_models/company_encoder.pkl"
)

joblib.dump(
    role_encoder,
    "saved_models/role_encoder.pkl"
)

joblib.dump(
    level_encoder,
    "saved_models/level_encoder.pkl"
)

joblib.dump(
    topic_encoder,
    "saved_models/topic_encoder.pkl"
)

print("\nMODEL SAVED SUCCESSFULLY!")