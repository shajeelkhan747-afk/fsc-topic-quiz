import re
from collections import Counter, defaultdict

TOPICS = {
    "Matrices": {
        "keywords": ["matrix", "determinant", "inverse", "transpose", "row", "column"],
        "questions": [
            "1) Singular matrix ka determinant kya hota hai? (0)",
            "2) 2x2 matrix [[a, b], [c, d]] ka determinant formula kya hai? (ad - bc)",
        ],
    },
    "Probability": {
        "keywords": ["probability", "coin", "dice", "chance", "event", "sample"],
        "questions": [
            "1) Fair coin par Head aane ki probability kya hai? (1/2)",
            "2) Fair die par 6 aane ki probability kya hai? (1/6)",
        ],
    },
    "Optics": {
        "keywords": ["light", "lens", "mirror", "refraction", "reflection", "focal"],
        "questions": [
            "1) Light ka medium badalne par murrna kya kehlata hai? (Refraction)",
            "2) Focal length f aur lens power P ka relation kya hai? (P = 1 / f)",
        ],
    },
    "Networking": {
        "keywords": ["ip", "router", "packet", "dns", "http", "network"],
        "questions": [
            "1) Domain name ko IP address mein kaunsa system badalta hai? (DNS)",
            "2) Do alag networks ko jorne wali device kaunsi hai? (Router)",
        ],
    },
}


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def build_inverted_index(topics: dict) -> dict[str, list[str]]:
    index: dict[str, list[str]] = defaultdict(list)
    for topic, info in topics.items():
        for word in info["keywords"]:
            index[word].append(topic)
    return dict(index)


def classify_query(query: str, index: dict[str, list[str]]) -> tuple[str | None, dict[str, int]]:
    scores: Counter[str] = Counter()
    for word in set(tokenize(query)):
        for topic in index.get(word, []):
            scores[topic] += 1
    if not scores:
        return None, {}
    best_topic = sorted(scores.items(), key=lambda item: (-item[1], item[0]))[0][0]
    return best_topic, dict(scores)


if __name__ == "__main__":
    index = build_inverted_index(TOPICS)
    user_query = input("Apna sawal ya topic likhein: ")
    topic, scores = classify_query(user_query, index)

    if topic:
        print(f"\nMatched Topic: {topic} | Scores: {scores}")
        for q in TOPICS[topic]["questions"]:
            print(q)
    else:
        print("\nKoi topic match nahi hua. Misal: matrix, coin, lens, router.")
