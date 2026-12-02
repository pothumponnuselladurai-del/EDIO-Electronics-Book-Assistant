
def calculate_hit_rate(search_results, expected_sources):

    if not expected_sources:
        return 0

    retrieved_sources = [
        (result["document"], result["page"])
        for result in search_results[:5]
    ]

    for source in expected_sources:

        expected = (
            source["document"],
            source["page"]
        )

        if expected in retrieved_sources:
            return 1

    return 0


def evaluate_search(search_engine, test_questions, mode):

    hits = 0
    evaluated = 0
    skipped = 0

    for item in test_questions:

        expected_sources = item["expected_sources"]

        if not expected_sources:
            skipped += 1
            continue

        if mode == "vector":

            results = search_engine.search_vector(
                item["question"],
                top_k=5
            )

        elif mode == "hybrid":

            results = search_engine.search_hybrid(
                item["question"],
                top_k=5
            )

        else:
            raise ValueError("Unknown search mode.")

        hits += calculate_hit_rate(
            results,
            expected_sources
        )

        evaluated += 1

    if evaluated == 0:

        return {
            "hit_rate": None,
            "hits": 0,
            "total": 0,
            "skipped": skipped
        }

    return {
        "hit_rate": round(
            (hits / evaluated) * 100, 2
        ),
        "hits": hits,
        "total": evaluated,
        "skipped": skipped
    }
