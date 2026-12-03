import unittest
import subprocess
import sys
from pathlib import Path

from checker import EXAMPLES, POLICY as SAMPLE_POLICY, check_answer

# Use a short policy so each test is easy to understand.
POLICY = (
    "Standard delivery costs INR 50 per order. "
    "Refunds are issued within 7 business days after return approval."
)


class CheckerTests(unittest.TestCase):
    """Check the main examples and a few common mistakes."""

    def test_supported(self):
        result = check_answer(POLICY, "Standard delivery costs INR 50 per order.")
        self.assertEqual(result[0]["verdict"], "SUPPORTED")
        self.assertIn("INR 50", result[0]["evidence"])

    def test_unsupported(self):
        result = check_answer(POLICY, "Customers receive birthday cashback.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_mixed(self):
        answer = (
            "Standard delivery costs INR 50 per order. "
            "Customers receive birthday cashback."
        )
        result = check_answer(POLICY, answer)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["verdict"], "SUPPORTED")
        self.assertEqual(result[1]["verdict"], "UNSUPPORTED")

    def test_wrong_price(self):
        result = check_answer(POLICY, "Standard delivery costs INR 100 per order.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_missing_condition(self):
        result = check_answer(POLICY, "Refunds are issued within 7 days.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_empty_inputs(self):
        self.assertEqual(check_answer(POLICY, "  "), [])
        result = check_answer("", "Standard delivery costs INR 50 per order.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")
        self.assertEqual(result[0]["evidence"], "")

    def test_dropped_restriction(self):
        policy = "Final sale items cannot be returned."
        result = check_answer(policy, "Final sale items can be returned.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_missing_delivery_condition(self):
        policy = "Free delivery for orders over INR 500."
        result = check_answer(policy, "Free delivery.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")
        self.assertEqual(result[0]["evidence"], "")

    def test_reversed_meaning(self):
        result = check_answer("Dogs chase cats.", "Cats chase dogs.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_paraphrase_needs_review(self):
        result = check_answer(POLICY, "The shipping fee is 50 rupees.")
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_case_and_period_do_not_change_verdict(self):
        result = check_answer(POLICY, "standard DELIVERY costs INR 50 per order")
        self.assertEqual(result[0]["verdict"], "SUPPORTED")

    def test_multiple_claims_in_one_sentence_need_review(self):
        answer = "Standard delivery costs INR 50 per order and customers receive cashback."
        result = check_answer(POLICY, answer)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["verdict"], "UNSUPPORTED")

    def test_examples_with_sample_policy(self):
        expected = {
            "Supported": ["SUPPORTED"],
            "Unsupported": ["UNSUPPORTED"],
            "Mixed": ["SUPPORTED", "UNSUPPORTED"],
        }
        for name, answer in EXAMPLES.items():
            verdicts = [item["verdict"] for item in check_answer(SAMPLE_POLICY, answer)]
            self.assertEqual(verdicts, expected[name])

    def test_command_line(self):
        project = Path(__file__).parent
        result = subprocess.run(
            [sys.executable, str(project / "checker.py"), "Standard delivery costs INR 50 per order.",
             "Standard delivery costs INR 50 per order."],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("Verdict: SUPPORTED", result.stdout)
        self.assertIn("Evidence: Standard delivery costs INR 50 per order.", result.stdout)


if __name__ == "__main__":
    unittest.main()
