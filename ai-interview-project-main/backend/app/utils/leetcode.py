def generate_leetcode_slug(
    problem: str
) -> str:

    return (

        problem

        .lower()

        .replace(" ", "-")

        .replace("(", "")

        .replace(")", "")

        .replace(",", "")

        .replace(".", "")
    )