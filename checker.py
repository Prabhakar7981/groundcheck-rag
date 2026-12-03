"""Compare answer sentences with sentences in a reference document."""

import re
import argparse

# A fictional policy and three example answers.
POLICY = "Standard delivery costs INR 50 per order. Refunds take 7 business days."
EXAMPLES = {
    "Supported": "Standard delivery costs INR 50 per order.",
    "Unsupported": "Customers receive birthday cashback.",
    "Mixed": "Standard delivery costs INR 50 per order. Customers receive birthday cashback.",
}


def sentences(text):
    """Split text at sentence endings or new lines, ignoring empty parts."""
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [part.strip() for part in parts if part.strip()]


def normalize(text):
    """Ignore capitalization, extra whitespace and a final period."""
    text = " ".join(text.casefold().split())
    return text.removesuffix(".")


def check_answer(reference, answer):
    """Return a verdict, evidence and explanation for each answer sentence.

    Only a complete matching sentence is marked supported. This simple
    approach may mark a correct paraphrase unsupported.
    """
    reference_sentences = sentences(reference)
    results = []

    for claim in sentences(answer):
        # Evidence is a sentence that fully matches the claim.
        evidence = ""
        for sentence in reference_sentences:
            if normalize(claim) == normalize(sentence):
                evidence = sentence
                break

        if evidence:
            verdict = "SUPPORTED"
            explanation = "The full sentence matches the reference."
        else:
            verdict = "UNSUPPORTED"
            explanation = "No full sentence matches. A paraphrase may still be correct."

        result = {
            "claim": claim,
            "verdict": verdict,
            "evidence": evidence,
            "explanation": explanation,
        }
        results.append(result)

    return results


def main():
    """Run the examples, or check reference and answer text from the command line."""
    parser = argparse.ArgumentParser(description="Check an answer against a policy.")
    parser.add_argument("reference", nargs="?", help="Reference text, in quotes")
    parser.add_argument("answer", nargs="?", help="Answer text, in quotes")
    args = parser.parse_args()

    if (args.reference is None) != (args.answer is None):
        parser.error("Provide both reference and answer, or neither to run the examples.")

    if args.reference is None:
        for name, answer in EXAMPLES.items():
            print(f"\n{name} example:")
            print_results(POLICY, answer)
    else:
        print_results(args.reference, args.answer)


def print_results(reference, answer):
    """Display the checker result for each sentence."""
    for result in check_answer(reference, answer):
        print(f"Claim: {result['claim']}")
        print(f"Verdict: {result['verdict']}")
        print(f"Evidence: {result['evidence'] or 'No matching sentence found.'}")
        print(f"Explanation: {result['explanation']}")
        print()


if __name__ == "__main__":
    main()
