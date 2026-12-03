# GroundCheck AI

A simple Python checker that compares an AI answer with a reference document. Built with Codex for the **Grounded or Not** take-home task.

## Run the examples

Requires Python 3.10 or newer. No extra packages or API keys are needed.

```bash
python checker.py
```

This runs three fictional e-commerce examples: supported, unsupported, and mixed. Each answer sentence is shown with a verdict and evidence when an exact match is found.

To check your own reference and answer:

```bash
python checker.py "Returns are allowed within 30 days." "Returns are allowed within 30 days."
```

You can also call `check_answer(reference, answer)` from Python. It returns one result per answer sentence.

## Run the tests

```bash
python -m unittest test_checker -v
```

## How it works

The checker splits the reference and answer into sentences. It compares each answer sentence with the reference, ignoring uppercase/lowercase, extra spaces, and a final period. A complete match is `SUPPORTED` and shown as evidence. Otherwise, it is `UNSUPPORTED`.

## Files

- `checker.py`: checker, command-line interface, and three examples.
- `test_checker.py`: tests for the checker and examples.
- `README.md`: instructions and limitations.
- `.gitignore`: prevents local files and secrets from being committed.

## Limitations and improvement

The checker is an exact-text baseline; it does not understand meaning. It can mark correct paraphrases unsupported, and it cannot separate multiple claims in one sentence. A matching sentence may also be misleading if another part of the reference qualifies or contradicts it. `UNSUPPORTED` means no matching sentence was found, not that the claim is false.

With more time, I would evaluate a semantic claim-checking model on labeled examples while continuing to show evidence.
