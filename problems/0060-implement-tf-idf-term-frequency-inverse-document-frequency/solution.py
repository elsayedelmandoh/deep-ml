import math
from typing import Dict, List


def compute_tf_idf(corpus: List[List[str]], query: List[str]) -> List[List[float]]:
    """TF-IDF scores of the query words for every document, rounded to 5 places."""
    documents = len(corpus)

    document_frequency: Dict[str, int] = {word: 0 for word in query}
    for document in corpus:
        seen = set(document)
        for word in document_frequency:
            if word in seen:
                document_frequency[word] += 1

    inverse_document_frequency: Dict[str, float] = {
        word: math.log((documents + 1) / (count + 1)) + 1
        for word, count in document_frequency.items()
    }

    scores: List[List[float]] = []
    for document in corpus:
        length = len(document)
        row: List[float] = []
        for word in query:
            if length == 0 or document_frequency[word] == 0:
                row.append(0.0)
            else:
                term_frequency = document.count(word) / length
                row.append(round(term_frequency * inverse_document_frequency[word], 5))
        scores.append(row)
    return scores
