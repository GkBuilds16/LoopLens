from fastapi import logger
import pandas as pd

from scraper.fetch_interview_data import (
    scrape_interview_text
)

# =========================================
# IMPORT NLP SYSTEMS
# =========================================

from nlp.semantic_extractor import (
    extract_semantic_data
)

from nlp.extractor import (
    extract_data
)


print("\nSTARTING INTERNET AUGMENTATION...\n")


# =========================================
# URLS
# =========================================

urls = [

    "https://www.geeksforgeeks.org/google-interview-experience/",

    "https://www.geeksforgeeks.org/google-software-engineer-interview-experience/",

    "https://www.geeksforgeeks.org/google-on-campus-interview-experience/"
]


# =========================================
# STORE ALL ROWS
# =========================================

all_rows = []


# =========================================
# PROCESS URLS
# =========================================

for url in urls:

    print(f"\nSCRAPING: {url}")

    try:

        # ---------------------------------
        # SCRAPE INTERNET TEXT
        # ---------------------------------

        text = scrape_interview_text(url)

        print("\nTEXT LENGTH:")

        print(len(text))

        # ---------------------------------
        # SEMANTIC NLP
        # ---------------------------------

        semantic_rows = extract_semantic_data(
            text
        )

        # ---------------------------------
        # KEYWORD NLP
        # ---------------------------------

        keyword_rows = extract_data(
            text
        )

        # ---------------------------------
        # COMBINE
        # ---------------------------------

        extracted_rows = (
            semantic_rows +
            keyword_rows
        )

        print(
            f"Extracted {len(extracted_rows)} rows"
        )

        # ---------------------------------
        # APPEND
        # ---------------------------------

        all_rows.extend(extracted_rows)

    except Exception as e:

        logger.exception(
            "SCRAPING ERROR"
        )


# =========================================
# SAFETY CHECK
# =========================================

if len(all_rows) == 0:

    print("\nNO ROWS EXTRACTED!")

    exit()


# =========================================
# CREATE DATAFRAME
# =========================================

df = pd.DataFrame(all_rows)

print("\nEXTRACTED DATAFRAME:\n")

print(df.head(20))


# =========================================
# CLEAN DATA
# =========================================

df = df.drop_duplicates()

# keep only rows with valid topic

if "topic" in df.columns:

    df = df[
        df["topic"] != "unknown"
    ]

else:

    print("\nNO TOPIC COLUMN FOUND!")

    exit()


# =========================================
# KEEP ONLY GOOGLE
# =========================================

df = df[
    df["company"] == "google"
]


# =========================================
# FINAL CLEANING
# =========================================

df = df.reset_index(
    drop=True
)


# =========================================
# SAVE DATASET
# =========================================

save_path = (
    "dataset/processed/internet_augmented_dataset.csv"
)

df.to_csv(

    save_path,

    index=False
)


# =========================================
# FINAL OUTPUT
# =========================================

print("\n================================")

print("Internet augmented dataset saved!")

print("TOTAL ROWS:")

print(len(df))

print("================================")