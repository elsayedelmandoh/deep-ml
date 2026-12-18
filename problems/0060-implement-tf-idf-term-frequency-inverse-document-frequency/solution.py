"""Implement TF-IDF (Term Frequency-Inverse Document Frequency)
Deep-ML - problem 60 (Medium, NLP)

Implement compute_tf_idf(corpus, query).

- corpus: a list of documents, each a list of word tokens.
- query: a list of words.

For document d (with len(d) tokens) and word w, with N documents in the
corpus:

    tf(w, d) = count of w in d / len(d)
    df(w)    = the number of documents containing w, 0 if it appears in none
    idf(w)   = ln((N + 1) / (df(w) + 1)) + 1
    score    = tf(w, d) * idf(w)

Return a list of lists with one inner list per document, in corpus order; the
inner list holds the scores of the query words, in query order, for that
document. Round every score to 5 decimal places. A query word that appears in
no document scores 0.0 for every document.

Example:

    Input:
    corpus = [
        ["the", "cat", "sat", "on", "the", "mat"],
        ["the", "dog", "chased", "the", "cat"],
        ["the", "bird", "flew", "over", "the", "mat"],
    ]
    query = ["cat"]

    Output:
    [[0.21461], [0.25754], [0.0]]

How to solve it:

"cat" appears in 2 of the 3 documents, so idf = ln(4 / 3) + 1 = 1.28768.
Document 1 has 6 tokens and one "cat", so tf = 1/6 and the score is 0.21461.
Document 2 has 5 tokens, so tf = 1/5 and the score is 0.25754. Document 3 has
no "cat", so its score is 0.0.

1. Count the document frequency of each query word once, over the whole
   corpus. Words outside the query are never needed.
2. Turn each df into the smoothed idf with a natural log.
3. For each document, compute tf from the word count and the document length,
   multiply by the idf, round to 5 places, and keep the query order.
4. A word with df 0 gets idf = ln((N + 1) / 1) + 1 but no term frequency, so
   its score is 0.0; the code returns that directly instead of dividing.
"""

import math
from typing import Dict, List


def compute_tf_idf(corpus: List[List[str]], query: List[str]) -> List[List[float]]:
    documents = len(corpus)

    document_frequency: Dict[str, int] = {word: 0 for word in query}
    for document in corpus:
        for word in document_frequency:
            if word in document:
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
