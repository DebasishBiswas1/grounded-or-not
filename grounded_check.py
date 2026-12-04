"""A small, dependency-free lexical groundedness checker."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "is", "it", "of", "on", "or", "our", "that",
    "the", "their", "this", "to", "we", "will", "with", "you", "your",
}


@dataclass
class ClaimVerdict:
    claim: str
    verdict: str
    matched: list[str]
    missing: list[str]
    score: float


def split_claims(answer: str) -> list[str]:
    """Split prose into sentence-sized claims (abbreviations are not handled)."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", answer.strip()) if part.strip()]


def terms(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in STOP_WORDS}


def check(reference: str, answer: str) -> list[ClaimVerdict]:
    """Score each answer sentence by the fraction of its content words in the reference.

    The thresholds are intentionally transparent: >= 0.8 supported, >= 0.4
    partially supported, otherwise unsupported. This is lexical evidence, not
    semantic entailment; see README for limitations.
    """
    ref_terms = terms(reference)
    results = []
    for claim in split_claims(answer):
        claim_terms = terms(claim)
        matched = sorted(claim_terms & ref_terms)
        missing = sorted(claim_terms - ref_terms)
        score = len(matched) / len(claim_terms) if claim_terms else 1.0
        verdict = "supported" if score >= 0.8 else "partially_supported" if score >= 0.4 else "unsupported"
        results.append(ClaimVerdict(claim, verdict, matched, missing, round(score, 3)))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference text.")
    parser.add_argument("reference", type=Path, help="Path to a plain-text reference document")
    parser.add_argument("answer", nargs="?", help="Answer text; omit to read it from stdin")
    args = parser.parse_args()
    try:
        reference = args.reference.read_text(encoding="utf-8")
        answer = args.answer if args.answer is not None else sys.stdin.read()
    except OSError as exc:
        parser.error(str(exc))
    print(json.dumps([asdict(result) for result in check(reference, answer)], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
