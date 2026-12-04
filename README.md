# Grounded or not?

A tiny, dependency-free checker that compares each sentence in an AI answer with a plain-text policy reference. It reports a verdict, matched terms, missing terms, and a lexical coverage score.

## Run it

Requires Python 3.10 or newer. No install step is needed.

```powershell
python examples.py
python -m unittest -v
python grounded_check.py policy.txt "Unused items may be returned within 30 days."
```

You can also pipe the answer on standard input:

```powershell
Get-Content answer.txt -Raw | python grounded_check.py policy.txt
```

The output is JSON, one object per sentence, with `claim`, `verdict`, `matched`, `missing`, and `score` fields. The three self-authored examples in `examples.py` demonstrate supported, unsupported, and partially supported answers.

## How the check works

The checker lowercases text, extracts words, removes a small list of common function words, and measures what fraction of the claim's remaining words occur anywhere in the reference. Scores of 0.8 or higher are `supported`; 0.4 through 0.799 are `partially_supported`; lower scores are `unsupported`. The thresholds and matching rule are visible in `grounded_check.py`.

## Where it gets things wrong

Word overlap is not entailment. It can call a contradiction supported when the same words appear (for example, “returns are allowed” versus “returns are not allowed”), miss paraphrases (“five days” versus “one business week”), and give misleading credit when unrelated sentences share vocabulary. Sentence splitting also treats abbreviations as sentence breaks. A production checker should detect negation and align claims with individual policy passages, with human review for uncertain cases.

## One thing I would change

I would replace whole-document word overlap with claim-to-passage matching that detects negation, numbers, and simple paraphrases, then evaluate its false-positive rate on a larger hand-labeled set.
