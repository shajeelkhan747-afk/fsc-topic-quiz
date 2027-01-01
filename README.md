# fsc-topic-quiz
A lightweight Computer Science study router that classifies FSc/ICS questions into `Matrices`, `Probability`, `Optics`, or `Networking` using an **inverted index** (`word -> list of topics`).

## How It Works
- **Indexing:** Builds a dictionary mapping each keyword to its topic once (`O(V)` total keywords).
- **Query Lookup:** Tokenizes the user input into `k` unique words and checks only matching index entries (`O(k)` lookup instead of scanning every topic list).
- **Deterministic Tie-Breaking:** Picks the highest score, breaking ties alphabetically by topic name.

## Run & Test
- Run interactive CLI: `python quiz.py`
- Run unit tests: `python test_quiz.py`
