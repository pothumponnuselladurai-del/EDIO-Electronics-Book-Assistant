
def calculate_hit_rate(search_results, expected_pages):
    """
    Calculate whether the expected page appears
    in the top 5 search results.
    """

    if not expected_pages:
        return 0

    retrieved_pages = [
        result["page"]
        for result in search_results[:5]
    ]

    for page in expected_pages:
        if page in retrieved_pages:
            return 1

    return 0


def evaluate_search(search_engine, test_questions):
    """
    Evaluate search performance using test questions.
    """

    hits = 0
    total = len(test_questions)

    if total == 0:
        return 0

    for item in test_questions:

        results = search_engine.search(
            item["question"],
            top_k=5
        )

        hit = calculate_hit_rate(
            results,
            item["expected_pages"]
        )

        hits += hit

    hit_rate = (hits / total) * 100

    return round(hit_rate, 2)
