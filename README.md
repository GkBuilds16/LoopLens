# LoopLens AI

AI-Powered Interview Intelligence Platform that predicts interview topics, analyzes discussion transcripts using NLP, and recommends relevant LeetCode problems using Machine Learning and Semantic Search.

---

## Overview

LoopLens AI helps software engineers prepare for interviews by:

- Predicting likely interview topic-pattern combinations
- Estimating topic probabilities for a given role and experience level
- Analyzing interview discussions using NLP
- Extracting interview topics from text
- Recommending relevant LeetCode problems
- Providing topic insights from historical interview experiences

The system combines Machine Learning, Semantic Search, FastAPI, PostgreSQL, and Next.js into a single full-stack platform.

---

## Features

### ML Interview Prediction

Predict likely interview topics and patterns using a trained machine learning model.

Example:

```text
Role: Software Engineer
Level: SDE-1

Predictions:

Arrays | Two Pointers
Graphs | BFS
Trees | DFS
```

---

### Probability Engine

Calculates:

- Topic Probability
- Pattern Probability
- Final Combined Probability
- Confidence Score

Example:

```text
Topic Probability: 42.35%
Pattern Probability: 27.41%
Final Probability: 34.88%
Confidence: High
```

---

### NLP Discussion Analyzer

Analyze interview discussions and extract:

- Important topics
- Related interview patterns
- Similar historical problems

Example Input:

```text
I solved a graph problem using BFS and shortest path concepts...
```

Output:

```text
Graphs
BFS
Shortest Path
```

---

### Semantic Search

Uses Sentence Transformers and Cosine Similarity to:

- Find similar interview experiences
- Match discussion text against known problems
- Generate intelligent recommendations

---

### LeetCode Recommendation Engine

Generates topic-based recommendations.

Example:

```text
Topic: Graphs

Recommendations:

Number of Islands
Course Schedule
Clone Graph
Word Ladder
```

---

### Topic Insights

Displays:

- Most common topics
- Topic probabilities
- Most frequent patterns

for a selected role and experience level.

---

## Architecture

```text
Frontend (Next.js + TypeScript)
            │
            ▼
      FastAPI Backend
            │
 ┌──────────┼──────────┐
 ▼          ▼          ▼

ML Engine   NLP Engine Database

 ▼          ▼

Prediction  Semantic Search
Engine      Engine

            ▼

     Recommendation Engine
```

---

## Tech Stack

### Frontend

- Next.js 15
- TypeScript
- Tailwind CSS
- Axios

### Backend

- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic

### Machine Learning

- Scikit-Learn
- XGBoost
- Joblib
- Pandas
- NumPy

### NLP

- Sentence Transformers
- Cosine Similarity
- Semantic Embeddings

---

## Project Structure

```text
backend
│
├── app
│   ├── core
│   ├── models
│   ├── routers
│   ├── schemas
│   ├── services
│   └── utils
│
├── ml
│   ├── dataset
│   ├── models
│   ├── nlp
│   └── recommenders
│
└── requirements.txt


frontend
│
├── app
├── components
├── services
├── types
└── public
```

---

## Machine Learning Pipeline

### Input Features

- Role
- Experience Level

### Model

```text
XGBoost Classifier
```

### Target

```text
Topic | Pattern
```

Example:

```text
Graphs | BFS
Trees | DFS
Arrays | Sliding Window
```

---

## NLP Pipeline

```text
Discussion Text
        │
        ▼

Sentence Embedding
        │
        ▼

Cosine Similarity
        │
        ▼

Topic Extraction
        │
        ▼

Problem Recommendation
```

---

## API Endpoints

### Prediction

```http
POST /predict
```

Request:

```json
{
  "role": "software engineer",
  "level": "sde-1"
}
```

---

### Probability

```http
POST /probability
```

Request:

```json
{
  "role": "software engineer",
  "level": "sde-1",
  "topic": "graphs",
  "pattern": "bfs"
}
```

---

### Topic Probabilities

```http
POST /topic-probabilities
```

---

### NLP Analysis

```http
POST /analyze
```

---

### Add Experience

```http
POST /experience
```

---

## Key Engineering Decisions

### Lazy Loading

Machine Learning models are loaded only when required.

Benefits:

- Faster startup
- Lower memory usage
- Better scalability

---

### Rate Limiting

Implemented using SlowAPI.

Example:

```text
20 requests/minute
```

Prevents abuse and protects ML endpoints.

---

### Semantic Search

Instead of keyword matching, the system uses:

```text
Sentence Transformers
+
Cosine Similarity
```

allowing semantic understanding of interview discussions.

---

## Future Improvements

- User Authentication
- Personalized Recommendations
- Interview Trend Analysis
- Real-time Analytics Dashboard
- LLM-based Topic Summaries
- Company-specific Prediction Models

---

## Screenshots

### Dashboard

(Add screenshot here)

### NLP Analyzer

(Add screenshot here)

### Topic Insights

(Add screenshot here)


## License

MIT License
