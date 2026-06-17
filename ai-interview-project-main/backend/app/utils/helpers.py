def calculate_confidence(
    base_len,
    total_len
):

    if total_len == 0:
        return "Low"

    confidence = base_len / total_len

    if confidence > 0.6:
        return "High"

    elif confidence > 0.3:
        return "Medium"

    else:
        return "Low"