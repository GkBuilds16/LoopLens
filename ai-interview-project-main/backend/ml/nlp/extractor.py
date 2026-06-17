import re
import spacy
from app.core.logger import logger
nlp = spacy.load("en_core_web_sm")


def extract_data(text):

    text = text.lower()

    doc = nlp(text)

    sentences = [sent.text for sent in doc.sents]

    # =====================================
    # GOOGLE ONLY
    # =====================================

    company_name = "google"

    # =====================================
    # ROLES
    # =====================================

    roles = [

        "swe",

        "software engineer",

        "sde",

        "intern"
    ]

    # =====================================
    # TOPICS
    # =====================================

    topics = {

        "graph": [

            "graph",

            "shortest path",

            "connected components",

            "traversal",

            "matrix traversal",

            "route",

            "grid traversal"
        ],

        "dynamic programming": [

            "dynamic programming",

            "dp",

            "memoization",

            "optimization"
        ],

        "tree": [

            "tree",

            "binary tree",

            "bst",

            "segment tree"
        ],

        "array": [

            "array",

            "subarray"
        ],

        "string": [

            "string",

            "substring",

            "palindrome"
        ],

        "hashing": [

            "hashing",

            "hash map",

            "hash table",

            "frequency map"
        ],

        "greedy": [

            "greedy"
        ],

        "heap": [

            "heap",

            "priority queue"
        ]
    }

    # =====================================
    # PATTERNS
    # =====================================

    patterns = {

        "bfs": [

            "bfs",

            "breadth first search",

            "level order"
        ],

        "dfs": [

            "dfs",

            "depth first search",

            "backtracking"
        ],

        "dijkstra": [

            "dijkstra",

            "shortest path"
        ],

        "sliding window": [

            "sliding window",

            "substring optimization"
        ],

        "two pointer": [

            "two pointer",

            "two sum"
        ],

        "binary search": [

            "binary search"
        ],

        "greedy": [

            "greedy"
        ]
    }

    rows = []

    # =====================================
    # PROCESS SENTENCES
    # =====================================

    for sent_text in sentences:

        sentence_topics = []

        sentence_patterns = []

        # ---------------------------------
        # ROLE EXTRACTION
        # ---------------------------------

        role_found = "unknown"

        for role in roles:

            if role in sent_text:

                role_found = role

                break

        # ---------------------------------
        # LEVEL EXTRACTION
        # ---------------------------------

        level_match = re.search(

            r"\b(l3|l4|l5|sde-1|sde-2|intern)\b",

            sent_text
        )

        level = (

            level_match.group(1)

            if level_match

            else "unknown"
        )

        # ---------------------------------
        # TOPIC DETECTION
        # ---------------------------------

        for topic, keywords in topics.items():

            for keyword in keywords:

                if keyword in sent_text:

                    sentence_topics.append(topic)

                    break

        # ---------------------------------
        # PATTERN DETECTION
        # ---------------------------------

        for pattern, keywords in patterns.items():

            for keyword in keywords:

                if keyword in sent_text:

                    sentence_patterns.append(pattern)

                    break

        # ---------------------------------
        # REMOVE DUPLICATES
        # ---------------------------------

        sentence_topics = list(
            set(sentence_topics)
        )

        sentence_patterns = list(
            set(sentence_patterns)
        )

        # ---------------------------------
        # CREATE ROWS
        # ---------------------------------

        for topic in sentence_topics:

            # if pattern exists
            if sentence_patterns:

                for pattern in sentence_patterns:

                    rows.append({

                        "company": company_name,

                        "role": role_found,

                        "level": level,

                        "topic": topic,

                        "pattern": pattern
                    })

            # if no pattern
            else:

                rows.append({

                    "company": company_name,

                    "role": role_found,

                    "level": level,

                    "topic": topic,

                    "pattern": "unknown"
                })

    return rows


# =====================================
# TEST
# =====================================

if __name__ == "__main__":

    sample = """

    Google SWE L4 interview.

    Asked shortest path optimization
    and graph traversal questions.

    BFS and Dijkstra were used.

    """

    rows = extract_data(sample)

    logger.info(
    f"ROWS: {rows}"
)