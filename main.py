"""Command-line interface for a simple text summarization agent."""

from __future__ import annotations

import argparse
import math
import re
from dataclasses import dataclass
from typing import List, Sequence


_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "has",
    "he",
    "in",
    "is",
    "it",
    "its",
    "of",
    "on",
    "that",
    "the",
    "to",
    "was",
    "were",
    "will",
    "with",
}


@dataclass
class ScoredSentence:
    """Container for a sentence and its computed relevance score."""

    index: int
    text: str
    score: float


_SENTENCE_ENDINGS = re.compile(r"(?<=[.!?])\s+")


class TextSummarizationAgent:
    """Produce a concise summary of an input text.

    The summarization approach is extractive: sentences are ranked by the
    average importance of the non-stopwords that they contain, and the top
    sentences are returned in the order that they appeared in the original
    text.
    """

    def summarize(self, text: str, *, sentence_count: int = 3) -> str:
        """Return an extractive summary of ``text``.

        Parameters
        ----------
        text:
            The input text to summarize.
        sentence_count:
            The number of sentences to include in the summary. The default is 3.

        Returns
        -------
        str
            A summary consisting of the top ``sentence_count`` sentences, in
            their original order.
        """

        sentences = self._split_sentences(text)
        if not sentences:
            return ""

        sentence_count = max(1, min(sentence_count, len(sentences)))

        scores = [self._score_sentence(sentence) for sentence in sentences]
        ranked = sorted(
            (
                ScoredSentence(index=i, text=sentences[i], score=scores[i])
                for i in range(len(sentences))
            ),
            key=lambda item: item.score,
            reverse=True,
        )

        top_sentences = sorted(ranked[:sentence_count], key=lambda item: item.index)
        return " ".join(sentence.text for sentence in top_sentences)

    def _split_sentences(self, text: str) -> List[str]:
        text = text.strip()
        if not text:
            return []
        # Split on punctuation followed by whitespace while preserving abbreviations.
        sentences = _SENTENCE_ENDINGS.split(text)
        return [sentence.strip() for sentence in sentences if sentence.strip()]

    def _score_sentence(self, sentence: str) -> float:
        words = [word.lower() for word in re.findall(r"\b\w+\b", sentence)]
        if not words:
            return 0.0

        weights = [self._word_weight(word) for word in words if word not in _STOPWORDS]
        if not weights:
            return 0.0

        return sum(weights) / math.sqrt(len(weights))

    def _word_weight(self, word: str) -> float:
        return 1.0 + math.log(1 + len(word))


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to summarize. If omitted, the agent reads from stdin.",
    )
    parser.add_argument(
        "-n",
        "--sentences",
        type=int,
        default=3,
        help="Number of sentences to include in the summary (default: 3).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    args = _parse_args(argv)
    if args.text is None:
        import sys

        text = sys.stdin.read()
    else:
        text = args.text

    agent = TextSummarizationAgent()
    summary = agent.summarize(text, sentence_count=args.sentences)
    print(summary)


if __name__ == "__main__":
    main()
