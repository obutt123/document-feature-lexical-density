"""Compute lexical density of a text document."""

import re
import nltk
from nltk import pos_tag, word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("averaged_perceptron_tagger", quiet=True)
nltk.download("averaged_perceptron_tagger_eng", quiet=True)


def lexical_density(text: str) -> float:
    """
    Lexical density = content words / total words.
    Content words: nouns (NN*), verbs (VB*), adjectives (JJ*), adverbs (RB*).
    """
    words = [w for w in word_tokenize(text) if re.search(r"[A-Za-z]", w)]
    if not words:
        return 0.0

    tagged = pos_tag(words)
    content_tags = ("NN", "VB", "JJ", "RB")
    content_words = [w for w, t in tagged if t.startswith(content_tags)]

    return len(content_words) / len(words)


if __name__ == "__main__":
    sample = (
        "Lexical density measures how much information a text carries. "
        "It is the ratio of content words to total words."
    )
    print(f"Lexical density: {lexical_density(sample):.2f}")