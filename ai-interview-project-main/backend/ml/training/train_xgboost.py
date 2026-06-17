import json
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import (
    train_test_split
)

from sklearn.preprocessing import (
    LabelEncoder
)

from sklearn.metrics import (

    accuracy_score,

    top_k_accuracy_score
)

from xgboost import (
    XGBClassifier
)

# =====================================
# LOAD DATASET
# =====================================

print("LOADING DATASET...")

data = pd.read_csv(
    "ml/dataset/processed/interview_dataset.csv"
)

# =====================================
# CLEAN DATA
# =====================================

for col in [

    "role",

    "level",

    "topic",

    "pattern"
]:

    data[col] = (

        data[col]

        .astype(str)

        .str.lower()

        .str.strip()
    )

# =====================================
# CREATE TARGET
# =====================================

data["target"] = (

    data["topic"]

    + " | "

    + data["pattern"]
)

# =====================================
# LABEL ENCODERS
# =====================================

le_role = LabelEncoder()

le_level = LabelEncoder()

le_target = LabelEncoder()

data["role_enc"] = (

    le_role.fit_transform(
        data["role"]
    )
)

data["level_enc"] = (

    le_level.fit_transform(
        data["level"]
    )
)

data["target_enc"] = (

    le_target.fit_transform(
        data["target"]
    )
)

# =====================================
# FEATURES
# =====================================

X = data[[

    "role_enc",

    "level_enc"
]]

y = data["target_enc"]

# =====================================
# TRAIN TEST SPLIT
# =====================================

X_train, X_test, y_train, y_test = (

    train_test_split(

        X,

        y,

        test_size=0.2,

        random_state=42,

        stratify=y
    )
)

# =====================================
# MODEL
# =====================================

print("\nTRAINING XGBOOST...\n")

model = XGBClassifier(

    n_estimators=300,

    max_depth=6,

    learning_rate=0.1,

    objective="multi:softprob",

    eval_metric="mlogloss",

    random_state=42
)

# =====================================
# TRAIN
# =====================================

model.fit(

    X_train,

    y_train
)

# =====================================
# PREDICTIONS
# =====================================

predictions = model.predict(
    X_test
)

probabilities = model.predict_proba(
    X_test
)

# =====================================
# METRICS
# =====================================

top1 = accuracy_score(

    y_test,

    predictions
)

top3 = top_k_accuracy_score(

    y_test,

    probabilities,

    labels=np.arange(
        len(le_target.classes_)
    ),

    k=3
)

print("\n================================")

print(
    f"TOP-1 ACCURACY: "
    f"{top1 * 100:.2f}%"
)

print(
    f"TOP-3 ACCURACY: "
    f"{top3 * 100:.2f}%"
)

print("================================")

# =====================================
# SAVE MODEL
# =====================================

joblib.dump(

    model,

    "ml/models/saved_models/target_model.pkl"
)

# =====================================
# SAVE ENCODERS
# =====================================

joblib.dump(

    le_role,

    "ml/models/saved_models/le_role.pkl"
)

joblib.dump(

    le_level,

    "ml/models/saved_models/le_level.pkl"
)

joblib.dump(

    le_target,

    "ml/models/saved_models/le_target.pkl"
)

# =====================================
# SAVE METRICS
# =====================================

metrics = {

    "model":
        "XGBoost",

    "dataset_size":
        int(len(data)),

    "num_classes":
        int(
            len(
                le_target.classes_
            )
        ),

    "top_1_accuracy":
        round(
            top1 * 100,
            2
        ),

    "top_3_accuracy":
        round(
            top3 * 100,
            2
        )
}

with open(

    "ml/models/saved_models/metrics.json",

    "w"
) as f:

    json.dump(

        metrics,

        f,

        indent=4
    )

print("\n================================")

print("XGBOOST MODEL SAVED!")

print("METRICS SAVED!")

print("================================")