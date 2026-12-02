

def calculate_hit_rate(search_results, expected_pages):

    if not expected_pages:
        return None

    retrieved_pages = [
        result["page"]
        for result in search_results[:5]
    ]

    for page in expected_pages:
        if page in retrieved_pages:
            return 1

    return 0


def evaluate_search(search_engine, test_questions, mode):

    hits = 0
    evaluated = 0
    skipped = 0

    for item in test_questions:

        expected_pages = item["expected_pages"]

        if not expected_pages:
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

        hit = calculate_hit_rate(
            results,
            expected_pages
        )

        if hit is not None:
            hits += hit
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
