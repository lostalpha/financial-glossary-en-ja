"""Sentence alignment for EN-JA parallel documents.

A lightweight, dependency-free aligner good enough to turn a pair of parallel
documents (same content in English and Japanese) into candidate sentence pairs
for term extraction and example mining. It is deliberately simple:

  1. split each side into sentences,
  2. align monotonically using a length-ratio cost plus a bonus for shared
     "anchors" (numbers, ASCII acronyms, %, currency) that survive translation.

This is not a research-grade aligner; it produces candidates a human (or an LLM
pass) reviews before anything enters the glossary.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# English sentence splitter: break on ., !, ? followed by space + capital.
_EN_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(])")
# Japanese sentence splitter: break on 。！？ (keep the delimiter).
_JA_SPLIT = re.compile(r"(?<=[。！？])")

# Anchors that tend to be identical across languages.
_ANCHOR = re.compile(r"[A-Z]{2,}|\d[\d,.]*%?|¥|\$|€|£")


def split_en(text: str) -> list[str]:
    return [s.strip() for s in _EN_SPLIT.split(text) if s.strip()]


def split_ja(text: str) -> list[str]:
    return [s.strip() for s in _JA_SPLIT.split(text) if s.strip()]


def _anchors(s: str) -> set[str]:
    return set(_ANCHOR.findall(s))


@dataclass
class AlignedPair:
    en: str
    ja: str
    score: float


def align(en_sentences: list[str], ja_sentences: list[str]) -> list[AlignedPair]:
    """Monotonic 1:1 alignment via dynamic programming.

    Cost combines a character-length ratio (JA text is ~0.5x the length of the
    equivalent EN text) with a reward for shared anchors.
    """
    n, m = len(en_sentences), len(ja_sentences)
    if n == 0 or m == 0:
        return []

    INF = float("inf")
    dp = [[INF] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0

    for i in range(n + 1):
        for j in range(m + 1):
            if dp[i][j] == INF:
                continue
            # skip an English sentence
            if i < n and dp[i][j] + 1.0 < dp[i + 1][j]:
                dp[i + 1][j] = dp[i][j] + 1.0
                back[i + 1][j] = (i, j, None)
            # skip a Japanese sentence
            if j < m and dp[i][j] + 1.0 < dp[i][j + 1]:
                dp[i][j + 1] = dp[i][j] + 1.0
                back[i][j + 1] = (i, j, None)
            # match a pair
            if i < n and j < m:
                cost = _pair_cost(en_sentences[i], ja_sentences[j])
                if dp[i][j] + cost < dp[i + 1][j + 1]:
                    dp[i + 1][j + 1] = dp[i][j] + cost
                    back[i + 1][j + 1] = (i, j, (i, j))

    # backtrack
    pairs: list[AlignedPair] = []
    i, j = n, m
    while (i, j) != (0, 0):
        pi, pj, match = back[i][j]
        if match is not None:
            en, ja = en_sentences[match[0]], ja_sentences[match[1]]
            pairs.append(AlignedPair(en=en, ja=ja, score=1.0 - _pair_cost(en, ja)))
        i, j = pi, pj
    pairs.reverse()
    return pairs


def _pair_cost(en: str, ja: str) -> float:
    if not en or not ja:
        return 1.0
    # length-ratio component (target ratio ~0.55 chars JA per char EN)
    ratio = len(ja) / max(len(en), 1)
    length_cost = min(abs(ratio - 0.55) / 0.55, 1.0)
    # anchor overlap component
    a_en, a_ja = _anchors(en), _anchors(ja)
    if a_en:
        overlap = len(a_en & a_ja) / len(a_en)
    else:
        overlap = 0.5  # neutral when nothing to anchor on
    anchor_cost = 1.0 - overlap
    return 0.6 * length_cost + 0.4 * anchor_cost
