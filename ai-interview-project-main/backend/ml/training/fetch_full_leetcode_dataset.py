import requests
import pandas as pd
import time


print("FETCHING FULL LEETCODE DATASET...\n")


# ==========================================
# GRAPHQL ENDPOINT
# ==========================================

url = "https://leetcode.com/graphql"


# ==========================================
# HEADERS
# ==========================================

headers = {

    "Content-Type": "application/json",

    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),

    "Referer": "https://leetcode.com/problemset/"
}


# ==========================================
# GRAPHQL QUERY
# ==========================================

query = """
query problemsetQuestionList(
  $categorySlug: String,
  $limit: Int,
  $skip: Int,
  $filters: QuestionListFilterInput
) {
  problemsetQuestionList: questionList(
    categorySlug: $categorySlug
    limit: $limit
    skip: $skip
    filters: $filters
  ) {
    total: totalNum
    questions: data {
      title
      titleSlug
      difficulty
      topicTags {
        name
      }
    }
  }
}
"""


# ==========================================
# PAGINATION VARIABLES
# ==========================================

skip = 0

limit = 100

all_questions = []


# ==========================================
# PAGINATION LOOP
# ==========================================

while True:

    print(f"\nFETCHING QUESTIONS {skip} -> {skip + limit}")

    variables = {

        "categorySlug": "",

        "skip": skip,

        "limit": limit,

        "filters": {}
    }

    response = requests.post(

        url,

        json={

            "query": query,

            "variables": variables
        },

        headers=headers
    )

    data = response.json()

    # --------------------------------------
    # ERROR CHECK
    # --------------------------------------

    if "errors" in data:

        print("\nGRAPHQL ERROR:\n")

        print(data["errors"])

        break

    # --------------------------------------
    # EXTRACT QUESTIONS
    # --------------------------------------

    questions = data[
        "data"
    ]["problemsetQuestionList"]["questions"]

    # no more questions
    if not questions:

        break

    print(f"Fetched {len(questions)} questions")

    all_questions.extend(questions)

    # next page
    skip += limit

    # avoid rate limits
    time.sleep(1)


# ==========================================
# TOTAL QUESTIONS
# ==========================================

print("\n===================================")

print("TOTAL QUESTIONS COLLECTED:")

print(len(all_questions))

print("===================================")


# ==========================================
# BUILD ROWS
# ==========================================

rows = []

for q in all_questions:

    title = q["title"]

    difficulty = q["difficulty"]

    tags = q["topicTags"]

    for tag in tags:

        rows.append({

            "problem": title,

            "difficulty": difficulty,

            "topic": tag["name"]
        })


# ==========================================
# DATAFRAME
# ==========================================

df = pd.DataFrame(rows)

df = df.drop_duplicates()


# ==========================================
# SAMPLE
# ==========================================

print("\nDATAFRAME SAMPLE:\n")

print(df.head(20))


# ==========================================
# SAVE
# ==========================================

save_path = (
    "dataset/processed/full_leetcode_dataset.csv"
)

df.to_csv(

    save_path,

    index=False
)


# ==========================================
# DONE
# ==========================================

print("\n===================================")

print("FULL LEETCODE DATASET SAVED!")

print("TOTAL ROWS:")

print(len(df))

print("===================================")