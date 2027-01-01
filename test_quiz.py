from quiz import TOPICS, build_inverted_index, classify_query


def run_tests() -> None:
    index = build_inverted_index(TOPICS)

    topic, scores = classify_query("Find the matrix determinant and inverse", index)
    assert topic == "Matrices" and scores["Matrices"] == 3

    topic, _ = classify_query("Fair coin probability", index)
    assert topic == "Probability"

    topic, _ = classify_query("Light refraction through a lens", index)
    assert topic == "Optics"

    topic, _ = classify_query("DNS resolves domain to IP", index)
    assert topic == "Networking"

    topic, scores = classify_query("matrix coin", index)
    assert topic == "Matrices" and scores == {"Matrices": 1, "Probability": 1}

    topic, scores = classify_query("random unknown text", index)
    assert topic is None and scores == {}

    print("All 6 tests passed.")


if __name__ == "__main__":
    run_tests()
