def calculate_probability(
    data,
    role,
    level,
    topic,
    pattern
):
    role = role.lower().strip()
    level = level.lower().strip()
    topic = topic.lower().strip()
    pattern = pattern.lower().strip()

    base = data[
        (data["role"] == role) &
        (data["level"] == level)
    ]

    total = len(base)

    if total == 0:
        return 0, 0, 0, "Low"

    unique_topics = base["topic"].nunique()
    unique_patterns = base["pattern"].nunique()

    topic_subset = base[
        base["topic"] == topic
    ]

    topic_count = len(topic_subset)

    topic_prob = (
        topic_count + 1
    ) / (
        total + unique_topics
    )

    pattern_count = len(
        topic_subset[
            topic_subset["pattern"] == pattern
        ]
    )

    if topic_count == 0:
        pattern_prob = 1 / (
            unique_patterns + 1
        )

    else:
        pattern_prob = (
            pattern_count + 1
        ) / (
            topic_count + unique_patterns
        )

    joint_prob = (
        topic_prob * pattern_prob
    )

    if topic_count > 100:
        confidence = "High"

    elif topic_count > 40:
        confidence = "Medium"

    elif topic_count > 10:
        confidence = "Low"

    else:
        confidence = "Very Low"

    return (
        topic_prob,
        pattern_prob,
        joint_prob,
        confidence
    )