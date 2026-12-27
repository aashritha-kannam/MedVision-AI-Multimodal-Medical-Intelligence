
import re
from collections import Counter


def process_text(text):

    text = text.strip()

    if not text:
        return None

    words = re.findall(
        r"\b[a-zA-Z]+\b",
        text.lower()
    )

    sentences = [
        s for s in re.split(r"[.!?]+", text)
        if s.strip()
    ]

    word_frequency = Counter(words)

    common_words = [
        {
            "word": word,
            "count": count
        }
        for word, count in word_frequency.most_common(10)
    ]

    result = {
        "word_count": len(words),
        "character_count": len(text),
        "sentence_count": len(sentences),
        "average_word_length": round(
            sum(len(word) for word in words) /
            max(len(words), 1), 2
        ),
        "common_words": common_words,
        "status": "Successfully processed"
    }

    return result
