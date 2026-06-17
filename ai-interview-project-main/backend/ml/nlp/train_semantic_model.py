import pandas as pd
import joblib
import numpy as np

# =====================================
# GLOBAL MODEL CACHE
# =====================================

model = None

# =====================================
# LAZY LOAD MODEL
# =====================================

def get_model():

    global model

    if model is None:

        print(
            "\nLOADING NLP MODEL...\n"
        )

        from sentence_transformers import (
            SentenceTransformer
        )

        model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print(
            "NLP MODEL LOADED!"
        )

    return model

print("LOADING DATASET...\n")

# =====================================
# LOAD DATASET
# =====================================

path = (
    "ml/dataset/processed/full_leetcode_dataset.csv"
)

df = pd.read_csv(path)

print(df.head())

# =====================================
# GROUP PROBLEMS
# =====================================

problem_topic_map = {}

for _, row in df.iterrows():

    problem = str(
        row["problem"]
    )

    topic = str(
        row["topic"]
    )

    if problem not in problem_topic_map:

        problem_topic_map[
            problem
        ] = []

    problem_topic_map[
        problem
    ].append(topic)

# =====================================
# REMOVE DUPLICATES
# =====================================

for problem in problem_topic_map:

    problem_topic_map[
        problem
    ] = list(

        set(
            problem_topic_map[
                problem
            ]
        )
    )

# =====================================
# PROBLEM TEXTS
# =====================================

problem_texts = list(
    problem_topic_map.keys()
)

# =====================================
# CREATE EMBEDDINGS
# =====================================

print(
    "\nCREATING EMBEDDINGS...\n"
)

embeddings = get_model().encode(

    problem_texts,

    convert_to_numpy=True
)

embeddings = np.array(
    embeddings
)

# =====================================
# SAVE
# =====================================

joblib.dump(

    embeddings,

    "ml/models/saved_models/problem_embeddings.pkl"
)

joblib.dump(

    problem_texts,

    "ml/models/saved_models/problem_texts.pkl"
)

joblib.dump(

    problem_topic_map,

    "ml/models/saved_models/problem_topic_map.pkl"
)

print("\n================================")

print(
    "SEMANTIC MODEL TRAINED!"
)

print("TOTAL PROBLEMS:")

print(len(problem_texts))

print("================================")